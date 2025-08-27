from flask import Flask, request, jsonify
import numpy as np
import pickle
from datetime import datetime, timezone
from database import insert_patient_data

app = Flask(__name__)

# Load pre-trained model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

@app.route("/webhook", methods=["POST"])
def webhook():
    try:
        # 🔹 Parse the incoming JSON request from Dialogflow
        req = request.get_json()
        intent = req.get("queryResult", {}).get("intent", {}).get("displayName")
        
        # Extract context parameters
        contexts = req.get("queryResult", {}).get("outputContexts", [])
        session_vars = next(
            (ctx for ctx in contexts if ctx["name"].endswith("/contexts/session-vars")), {}
        )
        parameters = session_vars.get("parameters", {})

        # Extract values safely
        age = int(parameters.get("age"))
        gender = parameters.get("gender", "").lower()
        height = float(parameters.get("height", {}).get("amount", 0))
        weight = float(parameters.get("weight", {}).get("amount", 0))
        bmi = round(weight / ((height / 100) ** 2), 2)
        systolic = int(parameters.get("systolic"))
        diastolic = int(parameters.get("diastolic"))
        
        # Normalize boolean fields
        hypertension_raw = parameters.get("hypertension")
        hypertension = (
            hypertension_raw[0].lower() == "yes" if isinstance(hypertension_raw, list) else hypertension_raw == "yes"
        )
        diabetes = parameters.get("diabetes") == "yes"
        cholesterol = parameters.get("cholesterol") == "yes"

        gender_flag = 1 if gender == "male" else 0

        # Predict risk
        input_data = np.array([[age, gender_flag, bmi, systolic, diastolic, cholesterol, diabetes, hypertension]])
        prediction = model.predict(input_data)[0]
        risk_level = "High Risk" if prediction == 1 else "Low Risk"

        # Only store and return final response in GetDOB intent
        if intent == "GetDOB":
            phone_no = parameters.get("phone-number")
            dob = parameters.get("dob")[:10]  # Format: YYYY-MM-DD

            #  Store patient details in PostgreSQL DB
            insert_patient_data(
                age=age,
                gender=gender,
                bmi=bmi,
                systolic_bp=systolic,
                diastolic_bp=diastolic,
                hypertension=hypertension,
                diabetes=diabetes,
                height=height,
                weight=weight,
                phone_no=phone_no,
                date_of_birth=dob,
                cholesterol=cholesterol,
                risk_level=risk_level
            )

            # Get current UTC time
            now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

            # Clear session-vars context
            return jsonify({
                "fulfillmentText": f"✅ Your data has been saved.\n📊 Risk Prediction: *{risk_level}*\n🕒 Timestamp: {now_utc}",
                "outputContexts": [
                    {
                        "name": f"{session_vars['name']}",
                        "lifespanCount": 0
                    }
                ]
            })
        # 🔸 If not GetDOB, continue collecting inputs
        return jsonify({
            "fulfillmentText": "✅ Data received. Please continue..."
        })
    
     # ❌ Handle any unexpected errors gracefully
    except Exception as e:
        return jsonify({
            "fulfillmentText": f"⚠️ Error extracting input: {str(e)}"
        })

# 🔹 Start the Flask app on port 10000
if __name__ == "__main__":
    app.run(debug=True, port=10000)

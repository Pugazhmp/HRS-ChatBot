import pandas as pd
import numpy as np
import xgboost as xgb
import pickle
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Load data
df = pd.read_csv("HRS_Dataset_Updated (1).csv")
print("📄 CSV Columns:", df.columns.tolist())

# Rename columns based on actual CSV
df.rename(columns={
    'systolyic_bp': 'systolic',
    'diabolic_bp': 'diastolic',
    'cholestrol': 'cholesterol'
}, inplace=True)

# Encode gender
df['gender'] = df['gender'].map({'male': 1, 'female': 0})

# Encode yes/no columns
for col in ['cholesterol', 'diabetes', 'hypertension']:
    if col in df.columns:
        df[col] = df[col].map({'no': 0, 'yes': 1})

# Features and target
X = df[['age', 'gender', 'bmi', 'systolic', 'diastolic', 'cholesterol', 'diabetes', 'hypertension']]#features
y = df['high_risk']#target

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = xgb.XGBClassifier(use_label_encoder=False, eval_metric='logloss')
model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)
print(f"✅ Accuracy: {accuracy_score(y_test, y_pred):.2f}")

# Save model
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("✅ model.pkl saved successfully!")

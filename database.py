from sqlalchemy import create_engine, Column, Integer, String, Float, Boolean, Date, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime

Base = declarative_base()

# ✅ Update this if your DB login or DB name changes
DATABASE_URL = 'postgresql://postgres:1234@localhost:5432/postgres'
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

#  Define the Patient table/model
class Patient(Base):
    __tablename__ = 'patients'  # Must match your existing DB table name

    id = Column(Integer, primary_key=True, autoincrement=True)
    age = Column(Integer, nullable=False)
    gender = Column(String(10), nullable=False)
    bmi = Column(Float)
    systolic_bp = Column(Integer, nullable=False)
    diastolic_bp = Column(Integer, nullable=False)
    hypertension = Column(Boolean, nullable=False)
    diabetes = Column(Boolean, nullable=False)
    height = Column(Float)
    weight = Column(Float)
    phone_no = Column(String(15))
    date_of_birth = Column(Date)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    cholesterol = Column(Boolean, nullable=False)
    risk_level = Column(String(20), nullable=False)  # Store as "High Risk" / "Low Risk"

# ✅ Function to insert a new patient record into the database
def insert_patient_data(
    age,
    gender,
    bmi,
    systolic_bp,
    diastolic_bp,
    hypertension,
    diabetes,
    height,
    weight,
    phone_no,
    date_of_birth,
    cholesterol,
    risk_level
):
    # Create a new database session
    session = SessionLocal()
    try:
        # Convert date_of_birth from string to date object if needed
        if isinstance(date_of_birth, str):
            date_of_birth = datetime.strptime(date_of_birth, "%Y-%m-%d").date()

        # Create a new Patient object with all values
        patient = Patient(
            age=age,
            gender=gender,
            bmi=bmi,
            systolic_bp=systolic_bp,
            diastolic_bp=diastolic_bp,
            hypertension=hypertension,
            diabetes=diabetes,
            height=height,
            weight=weight,
            phone_no=phone_no,
            date_of_birth=date_of_birth,
            cholesterol=cholesterol,
            risk_level=risk_level
        )
        # Add the patient to the database
        session.add(patient)
        session.commit()
        print("✅ Patient inserted successfully")
        # Rollback transaction if error occurs
    except Exception as e:
        session.rollback()
        print("❌ Error inserting patient:", e)
    finally:
        session.close()

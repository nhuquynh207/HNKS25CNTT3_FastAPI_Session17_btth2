from sqlalchemy import Column,Integer,String,ForeignKey,Date,Table
from sqlalchemy.orm import relationship,declarative_base
from database import Base

patient_medician_table = Table(
    "patient_medician",
    Base.metadata,
    Column("patient_id",Integer,ForeignKey('patients.id'),primary_key=True),
    Column("medication_id",Integer,ForeignKey('medications.id'),primary_key=True)
)

class Doctor(Base):
    __tablename__ = "doctors"
    id = Column(Integer,primary_key=True,autoincrement=True)
    name = Column(String(100),nullable=False)
    specialty = Column(String(100),nullable=False)

    patients = relationship(
        "Patient",
        back_populates='doctor'
    )

class Medician(Base):
    __tablename__ = "medications"

    id = Column(Integer,primary_key=True,autoincrement=True)
    name = Column(String(100),nullable=False)

    patients = relationship(
        "Patient",
        secondary=patient_medician_table,
        back_populates="medications"
    )

class Patient(Base):
    __tablename__ = "patients"
    id = Column(Integer,primary_key=True,autoincrement=True)
    patient_code = Column(String(100),nullable=False)
    doctor_id = Column(Integer,ForeignKey("doctors.id"))
    
    insurance = relationship(
        "Insurance",
        back_populates="patient",
        uselist=False
    )

    medications = relationship(
        "Medician",
        secondary=patient_medician_table,
        back_populates="patients"
    )

    doctor = relationship(
        "Doctor",
        back_populates="patients"
    )

class Insurance(Base):
    __tablename__ = "insurances"

    id = Column(Integer,primary_key=True,autoincrement=True)
    insurance_number = Column(String(255),nullable=False)
    expiry_date = Column(Date)
    patient_id = Column(Integer,ForeignKey('patients.id'),unique=True)

    patient = relationship(
        "Patient",
        back_populates="insurance"
    )

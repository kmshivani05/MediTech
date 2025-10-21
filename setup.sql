-- 1. Create the database
CREATE DATABASE hospital_db;

-- 2. Connect to the database
\c hospital_db

-- 3. Create a schema (optional)
CREATE SCHEMA hms;

-- 4. Create tables

-- Departments
CREATE TABLE hms.departments (
    dept_id SERIAL PRIMARY KEY,
    dept_name VARCHAR(100) NOT NULL UNIQUE,
    description TEXT
);

-- Doctors
CREATE TABLE hms.doctors (
    doctor_id SERIAL PRIMARY KEY,
    name VARCHAR(150) NOT NULL,
    specialization VARCHAR(100),
    phone VARCHAR(20),
    email VARCHAR(150),
    department_id INT REFERENCES hms.departments(dept_id) ON DELETE SET NULL
);

-- Patients
CREATE TABLE hms.patients (
    patient_id SERIAL PRIMARY KEY,
    name VARCHAR(150) NOT NULL,
    dob DATE,
    age INT,
    gender VARCHAR(20),
    contact VARCHAR(20),
    email VARCHAR(150),
    address TEXT,
    primary_doctor_id INT REFERENCES hms.doctors(doctor_id),
    created_at TIMESTAMP DEFAULT NOW()
);

-- Appointments
CREATE TABLE hms.appointments (
    appointment_id SERIAL PRIMARY KEY,
    patient_id INT NOT NULL REFERENCES hms.patients(patient_id) ON DELETE CASCADE,
    doctor_id INT NOT NULL REFERENCES hms.doctors(doctor_id) ON DELETE SET NULL,
    appointment_ts TIMESTAMP NOT NULL,
    duration_mins INT DEFAULT 30,
    status VARCHAR(30) DEFAULT 'scheduled',
    notes TEXT,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Bills
CREATE TABLE hms.bills (
    bill_id SERIAL PRIMARY KEY,
    patient_id INT NOT NULL REFERENCES hms.patients(patient_id) ON DELETE CASCADE,
    amount NUMERIC(10,2) DEFAULT 0,
    paid BOOLEAN DEFAULT FALSE,
    invoice_date DATE DEFAULT CURRENT_DATE
);

-- 5. Optional: Insert sample data
INSERT INTO hms.departments (dept_name, description)
VALUES ('Cardiology', 'Heart-related treatments'),
       ('Orthopedics', 'Bone and joint care');

INSERT INTO hms.doctors (name, specialization, phone, department_id)
VALUES ('Dr. Mehta', 'Cardiology', '9876543210', 1),
       ('Dr. Rao', 'Orthopedics', '9988776655', 2);

INSERT INTO hms.patients (name, dob, gender, contact, address, primary_doctor_id)
VALUES ('Ravi Kumar', '1980-05-10', 'Male', '9123456789', 'Delhi', 1),
       ('Anita Sharma', '1996-03-22', 'Female', '9988771122', 'Mumbai', 2);

INSERT INTO hms.appointments (patient_id, doctor_id, appointment_ts)
VALUES (1, 1, '2025-10-20 10:00:00'),
       (2, 2, '2025-10-21 14:30:00');

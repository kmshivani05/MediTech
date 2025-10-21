from flask import Blueprint, request, jsonify
import psycopg2
from config import DB_CONFIG

appointments_bp = Blueprint('appointments', __name__)

def get_db_connection():
    return psycopg2.connect(**DB_CONFIG)

# GET all appointments
@appointments_bp.route('/appointments', methods=['GET'])
def get_appointments():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('SELECT * FROM hms.
appointments;')
    rows = cur.fetchall()
    cur.close()
    conn.close()
    appointments = []
    for row in rows:
        appointments.append({
            'appointment_id': row[0],
            'patient_id': row[1],
            'doctor_id': row[2],
	    'appointments_ts':str(row[3]),
            'duration_mins':row[4],
            'status': row[5],
	    'notes':row[6]
        })
    return jsonify(appointments)

# POST new appointment
@appointments_bp.route('/appointments', methods=['POST'])
def add_appointment():
    data = request.get_json()
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('INSERT INTO appointments (patient_id, doctor_id, date, time, status) VALUES (%s,%s,%s,%s,%s)',
                (data['patient_id'], data['doctor_id'], data['date'], data['time'], data['status']))
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({'message': 'Appointment added successfully'}), 201

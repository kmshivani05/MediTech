from flask import Blueprint, request, jsonify
import psycopg2
from config import DB_CONFIG

doctors_bp = Blueprint('doctors', __name__)

def get_db_connection():
    conn = psycopg2.connect(
        host=DB_CONFIG['host'],
        database=DB_CONFIG['database'],
        user=DB_CONFIG['user'],
        password=DB_CONFIG['password'],
        port=DB_CONFIG['port']
    )
    return conn

# GET all doctors
@doctors_bp.route('/doctors', methods=['GET'])
def get_doctors():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('SELECT * FROM hms.doctors;')
    rows = cur.fetchall()
    cur.close()
    conn.close()
    
    doctors = []
    for row in rows:
        doctors.append({
            'doctor_id': row[0],
            'name': row[1],
            'specialization': row[2],
            'contact': row[3],
            'email': row[4]
        })
    return jsonify(doctors)

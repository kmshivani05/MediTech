from flask import Blueprint, jsonify, request
from db import get_db_connection

patients_bp = Blueprint('patients', __name__)

@patients_bp.route('/patients', methods=['GET'])
def get_patients():
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM hms.patients;")
        patients = cur.fetchall()
        cur.close()
        conn.close()

        return jsonify({'patients': patients})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

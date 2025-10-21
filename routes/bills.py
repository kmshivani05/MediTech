from flask import Blueprint, request, jsonify
import psycopg2
from config import DB_CONFIG

bills_bp = Blueprint('bills', __name__)

def get_db_connection():
    return psycopg2.connect(**DB_CONFIG)

# GET all bills
@bills_bp.route('/bills', methods=['GET'])
def get_bills():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('SELECT * FROM hms.bills;')
    rows = cur.fetchall()
    cur.close()
    conn.close()
    bills = []
    for row in rows:
        bills.append({
            'bill_id': row[0],
            'patient_id': row[1],
            'amount': row[2],
            'date': str(row[3]),
            'status': row[4]
        })
    return jsonify(bills)

# POST new bill
@bills_bp.route('/bills', methods=['POST'])
def add_bill():
    data = request.get_json()
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('INSERT INTO bills (patient_id, amount, date, status) VALUES (%s,%s,%s,%s)',
                (data['patient_id'], data['amount'], data['date'], data['status']))
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({'message': 'Bill added successfully'}), 201

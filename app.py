from flask import Flask, render_template, request, jsonify
import sqlite3
from pathlib import Path
import total
import water_bill
import os

app = Flask(__name__)
DB_PATH = Path(
    os.environ.get("DB_PATH", str(Path(__file__).with_name("houserent.db")))
)
DB_PATH.parent.mkdir(parents=True, exist_ok=True)

FIXED_RENT = 25000

def db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with db() as conn:
        conn.execute('''CREATE TABLE IF NOT EXISTS bills (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            billing_month TEXT NOT NULL,
            rent INTEGER NOT NULL,
            electricity INTEGER NOT NULL,
            water_units INTEGER NOT NULL,
            water_charge INTEGER NOT NULL,
            other_expenses INTEGER NOT NULL,
            total INTEGER NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )''')

@app.get('/')
def index():
    return render_template('index.html', fixed_rent=FIXED_RENT)

@app.get('/api/bills')
def get_bills():
    with db() as conn:
        rows = conn.execute('SELECT * FROM bills ORDER BY billing_month DESC, id DESC').fetchall()
    return jsonify([dict(r) for r in rows])

@app.get('/api/summary')
def summary():
    with db() as conn:
        row = conn.execute('''SELECT COUNT(*) AS count, COALESCE(SUM(total),0) AS total,
            COALESCE(AVG(total),0) AS average FROM bills''').fetchone()
        latest = conn.execute('SELECT * FROM bills ORDER BY billing_month DESC, id DESC LIMIT 1').fetchone()
    return jsonify({'count': row['count'], 'total': row['total'], 'average': round(row['average']), 'latest': dict(latest) if latest else None})

@app.post('/api/bills')
def create_bill():
    data = request.get_json(silent=True) or {}
    try:
        month = str(data.get('billing_month', '')).strip()
        electricity = int(data.get('electricity', -1))
        units = int(data.get('water_units', -1))
        other = int(data.get('other_expenses', -1))
        if not month or len(month) != 7 or month[4] != '-':
            raise ValueError('Choose a valid billing month.')
        if min(electricity, units, other) < 0:
            raise ValueError('Amounts and water units cannot be negative.')
        # Use the calculation functions supplied in the original backend.
        water_charge = water_bill.calculate_water_bill(units)
        total_amount = FIXED_RENT + electricity + water_charge + other
        # Keep the original total validation function as the source calculation check.
        total.calculate_total_amount(FIXED_RENT, electricity, water_charge, other)
        with db() as conn:
            cur = conn.execute('''INSERT INTO bills
                (billing_month, rent, electricity, water_units, water_charge, other_expenses, total)
                VALUES (?, ?, ?, ?, ?, ?, ?)''',
                (month, FIXED_RENT, electricity, units, water_charge, other, total_amount))
            bill_id = cur.lastrowid
            row = conn.execute('SELECT * FROM bills WHERE id=?', (bill_id,)).fetchone()
        return jsonify(dict(row)), 201
    except (TypeError, ValueError) as exc:
        return jsonify({'error': str(exc) or 'Please enter valid values.'}), 400

@app.delete('/api/bills/<int:bill_id>')
def delete_bill(bill_id):
    with db() as conn:
        cur = conn.execute('DELETE FROM bills WHERE id=?', (bill_id,))
    if cur.rowcount == 0:
        return jsonify({'error': 'Record not found.'}), 404
    return jsonify({'success': True})

# Initialize the database when the application starts.
init_db()

if __name__ == '__main__':
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=False
    )

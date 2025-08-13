from flask import Flask, render_template, request, redirect
import sqlite3
import os

app = Flask(__name__)

# Always use absolute path for database
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'attendance.db')

# Create DB table explicitly if not exists
conn = sqlite3.connect(DB_PATH)
c = conn.cursor()
c.execute('''
    CREATE TABLE IF NOT EXISTS attendance (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        phone TEXT NOT NULL,
        is_returning TEXT NOT NULL,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
''')
conn.commit()
conn.close()

@app.route('/', methods=['GET', 'POST'])
def form():
    if request.method == 'POST':
        name = request.form['name']
        phone = request.form['phone']
        is_returning = request.form['returning']

        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute('INSERT INTO attendance (name, phone, is_returning) VALUES (?, ?, ?)', 
                  (name, phone, is_returning))
        conn.commit()
        conn.close()
        return redirect('/')
    return render_template('form.html')

if __name__ == '__main__':
    print("App is running. Visit http://127.0.0.1:5000")
    app.run(debug=True)

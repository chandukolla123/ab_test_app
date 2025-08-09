from flask import Flask, session, redirect, url_for, render_template, request, jsonify
import random
import datetime
import csv

app = Flask(__name__)
app.secret_key = '1234'  # Replace with a strong secret key

@app.route('/')
def intro():
    return render_template('intro.html')

@app.route('/home')
def home():
    if 'ab_version' not in session:
        session['ab_version'] = random.choice(['A', 'B'])
    if session['ab_version'] == 'A':
        return redirect(url_for('home_a'))
    else:
        return redirect(url_for('home_b'))

@app.route('/home_a')
def home_a():
    return render_template('home_a.html')

@app.route('/home_b')
def home_b():
    return render_template('home_b.html')

@app.route('/track_click', methods=['POST'])
def track_click():
    data = request.get_json()
    version = data.get('version')
    ip = request.remote_addr
    timestamp = datetime.datetime.utcnow().isoformat()
    username = "demo_user"  # Replace with actual user if auth added

    with open('click_log.csv', 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([username, version, ip, timestamp])

    return jsonify({'status': 'success'})

if __name__ == '__main__':
    app.run(debug=True)

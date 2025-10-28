
from flask import Flask, render_template, request, redirect, url_for
app = Flask(__name__)

# Dummy data
donors = []
recipients = []
donations = []
blood_groups = ['A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-']

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/donors', methods=['GET', 'POST'])
def manage_donors():
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        contact = request.form['contact']
        blood_group = request.form['blood_group']
        donors.append({'id': len(donors) + 1, 'name': name, 'age': age, 'contact': contact, 'blood_group': blood_group})
        return redirect(url_for('manage_donors'))
    return render_template('donors.html', donors=donors, blood_groups=blood_groups)

@app.route('/recipients', methods=['GET', 'POST'])
def manage_recipients():
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        contact = request.form['contact']
        blood_group = request.form['blood_group']
        recipients.append({'id': len(recipients) + 1, 'name': name, 'age': age, 'contact': contact, 'blood_group': blood_group})
        return redirect(url_for('manage_recipients'))
    return render_template('recipients.html', recipients=recipients, blood_groups=blood_groups)

@app.route('/donations', methods=['GET', 'POST'])
def manage_donations():
    if request.method == 'POST':
        donor_id = int(request.form['donor_id'])
        recipient_id = int(request.form['recipient_id'])
        donor = next((d for d in donors if d['id'] == donor_id), None)
        recipient = next((r for r in recipients if r['id'] == recipient_id), None)
        if donor and recipient:
            donations.append({'donor_name': donor['name'], 'donor_blood_group': donor['blood_group'],
                              'recipient_name': recipient['name'], 'recipient_blood_group': recipient['blood_group']})
        return redirect(url_for('manage_donations'))
    return render_template('donations.html', donors=donors, recipients=recipients, donations=donations)

if __name__ == '__main__':
    app.run(debug=True)


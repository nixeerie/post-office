from flask import Flask, render_template, request
import json
import os

app = Flask(__name__)

@app.route("/")
def hello_world():
    return render_template('index.html')

@app.route("/submit", methods=['POST'])
def submit_form():
    # Získání dat z formuláře
    sender_name = request.form.get('sender_name')
    sender_address = request.form.get('sender_address')
    sender_postal = request.form.get('sender_postal')
    recipient_name = request.form.get('recipient_name')
    recipient_address = request.form.get('recipient_address')
    recipient_postal = request.form.get('recipient_postal')
    weight = request.form.get('weight')
    package_type = request.form.get('package_type')
    insurance = 'insurance' in request.form  # checkbox
    note = request.form.get('note', '')

    # Vytvoření slovníku s daty
    shipment = {
        'sender_name': sender_name,
        'sender_address': sender_address,
        'sender_postal': sender_postal,
        'recipient_name': recipient_name,
        'recipient_address': recipient_address,
        'recipient_postal': recipient_postal,
        'weight': float(weight),
        'package_type': package_type,
        'insurance': insurance,
        'note': note
    }

    # Uložení do JSON souboru
    shipments_file = 'shipments.json'
    if os.path.exists(shipments_file):
        with open(shipments_file, 'r', encoding='utf-8') as f:
            shipments = json.load(f)
    else:
        shipments = []

    shipments.append(shipment)

    with open(shipments_file, 'w', encoding='utf-8') as f:
        json.dump(shipments, f, ensure_ascii=False, indent=4)

    return "Zásilka byla úspěšně odeslána a uložena! 📮 uwu"

if __name__ == "__main__":
    app.run(debug=True)
from flask import Flask, render_template, request
import json
import os

app = Flask(__name__)

@app.route("/")
def hello_world():
    return render_template('index.html')

@app.route("/submit", methods=['POST'])
def submit_form():
    try:
        # Získání dat z formuláře
        sender_name = request.form.get('sender_name', '').strip()
        sender_address = request.form.get('sender_address', '').strip()
        sender_postal = request.form.get('sender_postal', '').strip()
        recipient_name = request.form.get('recipient_name', '').strip()
        recipient_address = request.form.get('recipient_address', '').strip()
        recipient_postal = request.form.get('recipient_postal', '').strip()
        weight = request.form.get('weight', '').strip()
        package_type = request.form.get('package_type', '').strip()
        insurance = 'insurance' in request.form  # checkbox
        note = request.form.get('note', '').strip()

        # Validace povinných polí
        required_fields = {
            'sender_name': sender_name,
            'sender_address': sender_address,
            'sender_postal': sender_postal,
            'recipient_name': recipient_name,
            'recipient_address': recipient_address,
            'recipient_postal': recipient_postal,
            'weight': weight,
            'package_type': package_type
        }

        missing_fields = [field for field, value in required_fields.items() if not value]
        if missing_fields:
            return f"❌ Chyba: Chybí povinná pole: {', '.join(missing_fields)}", 400

        # Validace váhy
        try:
            weight_float = float(weight)
            if weight_float <= 0:
                return "❌ Chyba: Váha musí být kladné číslo!", 400
        except ValueError:
            return "❌ Chyba: Váha musí být validní číslo!", 400

        # Vytvoření slovníku s daty
        shipment = {
            'sender_name': sender_name,
            'sender_address': sender_address,
            'sender_postal': sender_postal,
            'recipient_name': recipient_name,
            'recipient_address': recipient_address,
            'recipient_postal': recipient_postal,
            'weight': weight_float,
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

        return "✅ Zásilka byla úspěšně odeslána a uložena! 📮 uwu"

    except json.JSONDecodeError:
        return "❌ Chyba: Problém s čtením JSON souboru!", 500
    except IOError as e:
        return f"❌ Chyba: Nelze uložit data - {str(e)}", 500
    except Exception as e:
        return f"❌ Chyba: {str(e)}", 500

if __name__ == "__main__":
    app.run(debug=True)
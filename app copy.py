

from locale import normalize

from flask import Flask,request,jsonify
from flask_cors import CORS
import gspread
from oauth2client.service_account import ServiceAccountCredentials
from datetime import datetime
from rapidfuzz import process
import re

app=Flask(__name__)
CORS(app)

import os
print("RUNNING FILE:", os.path.abspath(__file__))
print("APP STARTED")

scope=[
'https://spreadsheets.google.com/feeds',
'https://www.googleapis.com/auth/drive'
]

creds=ServiceAccountCredentials.from_json_keyfile_name(
'service-account.json',
scope
)

client=gspread.authorize(creds)

sheet=client.open("OAIInsuranceAgent")

customers=sheet.worksheet("Customers")
faq=sheet.worksheet("FAQ")
interactions=sheet.worksheet("Interactions")
def clean_phone(phone_str):
    # Extract only the digits
    return re.sub(r'\D', '', str(phone_str))
def normalize(phone):
    return ''.join(filter(str.isdigit, str(phone)))

@app.route('/')
def home():
    return "server alive"
@app.route('/lookup', methods=['POST'])
def lookup():
    print("RAW:", request.json)

    phone = clean_phone(request.json.get("phone", ""))

    rows = customers.get_all_records()

    print("CLEANED PHONE RECEIVED:", phone)

    phone = normalize(request.json.get("phone", ""))

    rows = customers.get_all_records()

    for row in rows:
        row_phone = normalize(row.get("phone", ""))

        print("COMPARE:", phone, row_phone)

        if row_phone == phone:
            return jsonify({
                "found": True,
                "first_name": row.get("first_name"),
                "last_name": row.get("last_name"),
                "status": row.get("status"),
                "docs": row.get("docs_needed")
            })

    return jsonify({"found": False})
# faq endpoint
@app.route('/faq',methods=['POST'])
def faq_lookup():

    print("FAQ REQUEST:", request.json)

    question = request.json.get("question", "")

    rows = faq.get_all_records()

    # Match against question column
    questions = [r["question"] for r in rows]

    best_match = process.extractOne(
        question,
        questions
    )

    if not best_match:
        return jsonify({
            "answer":"I'm sorry, I couldn't find that information."
        })

    match = best_match[0]

    print("MATCHED:", match)

    for row in rows:

        if row["question"] == match:

            return jsonify({
                "answer": row["answer"]
            })

    return jsonify({
        "answer":"I'm sorry, I couldn't find that information."
    })
# log interaction endpoint
@app.route('/log',methods=['POST'])
def log():

    data=request.json

    interactions.append_row([

        datetime.now().isoformat(),
        data.get("caller_name","Unknown"),
        data.get("phone","Unknown"),
        data.get("summary",""),
        data.get("sentiment","neutral")

    ])

    return jsonify({
        "success":True
    })

if __name__ == '__main__':
    app.run(port=5055, debug=True)


from flask import Flask, request, jsonify

# app = Flask(__name__)

# @app.route('/')
# def home():
#     return "server alive"

# @app.route('/lookup', methods=['POST'])
# def lookup():
#     print("LOOKUP HIT")

#     phone = request.json.get("phone")

#     return jsonify({
#         "found": True,
#         "phone_received": phone
#     })

# if __name__ == '__main__':
#     app.run(port=5055, debug=True)


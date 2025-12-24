from flask import Flask, render_template, request, jsonify
from openai import OpenAI

app = Flask(__name__)

# ---- You can replace this with your own OpenAI key ----
client = OpenAI(api_key="YOUR_API_KEY")  # optional, for AI responses

# ---- Example user data ----
user_data = {
    "name": "Santhosh",
    "balance": 12500.75,
    "union":3000.75,
    "axis":5000.0,
    "reserve":2000.25,
    "issues": [
        {"desc":"deal for the service issue","contact number":9381525898},
        {"desc":"deal for the transaction issue","contact number":9381525888},
        {"desc":"deal for the other query issues","contact number":9966654436},
],
    "transaction": [
        {"date": "2025-11-01", "desc": "Electric Bill", "amount": -1200},
        {"date": "2025-10-28", "desc": "Salary Credit", "amount": +25000},
        {"date": "2025-10-20", "desc": "Groceries", "amount": -4500},
    ],
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_msg = request.json["message"]

    # Simple local logic (no internet AI needed)
    if "balance" in user_msg.lower():
        reply = f"Your current account balance is ₹{user_data['balance']}."
    elif "union" in user_msg.lower():
        reply = f"your union bank account details ₹{user_data['union']}."
    elif "axis" in user_msg.lower():
        reply = f"your axis bank account details ₹{user_data['axis']}."
    elif "reserve" in user_msg.lower():
        reply = f"your reserve bank account details ₹{user_data['reserve']}."
    elif "issues" in user_msg.lower():
        reply = "if you have some issues then use these contacts\n"
        for t in user_data["issues"]:
            reply += f"{t['desc']}- ({t['contact number']})\n"
    elif "transaction" in user_msg.lower():
        reply = "Here are your recent transactions:\n"
        for t in user_data["transaction"]:
            reply += f"- {t['date']}: {t['desc']} ({t['amount']})\n"
    else:
        reply = "I'm your banking assistant. You can ask about your balance or transactions."

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True,port=5001)

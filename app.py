from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return "Serveur WhatsApp Pluviométrie OK"

@app.route("/whatsapp", methods=["POST"])
def whatsapp():
    print("📩 Message reçu de Twilio")
    print(request.form)
    return "OK", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)

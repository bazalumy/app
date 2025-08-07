from flask import Flask, jsonify

app = Flask(__name__)

@app.get("/")
def home():
    return "<h1>Olá, Bazalumy! 🚀</h1><p>App Python no Render a bombar.</p>"

@app.get("/api/ping")
def ping():
    return jsonify(status="ok", message="pong")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

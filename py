from flask import Flask, request, jsonify

app = Flask(__name__)

# صفحة رئيسية
@app.route("/")
def home():
    return "Welcome to my test website!"

# endpoint بسيط
@app.route("/api/data")
def data():
    return jsonify({"message": "This is some data", "status": "ok"})

# login بسيط (fake)
@app.route("/login", methods=["POST"])
def login():
    username = request.json.get("username")
    password = request.json.get("password")

    if username == "admin" and password == "1234":
        return jsonify({"status": "success"})
    else:
        return jsonify({"status": "fail"}), 401

# endpoint يستهلك وقت (باش تختبر الضغط)
@app.route("/slow")
def slow():
    import time
    time.sleep(2)  # تأخير 2 ثواني
    return "Slow response"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

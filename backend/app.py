from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Flask Backend is running"

@app.route("/submit", methods=["POST"])
def submit():
    data = request.get_json()
    print(data)

    return jsonify({
        "message": "Data received successfully",
        "name": data.get("name"),
        "email": data.get("email")
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

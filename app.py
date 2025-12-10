from flask import Flask, request, render_template
import time

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def login():
    username = request.form["username"]
    password = request.form["password"]
    ip = request.remote_addr
    timestamp = time.time()

    # Ghi log
    with open("login_log.csv", "a") as f:
        f.write(f"{timestamp},{ip},{username},{password}\n")

    # Mặc định cho thất bại để tạo dữ liệu
    return "Login failed", 401

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)

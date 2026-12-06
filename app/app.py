from flask import Flask, render_template

app = Flask(__name__)
app.config["SECRET_KEY"] = "development-only-change-before-deployment"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/health")
def health():
    return {"status": "ok", "application": "Barangay Health Center Patient Queue and Records Management System"}

if __name__ == "__main__":
    # Development server for the M2 application skeleton only.
    app.run(host="127.0.0.1", port=5000, debug=True)

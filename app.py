from flask import Flask, render_template, redirect, jsonify
from database import load_data

app = Flask("__name__")

@app.route("/")
def run():
    jobs_data = load_data()
    return render_template("index.html", welcome = "JERYCODE CAREER CENTER", jobs = jobs_data)

@app.route("/api/data")
def api():
    jobs_data = load_data()
    return jsonify(jobs_data)

if __name__ == "__main__":
    app.run(debug=True)
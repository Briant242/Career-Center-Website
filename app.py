from flask import Flask, render_template, redirect, jsonify

app = Flask("__name__")

jobs_data = [
        {'id': 1, 'name': "Data Analyst", 'location': "Surabaya, Indonesia", 'salary': "Rp. 18,000,000.00"},
        {'id': 2, 'name': "Back-End Developer", 'location': "Remote", 'salary': "$. 45,000.00"},
        {'id': 3, 'name': "Front-End Developer", 'location': "Remote", 'salary': "$. 45,000.00"},
        {'id': 4, 'name': "Cyber Security", 'location': "Remote", 'salary': "$. 45,000.00"},
        {'id': 5, 'name': "Dev-Ops", 'location': "Remote", 'salary': "$. 45,000.00"},
        {'id': 6, 'name': "Marketing", 'location': "Surabaya, Indonesia", 'salary': "Rp. 8,000,000.00"}
    ]

@app.route("/")
def run():
    print("Application is running!")
    return render_template("index.html", welcome = "JERYCODE CAREER CENTER", jobs = jobs_data)

@app.route("/api/data")
def api():
    return jsonify(jobs_data)

if __name__ == "__main__":
    app.run(debug=True)
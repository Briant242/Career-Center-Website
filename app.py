from flask import Flask, render_template

app = Flask("__name__")

@app.route("/")
def run():
    print("Application is running!")
    return render_template("index.html", welcome="JERYCODE CAREER CENTER")

if __name__ == "__main__":
    app.run(debug=True)
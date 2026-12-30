from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=["GET", "POST"])
def hello():
    if request.method == "GET":
        return render_template("index.html")
    if request.method == "POST":
        return render_template("greet.html", human=request.form.get("person", "HACKER!!!"), age=request.form.get("age", "unknown"), password=request.form["password"])

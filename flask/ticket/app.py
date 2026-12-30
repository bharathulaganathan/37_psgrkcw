from flask import Flask, render_template, request

app = Flask(__name__)

bookings = []

movies = ["Irandu Vaanam", "AOT", "3", "Day Dreamer", "Premam"]


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "GET":
        return render_template("booking.html", movies=movies)
    if request.method == "POST":
        human = request.form["person"]
        movie = request.form["movie"]
        if movie not in movies:
            return render_template("booking.html",movies=movies, message=f"{movie} not screened")
        bookings.append({"name":human, "movie":movie})
        return render_template("success.html", name=human, movie=movie)

@app.route("/bookings")
def check_bookings():
    return render_template("check_bookings.html", bookings=bookings)
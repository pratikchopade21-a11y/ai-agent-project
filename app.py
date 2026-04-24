from flask import Flask, render_template, request, url_for
from agent import run_agent

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    output = None
    poster = None

    if request.method == "POST":
        user_input = request.form["query"]

        print("User Input:", user_input)

        result, image = run_agent(user_input)

        output = result
        poster = image

    return render_template("index.html", output=output, poster=poster)


if __name__ == "__main__":
    app.run(debug=True)
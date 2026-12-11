from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
messages = []

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form.get("name")
        message = request.form.get("message")
        if name and message:
            messages.append({"name": name, "message": message})
        return redirect(url_for("home"))
    return render_template("index.html", messages=messages)

@app.route("/about")
def about():
    return "<h1>About</h1><p>Made at Buildathon 2</p><a href='/'>Home</a>"

@app.route("/hello/<name>")
def hello(name):
    return f"<h1>Hello, {name}! 👋</h1><a href='/'>Home</a>"

if __name__ == "_main_":
    app.run(debug=True, port=8000)
    

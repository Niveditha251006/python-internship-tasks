
from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    message = ""

    if request.method == "POST":
        name = request.form.get("name", "").strip()

        if name:
            message = f"Hello, {name}! Welcome to Flask App."
        else:
            message = "Please enter your name."

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Flask Mini Project</title>
    </head>
    <body>
        <h2>Welcome to Flask App</h2>

        <form method="POST">
            <label>Enter your name:</label>
            <input type="text" name="name" required>
            <button type="submit">Submit</button>
        </form>

        <h3>{message}</h3>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)

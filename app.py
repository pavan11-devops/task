from flask import Flask, render_template_string, request

app = Flask(__name__)

html_code = """
<!DOCTYPE html>
<html>
<head>
    <title>Movie Ticket Booking</title>
    <style>
        body {
            font-family: Arial;
            background-color: #f2f2f2;
            text-align: center;
            padding-top: 50px;
        }
        .box {
            background: white;
            width: 400px;
            margin: auto;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0px 0px 10px gray;
        }
        input, select {
            width: 90%;
            padding: 10px;
            margin: 10px;
        }
        button {
            background: green;
            color: white;
            padding: 10px 20px;
            border: none;
            cursor: pointer;
        }
        h2 {
            color: #333;
        }
    </style>
</head>
<body>

<div class="box">
    <h2>Movie Ticket Booking</h2>

    <form method="POST">
        <input type="text" name="name" placeholder="Enter Your Name" required><br>

        <select name="movie" required>
            <option value="">Select Movie</option>
            <option>Pushpa 2</option>
            <option>Salaar</option>
            <option>Devara</option>
            <option>Kalki</option>
        </select><br>

        <input type="number" name="tickets" placeholder="Number of Tickets" required><br>

        <button type="submit">Book Now</button>
    </form>

    {% if message %}
        <h3>{{ message }}</h3>
    {% endif %}
</div>

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    message = ""

    if request.method == "POST":
        name = request.form["name"]
        movie = request.form["movie"]
        tickets = request.form["tickets"]

        message = f"{name}, your {tickets} ticket(s) for '{movie}' are booked successfully!"

    return render_template_string(html_code, message=message)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

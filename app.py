from flask import Flask, render_template

app = Flask(__name__)


# Display the main dashboard
@app.route("/")
def dashboard():
    return render_template("index.html")


# Start the Flask development server
if __name__ == "__main__":
    app.run(debug=True)

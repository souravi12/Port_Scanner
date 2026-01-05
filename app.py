from flask import Flask, render_template, request
from scanner import scan_ports   # IMPORT your function

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    open_ports = []
    target = ""

    if request.method == "POST":
        target = request.form["target"]
        start_port = int(request.form["start_port"])
        end_port = int(request.form["end_port"])

        open_ports = scan_ports(target, start_port, end_port)

    return render_template("index.html",
                           open_ports=open_ports,
                           target=target)

if __name__ == "__main__":
    app.run(debug=True)

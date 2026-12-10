import os
from flask import Flask, jsonify

app = Flask(__name__)

contador_visitas = 0

@app.route("/", methods=["GET"])
def index():
    global contador_visitas

    contador_visitas = contador_visitas + 1

    return (
        jsonify(
            {
                "status": "ok",
                "visits": contador_visitas,
            }
        ),
        200,
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)

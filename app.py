from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/api/favorito")
def favorito():
    return jsonify(
        nombre="Brandon Eduardo Pablo Garcia",
        cancion="The Weeknd - Stargirl Interlude ft. Lana Del Rey",
    )


if __name__ == "__main__":
    app.run(port=5000)
from pathlib import Path

from dotenv import dotenv_values
from flask import Flask, Response, jsonify, request

from controllers import operation

app = Flask(__name__)


def get_port() -> int:
    config = dotenv_values(Path(__file__).with_name(".env"))
    return int(config.get("PORT") or "5000")


@app.route("/")
def server_info() -> str:
    return "My server"


@app.route("/author")
def author() -> Response:
    return jsonify({"name": "Илья", "course": None, "age": None})


@app.route("/sum")
def runner() -> Response:
    a = request.args.get("a", type=int)
    b = request.args.get("b", type=int)
    return jsonify({"sum": operation(a, b)})


if __name__ == "__main__":
    app.run(debug=True, port=get_port())

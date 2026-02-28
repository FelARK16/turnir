
import os
from flask import Flask, request, Response, send_from_directory
from turnir import OLIMP, roundrobin

app = Flask(__name__, static_folder="static")


@app.get("/")
def index():
    # отдаём static/index.html
    return send_from_directory("static", "index.html")


@app.post("/api/bracket.png")
def bracket_png():
    data = request.get_json(force=True)

    mode = data.get("mode", "olimp")     # "olimp" или "roundrobin"
    name = data.get("name", "Tournament")
    teams = data.get("teams", [])
    x = len(teams)

    if x == 0:
        return Response("No teams provided", status=400)

    if mode == "olimp":
        img_bytes = OLIMP(name, x, teams, preview=False)
    elif mode == "roundrobin":
        img_bytes = roundrobin(name, x, teams, preview=False)
    else:
        return Response("Unknown mode", status=400)

    return Response(img_bytes, mimetype="image/png")


if name == "main":
    port = int(os.environ.get("PORT", "8000"))
    app.run(host="0.0.0.0", port=port, debug=False)

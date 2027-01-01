"""Raccourcisseur de liens avec Flask."""
import secrets
from urllib.parse import urlparse

from flask import Flask, abort, jsonify, redirect, request


def creer_app():
    app = Flask(__name__)
    liens = {}

    @app.post("/raccourcir")
    def raccourcir():
        url = str((request.get_json(silent=True) or {}).get("url", ""))
        if urlparse(url).scheme not in ("http", "https") or not urlparse(url).netloc:
            return jsonify(erreur="URL http(s) attendue"), 400
        code = secrets.token_urlsafe(5)
        liens[code] = url
        return jsonify(code=code), 201

    @app.get("/<code>")
    def suivre(code):
        if code not in liens:
            abort(404)
        return redirect(liens[code])

    return app


if __name__ == "__main__":
    creer_app().run()

"""Lancer : python flask_bases.py puis ouvrir http://127.0.0.1:5000"""
from flask import Flask, jsonify, request

app = Flask(__name__)


@app.get("/")
def accueil():
    return "Bonjour depuis Flask"


@app.get("/salut/<nom>")
def salut(nom):
    return jsonify(message=f"Salut {nom}")


@app.post("/somme")
def somme():
    nombres = (request.get_json(silent=True) or {}).get("nombres")
    if not isinstance(nombres, list) or not all(isinstance(n, (int, float)) for n in nombres):
        return jsonify(erreur="liste 'nombres' attendue"), 400
    return jsonify(somme=sum(nombres))


if __name__ == "__main__":
    app.run(debug=False)

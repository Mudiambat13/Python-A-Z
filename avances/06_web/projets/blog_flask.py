"""Mini blog Flask avec formulaire (gabarit à échappement automatique)."""
from flask import Flask, redirect, render_template_string, request, url_for

PAGE = """<!doctype html><meta charset="utf-8"><title>Mini blog</title>
<h1>Mini blog</h1>
<form method="post">
  <input name="titre" placeholder="Titre" required>
  <textarea name="texte" placeholder="Texte" required></textarea>
  <button>Publier</button>
</form>
{% for a in articles %}<h2>{{ a.titre }}</h2><p>{{ a.texte }}</p>{% endfor %}"""


def creer_app():
    app = Flask(__name__)
    articles = []

    @app.route("/", methods=["GET", "POST"])
    def index():
        if request.method == "POST":
            titre = request.form.get("titre", "").strip()
            texte = request.form.get("texte", "").strip()
            if titre and texte:
                articles.insert(0, {"titre": titre, "texte": texte})
            return redirect(url_for("index"))
        return render_template_string(PAGE, articles=articles)

    return app


if __name__ == "__main__":
    creer_app().run()

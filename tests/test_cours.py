"""Exécute chaque script du cours et vérifie le comportement des projets."""
import asyncio
import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parent.parent

# Réponses clavier simulées pour les scripts interactifs
ENTREES = {
    "boite de dialogue/main.py": "5",
    "presentator.py": "Ana\nK\n20\nKolwezi",
    "carte_identite.py": "Ana\nDev\nKolwezi",
    "convertisseur_devises.py": "2800\n10",
    "partage_facture.py": "100\n10\n4",
    "les conditions/main.py": "20",
    "exercise_1.py": "-2",
    "exercise_2.py": "2024",
    "exercise_3.py": "1\n2\n3",
    "exercise_4.py": "100\n16",
    "exercise_5.py": "7",
    "exercise_6.py": "\n".join(map(str, range(1, 11))),
    "exercise_7.py": "2\n2024",
    "exercise_8.py": "1\n10\n5",
    "exercise_9.py": "abc123",
    "exercise_10.py": "Esope reste ici et se repose",
    "liste_de_taches.py": "1\nlire\n3\n1\n2\n0",
    "repertoire.py": "1\nana\n099\n3\n0",
    "analyse_texte.py": "le chat et le chien",
    "calculatrice.py": "3 + 4\n1 / 0\nq",
    "saisie_robuste.py": "abc\n15",
    "compte_a_rebours.py": "2030-01-01",
}
# Lancés par le serveur web, ou écrivant des données personnelles : testés à part
IGNORES = {"flask_bases.py", "blog_flask.py", "raccourcisseur.py",
           "fastapi_bases.py", "api_taches.py", "journal.py",
           "carnet_json.py", "taches.py"}

SCRIPTS = sorted(
    p for dossier in ("Debutants", "intermediares", "avances", "expert", "analyse_de_donnees")
    for p in (RACINE / dossier).rglob("*.py")
    if p.name not in IGNORES and "outils" not in p.parts
)


@pytest.mark.parametrize("script", SCRIPTS, ids=lambda p: p.relative_to(RACINE).as_posix())
def test_script_s_execute(script):
    chemin = script.as_posix()
    entree = next((v for k, v in ENTREES.items() if chemin.endswith("/" + k)), "")
    r = subprocess.run([sys.executable, str(script)], input=entree + "\n",
                       capture_output=True, text=True, encoding="utf-8",
                       timeout=60, env={**__import__("os").environ, "PYTHONIOENCODING": "utf-8"})
    assert r.returncode == 0, r.stderr


def charger(chemin):
    spec = importlib.util.spec_from_file_location(Path(chemin).stem, RACINE / chemin)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def test_banque():
    m = charger("avances/01_classes/projets/banque.py")
    compte = m.Compte("A", 100)
    with pytest.raises(m.SoldeInsuffisant):
        compte.retirer(200)
    assert compte.solde == 100


def test_stock_annule_la_vente_impossible():
    m = charger("avances/05_sqlite/projets/stock.py")
    base = m.creer()
    m.ajouter(base, "savon", 1.0, 2)
    with pytest.raises(ValueError):
        m.vendre(base, "savon", 5)
    assert base.execute("SELECT quantite FROM produit").fetchone()[0] == 2
    assert base.execute("SELECT COUNT(*) FROM vente").fetchone()[0] == 0


def test_cesar_et_file():
    m = charger("intermediares/les fonctions/projets/chiffre_cesar.py")
    assert m.dechiffrer(m.chiffrer("Zèbre, abc !", 5), 5) == "Zèbre, abc !"
    f = charger("expert/projets/file_de_travail.py")
    assert asyncio.run(f.traiter(range(4))) == [0, 1, 4, 9]


def test_fichiers(tmp_path):
    j = charger("avances/04_fichiers/projets/journal.py")
    j.ajouter("test", tmp_path / "j.txt")
    assert j.lire(tmp_path / "j.txt")[0].endswith("test")
    c = charger("avances/04_fichiers/projets/carnet_json.py")
    c.enregistrer({"a": "1"}, tmp_path / "c.json")
    assert c.charger(tmp_path / "c.json") == {"a": "1"}
    t = charger("avances/05_sqlite/projets/taches.py")
    base = t.ouvrir(tmp_path / "t.db")
    t.terminer(base, t.ajouter(base, "x"))
    assert t.lister(base) == [(1, "x", 1)]


def test_flask():
    bases = charger("avances/06_web/flask_bases.py").app.test_client()
    assert bases.post("/somme", json={"nombres": [1, 2]}).json == {"somme": 3}
    assert bases.post("/somme", json={"nombres": "x"}).status_code == 400
    blog = charger("avances/06_web/projets/blog_flask.py").creer_app().test_client()
    page = blog.post("/", data={"titre": "<script>", "texte": "t"}, follow_redirects=True)
    assert "&lt;script&gt;" in page.text
    liens = charger("avances/06_web/projets/raccourcisseur.py").creer_app().test_client()
    assert liens.post("/raccourcir", json={"url": "javascript:alert(1)"}).status_code == 400
    code = liens.post("/raccourcir", json={"url": "https://python.org"}).json["code"]
    assert liens.get(f"/{code}").status_code == 302


def test_fastapi():
    from fastapi.testclient import TestClient

    api = TestClient(charger("avances/06_web/projets/api_taches.py").creer_app())
    assert api.post("/taches", json={"titre": "a"}).status_code == 201
    assert api.put("/taches/1", json={"titre": "a", "faite": True}).json()["faite"]
    assert api.delete("/taches/1").status_code == 204
    assert api.delete("/taches/1").status_code == 404
    bases = TestClient(charger("avances/06_web/fastapi_bases.py").app)
    assert bases.post("/articles", json={"nom": "x", "prix": -1}).status_code == 422

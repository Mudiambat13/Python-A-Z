"""API CRUD de tâches. Lancer : uvicorn api_taches:app --reload"""
from itertools import count

from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel, Field


class Tache(BaseModel):
    titre: str = Field(min_length=1)
    faite: bool = False


def creer_app():
    app = FastAPI(title="API de tâches")
    taches = {}
    numeros = count(1)

    def verifier(identifiant):
        if identifiant not in taches:
            raise HTTPException(404, "Tâche introuvable")

    @app.get("/taches")
    def lister():
        return [{"id": i, **t.model_dump()} for i, t in taches.items()]

    @app.post("/taches", status_code=201)
    def creer(tache: Tache):
        identifiant = next(numeros)
        taches[identifiant] = tache
        return {"id": identifiant, **tache.model_dump()}

    @app.put("/taches/{identifiant}")
    def modifier(identifiant: int, tache: Tache):
        verifier(identifiant)
        taches[identifiant] = tache
        return {"id": identifiant, **tache.model_dump()}

    @app.delete("/taches/{identifiant}", status_code=204)
    def supprimer(identifiant: int):
        verifier(identifiant)
        del taches[identifiant]
        return Response(status_code=204)

    return app


app = creer_app()

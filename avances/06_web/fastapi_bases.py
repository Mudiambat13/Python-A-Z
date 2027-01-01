"""Lancer : uvicorn fastapi_bases:app --reload  (documentation sur /docs)"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Bases FastAPI")


class Article(BaseModel):
    nom: str = Field(min_length=1)
    prix: float = Field(gt=0)


articles: dict[int, Article] = {}


@app.post("/articles", status_code=201)
def creer(article: Article):
    identifiant = len(articles) + 1
    articles[identifiant] = article
    return {"id": identifiant, **article.model_dump()}


@app.get("/articles/{identifiant}")
def lire(identifiant: int):
    if identifiant not in articles:
        raise HTTPException(404, "Article introuvable")
    return articles[identifiant]


from fastapi import FastAPI
from backend.services.recommender import RecommenderService

app=FastAPI()
svc=RecommenderService()

@app.get("/")
def home():
    return {"status":"ok"}

@app.post("/recommend")
def rec(req: dict):
    pid=req["patient_id"]
    recs=svc.recommend(pid)
    return {"recommendations":[{"drug_id":d,"score":s} for d,s in recs]}

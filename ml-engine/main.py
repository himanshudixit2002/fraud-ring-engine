from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from redis import Redis
from neo4j import GraphDatabase
import torch
from model import FraudGATModel

app = FastAPI(title="Fraud Ring Engine ML API")

# Connect to Redis and Memgraph
redis_client = Redis(host='redis', port=6379, db=0, decode_responses=True)
neo4j_driver = GraphDatabase.driver("bolt://memgraph:7687", auth=("", ""))

# Initialize Model
model = FraudGATModel(in_channels=3, hidden_channels=16, out_channels=1)
model.eval()

class FraudScoreRequest(BaseModel):
    user_id: str

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/score")
def get_fraud_score(request: FraudScoreRequest):
    user_id = request.user_id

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
    
    # 1. Fetch feature from Redis
    tx_count = redis_client.get(f"user_tx_count:{user_id}")
    tx_count = float(tx_count) if tx_count else 0.0

    # 2. Query 2-hop neighborhood from Memgraph
    # We will simply count degrees in a 2-hop radius for a basic graph feature
    with neo4j_driver.session() as session:
        result = session.run("""
            MATCH (u:User {id: $user_id})-[:TRANSACTS]->(c:Card)<-[:TRANSACTS]-(u2:User)
            RETURN count(DISTINCT u2) as two_hop_users, count(DISTINCT c) as one_hop_cards
        """, user_id=user_id)
        record = result.single()
        if not record:
            two_hop_users = 0
            one_hop_cards = 0
        else:
            two_hop_users = record["two_hop_users"]
            one_hop_cards = record["one_hop_cards"]
            
    # 3. Create dummy edge indices and features for the GNN model
    # Node features: [tx_count, one_hop_cards, two_hop_users]
    x = torch.tensor([[tx_count, float(one_hop_cards), float(two_hop_users)]], dtype=torch.float32)
    
    # Edge index: Self-loop for single node
    edge_index = torch.tensor([[0], [0]], dtype=torch.long)
    
    # 4. Forward pass
    with torch.no_grad():
        score_logit = model(x, edge_index)
        score_prob = torch.sigmoid(score_logit).item()
        
    return {
        "user_id": user_id,
        "fraud_probability": score_prob,
        "features": {
            "tx_count": tx_count,
            "one_hop_cards": one_hop_cards,
            "two_hop_users": two_hop_users
        }
    }

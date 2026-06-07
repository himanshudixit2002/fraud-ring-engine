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

<div align="center">
  <h1>🚨 Real-Time Graph AI Fraud Ring Engine 🚨</h1>
  <p><i>An end-to-end, production-ready system for detecting coordinated financial fraud using Temporal Graph Neural Networks (T-GNNs).</i></p>

  [![Java](https://img.shields.io/badge/Java-Spring_Boot-green.svg)](https://spring.io/projects/spring-boot)
  [![Flink](https://img.shields.io/badge/Apache-Flink-e6522c.svg)](https://flink.apache.org/)
  [![Kafka](https://img.shields.io/badge/Apache-Kafka-black.svg)](https://kafka.apache.org/)
  [![Python](https://img.shields.io/badge/Python-FastAPI-blue.svg)](https://fastapi.tiangolo.com/)
  [![PyTorch](https://img.shields.io/badge/PyTorch-Geometric-ee4c2c.svg)](https://pyg.org/)
  [![Memgraph](https://img.shields.io/badge/GraphDB-Memgraph-fb6e00.svg)](https://memgraph.com/)
</div>

---

## 📖 Overview

Modern financial fraud is rarely committed in isolation. Fraudsters operate in **rings**, sharing compromised devices, IP addresses, and merchant terminals. Traditional rules-based systems and tabular machine learning models fail to catch these complex, multi-hop relationships.

This project is a complete microservices architecture that ingests transaction streams, continuously updates a highly-connected graph database, and evaluates subgraphs in real-time using a **Graph Attention Network (GAT)** to assign fraud probability scores.

## 🏗️ Architecture & Tech Stack

Our pipeline operates in milliseconds, passing data through 4 key stages:

1. **Event Ingestion (Java Spring Boot):** Exposes a high-throughput REST API that acts as the entry point for credit card transactions, immediately publishing them to **Apache Kafka**.
2. **Stream Processing (Apache Flink):** Consumes the Kafka topic, updates temporal features (like rolling transaction counts) in **Redis**, and maps the transaction into Nodes (Users, Cards) and Edges (Transacts) in **Memgraph**.
3. **Graph AI Engine (Python, FastAPI, PyTorch):** Upon request, queries the 2-hop graph neighborhood from Memgraph, combines it with temporal features from Redis, and runs an inference pass through a **PyTorch Geometric** model.
4. **Monitoring (Streamlit):** A live dashboard to visualize scores and graph properties.

## 🚀 Quick Start (Docker Compose)

Everything is fully Dockerized. You can run the entire pipeline with a single command.

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/fraud-ring-engine.git
cd fraud-ring-engine

# 2. Build and start all 9 microservices and databases
./run_simulator.sh
```

### What happens when you run this?
- All infrastructure (Zookeeper, Kafka, Redis, Memgraph, Flink JobManager/TaskManager) spins up.
- The **Ingestion API**, **ML Engine**, and **Dashboard** are built and deployed.
- A **Flink Submitter** container compiles the Flink Java stream processor and automatically submits it to the cluster.
- A **Python Simulator** starts pumping synthetic transactions (both normal and fraudulent) into the pipeline.

## 📊 Live Dashboard & Scoring

Once the simulator is running, open the **Streamlit Dashboard**:
👉 **[http://localhost:8501](http://localhost:8501)**

1. Check your terminal running `./run_simulator.sh`.
2. Look for a line that says `[FRAUD] TX...` or `[NORMAL] TX...` and copy the `userId`.
3. Paste the `userId` into the Dashboard sidebar.
4. Watch the PyTorch model evaluate the risk in real-time based on the evolving graph structure!

## 📂 Repository Structure

```text
fraud-ring-engine/
├── docker-compose.yml       # Orchestrates the entire microservice stack
├── run_simulator.sh         # Startup and simulation wrapper
├── ingestion-api/           # Spring Boot REST API + Kafka Producer
├── stream-processor/        # Apache Flink Java Job (Kafka -> Redis/Memgraph)
├── ml-engine/               # FastAPI + PyTorch Geometric Model
├── dashboard/               # Streamlit real-time monitoring UI
└── simulator/               # Python synthetic data generator
```

## 🧠 The Graph Neural Network Model

The core AI is built using `torch_geometric.nn.GATConv` (Graph Attention Networks). Unlike standard neural networks that only look at a single user's features, the GAT layers allow the model to "pay attention" to the behavior of neighboring nodes (e.g., "Are the cards this user is transacting with also connected to other high-velocity users?"). 

## 🤝 Contributing
Contributions, issues, and feature requests are welcome! Feel free to check the [issues page](https://github.com/YOUR_USERNAME/fraud-ring-engine/issues).

---
*Built for scale. Built to stop fraud.*

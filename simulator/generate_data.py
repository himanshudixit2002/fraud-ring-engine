import time
import random
import requests
from faker import Faker

fake = Faker()

API_URL = "http://localhost:8080/api/v1/transactions"

# Pre-generate some entities for a "fraud ring"
fraud_users = [fake.uuid4() for _ in range(3)]
fraud_cards = [fake.uuid4() for _ in range(2)]

normal_users = [fake.uuid4() for _ in range(100)]
normal_cards = [fake.uuid4() for _ in range(100)]

def generate_transaction(is_fraud=False):
    if is_fraud:
        user_id = random.choice(fraud_users)
        card_id = random.choice(fraud_cards)
        amount = round(random.uniform(1000, 5000), 2)
    else:
        user_id = random.choice(normal_users)
        card_id = random.choice(normal_cards)
        amount = round(random.uniform(5, 100), 2)
        
    return {
        "transactionId": fake.uuid4(),
        "userId": user_id,
        "cardId": card_id,
        "merchantId": fake.uuid4(),
        "amount": amount
    }

if __name__ == "__main__":
    print("Starting transaction simulator...")
    while True:
        # 10% chance of a fraud ring transaction
        is_fraud = random.random() < 0.1
        tx = generate_transaction(is_fraud)
        try:
            res = requests.post(API_URL, json=tx)
            print(f"Sent {'[FRAUD]' if is_fraud else '[NORMAL]'} TX {tx['transactionId']} - Amount: {tx['amount']} - Status: {res.status_code}")
        except Exception as e:
            print(f"Failed to connect to ingestion API: {e}")
        
        time.sleep(random.uniform(0.1, 1.0))

# Minor tweak

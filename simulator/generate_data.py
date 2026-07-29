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


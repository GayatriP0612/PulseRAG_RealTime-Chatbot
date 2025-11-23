import json
import time
import random
from datetime import datetime
from kafka import KafkaProducer
import os

KAFKA_BOOTSTRAP_SERVERS = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "kafka:29092")
TOPIC = "articles-raw"

def get_producer():
    while True:
        try:
            producer = KafkaProducer(
                bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
                value_serializer=lambda v: json.dumps(v).encode('utf-8')
            )
            return producer
        except Exception as e:
            print(f"Waiting for Kafka... {e}")
            time.sleep(5)

def scrape_mock_news():
    # Mock data generation
    headlines = [
        "AI Agents Take Over the World",
        "Python 4.0 Released with No GIL",
        "SpaceX Lands on Mars",
        "New RAG Techniques Improve Accuracy",
        "Kafka vs RabbitMQ: The Ultimate Guide"
    ]
    
    article = {
        "source": "TechNews",
        "url": f"https://technews.com/{random.randint(1000, 9999)}",
        "title": random.choice(headlines),
        "content": "This is a sample article content about the headline. " * 10,
        "published_at": datetime.utcnow().isoformat(),
        "raw_html": "<html><body>...</body></html>",
        "idempotency_key": str(random.randint(100000, 999999))
    }
    return article

if __name__ == "__main__":
    producer = get_producer()
    print("Scraper started...")
    
    while True:
        article = scrape_mock_news()
        producer.send(TOPIC, article)
        print(f"Sent article: {article['title']}")
        time.sleep(30) # Scrape every 30 seconds

from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import json
import os

default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'start_date': datetime(2024, 1, 1),
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=1),
}

dag = DAG(
    'etl_articles',
    default_args=default_args,
    description='ETL pipeline for processing articles',
    schedule_interval=timedelta(minutes=1),
    catchup=False,
)

def consume_from_kafka(**kwargs):
    from kafka import KafkaConsumer
    
    consumer = KafkaConsumer(
        'articles-raw',
        bootstrap_servers='kafka:29092',
        auto_offset_reset='earliest',
        enable_auto_commit=True,
        group_id='airflow-consumer-group',
        consumer_timeout_ms=5000,
        value_deserializer=lambda x: json.loads(x.decode('utf-8'))
    )
    
    messages = []
    for message in consumer:
        messages.append(message.value)
        if len(messages) >= 10: # Batch size
            break
    
    consumer.close()
    return messages

def process_and_load(ti):
    messages = ti.xcom_pull(task_ids='consume_kafka')
    if not messages:
        print("No messages to process")
        return

    from sqlalchemy import create_engine, text
    import chromadb
    from sentence_transformers import SentenceTransformer
    import hashlib
    import re

    # DB Setup
    pg_conn = "postgresql+psycopg2://rag_user:rag_password@postgres/rag_db"
    engine = create_engine(pg_conn)
    
    # Chroma Setup
    chroma_client = chromadb.HttpClient(host='chroma', port=8000)
    collection = chroma_client.get_or_create_collection("articles_v1")
    
    # Embedding Model
    model = SentenceTransformer('all-MiniLM-L6-v2')

    processed_count = 0
    
    for msg in messages:
        # 1. Clean
        content = msg.get('content', '')
        clean_content = re.sub(r'<[^>]+>', '', content)
        clean_content = re.sub(r'\s+', ' ', clean_content).strip()
        
        # 2. Dedupe (Check if exists in DB)
        with engine.connect() as conn:
            result = conn.execute(text("SELECT id FROM articles WHERE url = :url"), {"url": msg['url']})
            if result.fetchone():
                print(f"Skipping duplicate: {msg['url']}")
                continue
            
            # 3. Store Article
            result = conn.execute(
                text("INSERT INTO articles (url, title, content, source, published_at) VALUES (:url, :title, :content, :source, :published_at) RETURNING id"),
                {
                    "url": msg['url'],
                    "title": msg['title'],
                    "content": clean_content,
                    "source": msg['source'],
                    "published_at": msg['published_at']
                }
            )
            article_id = result.fetchone()[0]
            conn.commit()

        # 4. Chunk
        chunk_size = 1000
        overlap = 200
        chunks = []
        start = 0
        while start < len(clean_content):
            end = start + chunk_size
            chunks.append(clean_content[start:end])
            start += chunk_size - overlap

        # 5. Embed & Store in Chroma
        embeddings = model.encode(chunks).tolist()
        ids = [f"{article_id}_{i}" for i in range(len(chunks))]
        metadatas = [{"article_id": article_id, "source": msg['source'], "url": msg['url']} for _ in chunks]
        
        collection.add(
            documents=chunks,
            embeddings=embeddings,
            metadatas=metadatas,
            ids=ids
        )
        processed_count += 1

    print(f"Processed {processed_count} articles")

t1 = PythonOperator(
    task_id='consume_kafka',
    python_callable=consume_from_kafka,
    dag=dag,
)

t2 = PythonOperator(
    task_id='process_and_load',
    python_callable=process_and_load,
    dag=dag,
)

t1 >> t2

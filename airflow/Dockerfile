FROM apache/airflow:2.8.1

USER root
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    build-essential \
    && apt-get clean

USER airflow
RUN pip install --default-timeout=100 --no-cache-dir \
    kafka-python \
    chromadb \
    sentence-transformers \
    google-generativeai \
    psycopg2-binary \
    sqlalchemy \
    "numpy<2.0.0"

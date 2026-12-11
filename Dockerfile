FROM python:3.14.2-slim

WORKDIR /code
ENV PIP_DEFAULT_TIMEOUT=120 PIP_RETRIES=10

RUN pip install --no-cache-dir pandas pyarrow sqlalchemy psycopg2-binary

COPY pipeline/pipeline.py pipeline/ingest_data.py ./

ENTRYPOINT ["python"]


until docker build -t taxi-pipeline:v2 .; do echo "retrying..."; sleep 5; done
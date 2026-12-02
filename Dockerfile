FROM python:3.12-slim

WORKDIR /app

ENV GAMEHUB_DB_PATH=/storage/gamehub.duckdb
ENV GAMEHUB_RAW_DIR=/storage/raw
ENV GAMEHUB_OUTPUT_DIR=/storage/exports

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY scripts/ ./scripts/
COPY gamehub_dbt/ ./gamehub_dbt/

RUN cp gamehub_dbt/profiles.ci.yml gamehub_dbt/profiles.yml

RUN dbt deps --project-dir gamehub_dbt --profiles-dir gamehub_dbt

RUN mkdir -p /storage/raw /storage/exports

CMD ["dbt", "--version"]
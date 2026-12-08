# data-engineering_docker

Hands-on exercises from the Data Engineering Zoomcamp: containerizing a Python
pipeline with Docker and running PostgreSQL locally (developed in GitHub Codespaces).

## Project structure

| Path | Purpose |
|------|---------|
| `pipeline/pipeline.py` | Sample pipeline: builds a small DataFrame and writes `output_day_<day>.parquet` |
| `Dockerfile` | Image for running the pipeline |
| `Dockerfile.db` | Holds the `docker run` command for the Postgres container (not a real Dockerfile) |
| `pyproject.toml`, `uv.lock` | Python dependencies, managed with `uv` |
| `test/` | Tests |
| `output_day_*.parquet` | Generated outputs (safe to delete and regenerate) |

## Prerequisites

- Docker
- [uv](https://docs.astral.sh/uv/)

## Run the pipeline

Locally:

```bash
uv run python pipeline/pipeline.py 12
```

This creates `output_day_12.parquet`. The argument is the day number.

In Docker:

```bash
docker build -t test:pandas .
docker run -it --rm test:pandas 12
```

## Run PostgreSQL

```bash
docker run -d --name pg-taxi \
  -e POSTGRES_USER="root" \
  -e POSTGRES_PASSWORD="root" \
  -e POSTGRES_DB="ny_taxi" \
  -v ny_taxi_postgres_data:/var/lib/postgresql \
  -p 5432:5432 \
  postgres:18
```

| Setting | Value |
|---------|-------|
| Host | `localhost` (from the host) or `pg-taxi` (from a container on the same network) |
| Port | `5432` |
| User / password | `root` / `root` |
| Database | `ny_taxi` |

Connect with `psql`:

```bash
docker exec -it pg-taxi psql -U root -d ny_taxi
```

Useful `psql` commands: `\dt` (list tables), `\d <table>` (describe a table), `\q` (quit).

Stop and clean up:

```bash
docker stop pg-taxi        # stop the container
docker rm pg-taxi          # remove it (data stays in the volume)
docker volume rm ny_taxi_postgres_data   # delete the data too
```

## Troubleshooting

- **`port is already allocated`:** another container or local Postgres is using
  5432. Run `docker ps`, stop the other container, or map a different host port
  (e.g. `-p 5433:5432`).
- **Environment variables ignored:** `POSTGRES_*` only apply the first time the
  volume is initialized. Remove the volume to start fresh.
- **Inside `psql`, shell commands don't work:** type `\q` to exit first.

# Use Python 3.14.2 slim as the base image
FROM python:3.14.2-slim

# Set /code as the working directory inside the container
WORKDIR /code
ENV PATH = "/code/.venv/bin:$PATH"


# Copy uv binary from official uv image (multi-stage build pattern)
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/

# Copy dependency files first (better layer caching)
COPY "pyproject.toml" "uv.lock" ".python-version" ./

# Install dependencies from lock file (ensures reproducible builds)
RUN uv sync --locked

# Install the Python libraries required by the data pipeline
RUN pip install pandas pyarrow



# Copy the pipeline script from the host into the container's working directory
COPY pipeline/pipeline.py .

# Set Python to execute pipeline.py whenever the container starts
# Any arguments passed through docker run are appended to this command
ENTRYPOINT ["uv", "run", "python", "pipeline.py"]

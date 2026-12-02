FROM python:3.11-slim

RUN apt-get update && \
    apt-get install -y --no-install-recommends g++ make cmake python3-pytest && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY . .
ENV PYTHONPATH=/app
CMD ["pytest", "-v"]

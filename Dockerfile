FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    python3 python3-pytest python3-pytest-xdist \
    wget unzip ca-certificates \
    libgl1 libx11-6 libxrandr2 libxinerama1 libxcursor1 libxi6 && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY scripts/setup_esmini.sh scripts/setup_esmini.sh
RUN chmod +x scripts/setup_esmini.sh && ./scripts/setup_esmini.sh

COPY . .
ENV PYTHONPATH=/app
CMD ["pytest", "-v"]

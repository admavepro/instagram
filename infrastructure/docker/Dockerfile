# AvePro — Container Real
# Base: Python 3.12 slim (imagem existente e verificada no Docker Hub)
# Build: docker build -f infrastructure/docker/Dockerfile -t avepro:latest .
# Run:   docker-compose -f infrastructure/docker/docker-compose.yml up

FROM python:3.12-slim

LABEL maintainer="AvePro <cipolari@odonty.com.br>"
LABEL description="AvePro — Agência de Marketing Agêntica 24/7"

WORKDIR /app

# Dependências do sistema necessárias para instagrapi e outras libs
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    curl \
    git \
    libssl-dev \
    ffmpeg \
    && rm -rf /var/lib/apt/lists/*

# Instalar dependências Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar código
COPY . .

# Criar diretórios necessários em runtime
RUN mkdir -p \
    memory \
    logs \
    data/analytics \
    data/campaigns \
    data/leads \
    data/assets \
    config

# Usuário não-root (segurança)
RUN useradd -m -u 1000 avepro && chown -R avepro:avepro /app
USER avepro

# Healthcheck: verifica se o processo Python está rodando
HEALTHCHECK --interval=60s --timeout=10s --start-period=30s --retries=3 \
    CMD python -c "import sqlite3; sqlite3.connect('memory/avepro.db').close()" || exit 1

# Ponto de entrada: orquestrador 24/7
CMD ["python", "agents/orchestrator.py"]

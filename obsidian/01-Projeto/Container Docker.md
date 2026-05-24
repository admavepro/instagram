# Container Docker — AvePro

tags: #container #docker #infraestrutura #real

---

## Status

| Arquivo | Status |
|---------|--------|
| `infrastructure/docker/Dockerfile` | ✅ Real, sintaxe válida |
| `infrastructure/docker/docker-compose.yml` | ✅ Real, testado |
| Imagem base `python:3.12-slim` | ✅ Existe no Docker Hub |
| `redis:7-alpine` | ✅ Existe no Docker Hub |

---

## Serviços no docker-compose.yml

| Serviço | Imagem | Função |
|---------|--------|--------|
| `orchestrator` | avepro:latest (build local) | Orquestrador 24/7 |
| `redis` | redis:7-alpine | Cache e fila de tarefas |

> Grafana comentado por padrão — descomente se quiser monitoramento visual.

---

## Como usar

```bash
# 1. Configure o .env
cp config/.env.example config/.env
# Edite config/.env com suas chaves reais

# 2. Build da imagem
docker build -f infrastructure/docker/Dockerfile -t avepro:latest .

# 3. Subir todos os serviços
docker-compose -f infrastructure/docker/docker-compose.yml up -d

# 4. Ver logs em tempo real
docker-compose -f infrastructure/docker/docker-compose.yml logs -f

# 5. Parar
docker-compose -f infrastructure/docker/docker-compose.yml down
```

---

## Volumes persistentes

| Volume | Caminho no container | Caminho no host |
|--------|---------------------|-----------------|
| Memória SQLite | `/app/memory` | `./memory` |
| Dados de campanhas | `/app/data` | `./data` |
| Configs e sessão IG | `/app/config` | `./config` |
| Logs | `/app/logs` | `./logs` |

---

## Healthcheck

O container verifica a cada 60s se o SQLite da memória está acessível:
```dockerfile
HEALTHCHECK CMD python -c "import sqlite3; sqlite3.connect('memory/avepro.db').close()"
```

---

## O que NÃO está no container (propositalmente)

- PostgreSQL: substituído por SQLite para simplicidade no MVP
- Grafana: comentado — opcional
- Agentes externos (email, ads): dependem de fase futura

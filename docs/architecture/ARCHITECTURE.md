# Arquitetura AvePro — Documento Técnico

## Visão Geral

AvePro é construída sobre o **Hermes Agent (Nous Research)** como motor de raciocínio e memória, com múltiplos agentes especializados comunicando-se via **Model Context Protocol (MCP)**.

## Componentes Principais

### 1. Orquestrador (`agents/orchestrator.py`)
- Loop assíncrono em Python (asyncio)
- Ciclo de 5 minutos por padrão
- Gerencia agenda de tarefas de todos os agentes
- Monitora saúde dos agentes e reinicia em caso de falha

### 2. Agentes Especializados

Cada agente segue a interface:
```python
class BaseAgent:
    async def run(self) -> None: ...
    async def learn_from_metrics(self, metrics: dict) -> None: ...
    async def get_status(self) -> dict: ...
```

### 3. Camada de Memória (Hermes)
- **Episódica**: banco SQLite com FTS5 — campanhas, posts, resultados
- **Procedural**: skills JSON — como publicar, qual horário, qual tom
- **Semântica**: perfis de clientes, nichos, concorrentes

### 4. MCP Server (`mcp/servers/avepro_mcp_server.py`)
- Expõe todas as capacidades da agência como tools MCP
- Permite integração com Claude, Hermes, n8n, Zapier via MCP
- Autenticação OAuth 2.1 PKCE

### 5. Infraestrutura (`infrastructure/`)
- **Docker Compose**: orquestrador + MCP server + DB + Redis + Grafana
- **CI/CD**: GitHub Actions (lint → test → build → deploy)
- **Monitoramento**: Grafana + logs estruturados

## Decisões de Design

| Decisão | Escolha | Motivo |
|---------|---------|--------|
| LLM base | Hermes Agent (Nous Research) | Open-source, memória persistente, MCP nativo |
| Comunicação inter-agentes | MCP Protocol | Padrão aberto, extensível, compatível com Claude |
| Banco de dados | SQLite (dev) / PostgreSQL (prod) | Simplicidade → escalabilidade |
| Deploy | Docker → Modal/Daytona | Portabilidade e custo |
| Linguagem | Python 3.12 | Ecossistema IA mais rico |

## Segurança

- Secrets via variáveis de ambiente (nunca no código)
- `.env` nunca versionado no Git
- Dados de clientes isolados por `client_id`
- Logs sem PII (dados pessoais identificáveis)
- Autenticação MCP com OAuth 2.1

# Guia de Contribuição — AvePro

## Branches

```
main         → produção (estável)
develop      → desenvolvimento ativo
feature/xxx  → novas funcionalidades
fix/xxx      → correções de bugs
agent/xxx    → desenvolvimento de agentes
```

## Padrão de Commits

```
feat: adiciona Content Agent v1
fix: corrige loop do Social Agent
docs: atualiza arquitetura no README
agent: implementa Analytics Agent v1
refactor: melhora sistema de memória
test: adiciona testes do MCP Server
```

## Setup de Desenvolvimento

```bash
git clone https://github.com/admavepro/instagram.git avepro
cd avepro
python -m venv .venv
source .venv/bin/activate   # Linux/Mac
.venv\Scripts\activate      # Windows

pip install -r requirements.txt
cp config/.env.example config/.env
# Edite config/.env

python agents/orchestrator.py
```

## Testes

```bash
pytest tests/ -v
pytest tests/agents/ -v --asyncio-mode=auto
```

## Estrutura de um Novo Agente

1. Crie pasta `agents/nome_do_agente/`
2. Implemente `nome_agent.py` herdando `BaseAgent`
3. Adicione configuração em `agents/nome_do_agente/config.yaml`
4. Registre no `agents/orchestrator.py`
5. Documente em `docs/agents/nome.md`
6. Adicione nota no Obsidian: `obsidian/02-Agentes/`

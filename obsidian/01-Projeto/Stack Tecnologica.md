# Stack Tecnologica — AvePro

tags: #stack #real #auditado

> Auditado em 2026-05-24. Somente tecnologias verificadas e instaladas.

---

## Core — LLM

| Tecnologia | Pacote PyPI | Status | Versao |
|-----------|-------------|--------|--------|
| Anthropic Claude | `anthropic` | ✅ Real e instalavel | 0.104.x |
| OpenAI (fallback) | `openai` | ✅ Real e instalavel | 2.38.x |

> REMOVIDO: `hermes-agent` — NAO EXISTE no PyPI. O Hermes Agent da Nous Research
> e um projeto GitHub que nao tem pacote pip publicado.
> A arquitetura de memoria persistente + skills e implementada por nos
> usando SQLite + Anthropic SDK.

---

## Instagram

| Tecnologia | Pacote | Status |
|-----------|--------|--------|
| Instagram API (privada) | `instagrapi` 2.7.10 | ✅ Real, testavel |

> IMPORTANTE: instagrapi usa a API privada do Instagram.
> Requer conta real. Pode sofrer bloqueio se usada em excesso.
> Para producao: use conta Business com API oficial (Meta Graph API).

---

## Banco de Dados

| Tecnologia | Modulo | Status |
|-----------|--------|--------|
| SQLite + FTS5 | `sqlite3` (built-in Python) | ✅ Testado — 4/4 testes passaram |
| SQLAlchemy (ORM) | `sqlalchemy` 2.0.49 | ✅ Real, instalavel |

---

## Scheduler 24/7

| Tecnologia | Pacote | Status |
|-----------|--------|--------|
| APScheduler | `apscheduler` 3.11.x | ✅ Real, usado no orchestrator |
| schedule | `schedule` 1.2.2 | ✅ Real, backup simples |

---

## Email

| Tecnologia | Pacote | Status |
|-----------|--------|--------|
| SendGrid | `sendgrid` 6.x | ✅ Real |
| Mailchimp | `mailchimp-marketing` 3.0.80 | ✅ Real |

> REMOVIDO: `python-sendgrid` — NAO EXISTE. O correto e `sendgrid`.

---

## Container

| Tecnologia | Status |
|-----------|--------|
| Docker `python:3.12-slim` | ✅ Existe no Docker Hub |
| Docker `redis:7-alpine` | ✅ Existe no Docker Hub |
| docker-compose.yml | ✅ Valido |

---

## Logging

| Tecnologia | Pacote | Status |
|-----------|--------|--------|
| Loguru | `loguru` 0.7.3 | ✅ Real, usado em todos os agentes |
| Rich (terminal) | `rich` 15.0.0 | ✅ Real, usado no orchestrator |

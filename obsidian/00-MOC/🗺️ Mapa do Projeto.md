# Mapa do Projeto — AvePro

> Agencia de Marketing SaaS 24/7 · Modelo Hermes Agent (Nous Research)
> Atualizado: 2026-05-24

---

## Navegacao Rapida

### Regras e Governanca
- [[RULES]] — Regras absolutas do projeto
- [[../01-Projeto/Stack Tecnologica]] — O que e real vs planejado

### Projeto
- [[../01-Projeto/Visao Geral]]
- [[../01-Projeto/Arquitetura do Sistema]]
- [[../01-Projeto/Skills Registradas]]
- [[../01-Projeto/Container Docker]]

### Agentes
- [[../02-Agentes/content-agent/Content Agent]] — ✅ Implementado
- [[../02-Agentes/social-agent/Social Agent]] — 🟡 Implementado
- [[../02-Agentes/analytics-agent/Analytics Agent]] — 🟡 Implementado
- [[../02-Agentes/email-agent/Email Agent]] — 🔴 Planejado
- [[../02-Agentes/ads-agent/Ads Agent]] — 🔴 Planejado
- [[../02-Agentes/seo-agent/SEO Agent]] — 🔴 Planejado

### Workflows (reais)
- [[../03-Workflows/Workflows Implementados]]
- [[../03-Workflows/Fluxo de Publicacao]]

### Roadmap
- [[../05-Roadmap/Roadmap Geral]]

### Referencias
- [[../07-Referencias/Hermes Agent - Nous Research]]

---

## Status Real do Projeto (2026-05-24)

| Componente | Status | Observacao |
|-----------|--------|-----------|
| Estrutura de pastas | ✅ Real | 62 pastas, 54+ arquivos |
| Memory (SQLite+FTS5) | ✅ Testado | 4/4 testes passaram |
| ContentAgent | 🟡 Implementado | Precisa de ANTHROPIC_API_KEY |
| SocialAgent | 🟡 Implementado | Precisa de INSTAGRAM_USERNAME/PASSWORD |
| AnalyticsAgent | 🟡 Implementado | Precisa de conta Instagram Business |
| Orchestrator 24/7 | 🟡 Implementado | APScheduler real, precisa das chaves |
| MCP Server | 🟡 Esqueleto | Handlers precisam ser ligados aos agentes |
| Workflow posting | 🟡 Implementado | Funciona com --dry-run sem credenciais |
| Workflow relatorio | 🟡 Implementado | Precisa de conta Instagram |
| Skills registradas | ✅ Real | 3 skills no banco SQLite |
| Docker container | 🟡 Real | Build valido, precisa do .env |
| GitHub | 🟡 Aguardando push | Estrutura pronta |
| requirements.txt | ✅ Auditado | Sem pacotes fantasma |
| RULES.md | ✅ Real | 8 regras definidas |

### Legenda
- ✅ Implementado E testado com resultado real
- 🟡 Implementado, aguarda credenciais/configuracao para teste completo
- 🔴 Planejado — nao existe nenhum codigo ainda

# AvePro — Agência de Marketing Agêntica 24/7
> Powered by Hermes Agent (Nous Research) · Modelo de Agentes Autônomos

[![Hermes Agent](https://img.shields.io/badge/Hermes%20Agent-Nous%20Research-6C63FF?style=flat-square)](https://hermes-agent.nousresearch.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Em%20Desenvolvimento-orange?style=flat-square)]()

---

## O que é AvePro?

**AvePro** é uma agência de marketing SaaS 100% autônoma, operada por agentes agênticos baseados no modelo **Hermes Agent (Nous Research)**. Os agentes trabalham 24/7, executando campanhas, criando conteúdo, monitorando resultados e otimizando estratégias — sem intervenção humana contínua.

---

## Arquitetura de Agentes (Modelo Hermes)

```
┌─────────────────────────────────────────────────────────────┐
│                    ORQUESTRADOR CENTRAL                     │
│              Hermes Agent · Memória Persistente             │
└──────────────────────┬──────────────────────────────────────┘
                       │ MCP Protocol
        ┌──────────────┼──────────────┐
        │              │              │
   ┌────▼────┐   ┌─────▼────┐  ┌─────▼────┐
   │ CONTENT │   │  SOCIAL  │  │   SEO    │
   │  AGENT  │   │  AGENT   │  │  AGENT   │
   └─────────┘   └──────────┘  └──────────┘
        │              │              │
   ┌────▼────┐   ┌─────▼────┐  ┌─────▼────┐
   │  EMAIL  │   │   ADS    │  │ANALYTICS │
   │  AGENT  │   │  AGENT   │  │  AGENT   │
   └─────────┘   └──────────┘  └──────────┘
```

### Agentes do Sistema

| Agente | Responsabilidade | Status |
|--------|-----------------|--------|
| **Content Agent** | Criação de posts, artigos, roteiros | 🟡 Em dev |
| **Social Agent** | Instagram, TikTok, LinkedIn, X | 🟡 Em dev |
| **SEO Agent** | Keywords, otimização, backlinks | 🔴 Planejado |
| **Email Agent** | Nurturing, automação, newsletters | 🔴 Planejado |
| **Ads Agent** | Meta Ads, Google Ads, automação | 🔴 Planejado |
| **Analytics Agent** | Relatórios, insights, otimização | 🔴 Planejado |

---

## Tecnologias

- **LLM Core**: [Hermes Agent - Nous Research](https://hermes-agent.nousresearch.com) (open-source, memória persistente)
- **Protocolo**: Model Context Protocol (MCP) para comunicação entre agentes
- **Skills**: agentskills.io (skills portáveis e auto-melhoráveis)
- **Plataformas**: Instagram, TikTok, LinkedIn, Meta Ads, Google Ads
- **Memória**: FTS5 recall + LLM summarization (episódica + procedural + semântica)
- **Infraestrutura**: Docker · Deploy serverless (Modal/Daytona)

---

## Estrutura do Repositório

```
avepro/
├── agents/          # Configuração de cada agente
│   ├── content/     # Agente de criação de conteúdo
│   ├── social/      # Agente de redes sociais
│   ├── seo/         # Agente de SEO
│   ├── email/       # Agente de email marketing
│   ├── ads/         # Agente de tráfego pago
│   └── analytics/   # Agente de análise
├── skills/          # Skills Hermes reutilizáveis
│   ├── marketing/
│   ├── social-media/
│   ├── copywriting/
│   └── analytics/
├── memory/          # Armazenamento de memória persistente
│   ├── episodic/    # Memória de campanhas e eventos
│   ├── procedural/  # Skills e procedimentos aprendidos
│   └── semantic/    # Conhecimento sobre clientes e mercado
├── mcp/             # Configuração MCP
│   ├── servers/     # Servidores MCP dos agentes
│   ├── clients/     # Clientes MCP
│   └── tools/       # Ferramentas disponíveis
├── workflows/       # Fluxos de trabalho automatizados
│   ├── campaigns/   # Fluxos de campanha
│   ├── posting/     # Fluxo de publicação
│   ├── reporting/   # Fluxo de relatórios
│   └── lead-gen/    # Geração de leads
├── data/            # Dados do projeto
├── config/          # Configurações de ambiente
├── infrastructure/  # Docker, deploy, monitoramento
│   ├── docker/
│   ├── deploy/
│   └── monitoring/
└── docs/            # Documentação completa
    ├── architecture/
    ├── agents/
    ├── api/
    └── guides/
```

---

## Início Rápido

```bash
# Clone o repositório
git clone https://github.com/admavepro/instagram.git avepro
cd avepro

# Configure o ambiente
cp config/.env.example config/.env
# Edite config/.env com suas chaves de API

# Instale o Hermes Agent
pip install hermes-agent

# Inicie o orquestrador
python agents/orchestrator.py
```

---

## Roadmap

- [x] Estrutura base do projeto
- [ ] Content Agent v1 (Instagram)
- [ ] Social Agent v1 (publicação automática)
- [ ] Analytics Agent v1 (relatório semanal)
- [ ] Email Agent v1 (nurturing básico)
- [ ] Dashboard web (visualização de campanhas)
- [ ] Integração Multi-plataforma
- [ ] Ads Agent v1 (Meta + Google)
- [ ] SEO Agent v1

---

## Contribuição

Veja [docs/guides/CONTRIBUTING.md](docs/guides/CONTRIBUTING.md)

---

## Licença

MIT © AvePro 2026

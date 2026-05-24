# Arquitetura do Sistema — AvePro

tags: #arquitetura #hermes #mcp #agentes

---

## Diagrama de Arquitetura

```
┌─────────────────────────────────────────────────────────────────┐
│                     ORQUESTRADOR CENTRAL                        │
│            Hermes Agent · Memória Persistente · Skills          │
│                    (ciclo 24/7 a cada 5min)                     │
└─────────────────────────────┬───────────────────────────────────┘
                              │
              ┌───────────────┼───────────────┐
              │   MCP PROTOCOL (comunicação)  │
              │                               │
   ┌──────────▼─────────┐       ┌─────────────▼──────────┐
   │   CONTENT AGENT    │       │     SOCIAL AGENT       │
   │ - Posts/Legendas   │       │ - Publicação auto      │
   │ - Roteiros Reels   │       │ - Agendamento          │
   │ - Artigos/Blog     │◄──────│ - Monitoramento        │
   │ - Hashtags         │       │ - Engajamento          │
   └────────────────────┘       └────────────────────────┘
              │                               │
   ┌──────────▼─────────┐       ┌─────────────▼──────────┐
   │    EMAIL AGENT     │       │      ADS AGENT         │
   │ - Newsletter       │       │ - Meta Ads             │
   │ - Nurturing        │       │ - Google Ads           │
   │ - Automação        │       │ - Otimização ROAS      │
   └────────────────────┘       └────────────────────────┘
              │                               │
   ┌──────────▼─────────┐       ┌─────────────▼──────────┐
   │     SEO AGENT      │       │   ANALYTICS AGENT      │
   │ - Keywords         │◄──────│ - Métricas gerais      │
   │ - On-page          │       │ - Relatórios           │
   │ - Backlinks        │       │ - Insights → Agentes   │
   └────────────────────┘       └────────────────────────┘
              │
   ┌──────────▼──────────────────────────────────────────┐
   │                   CAMADA DE MEMÓRIA                  │
   │   Episódica (campanhas)  │  Procedural (skills)     │
   │   Semântica (clientes)   │  FTS5 recall + LLM sum.  │
   └──────────────────────────────────────────────────────┘
```

## Fluxo de Dados

1. **Analytics Agent** coleta métricas diariamente
2. Insights são armazenados na **memória episódica**
3. **Orchestrator** distribui tarefas com base no calendário + insights
4. **Content Agent** cria conteúdo → **Social Agent** publica
5. **Email Agent** dispara sequências → **Ads Agent** amplifica
6. **Analytics Agent** fecha o loop com novos dados

## Protocolo MCP

Todos os agentes se comunicam via **Model Context Protocol (MCP)**:

- Cada agente é um **MCP Server** com suas ferramentas expostas
- O Orquestrador é um **MCP Client** que coordena todos
- Skills são portáveis via `agentskills.io`
- Hermes Agent pode atuar como MCP Server (v0.6.0+)

## Persistência de Memória

```
memory/
├── episodic/    # O que aconteceu (campanhas, posts, resultados)
├── procedural/  # Como fazer (skills aprendidas e refinadas)
└── semantic/    # Quem é (perfil de clientes, nicho, voz)
```

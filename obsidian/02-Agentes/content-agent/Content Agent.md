# 🖊️ Content Agent

tags: #agente #conteudo #copywriting #hermes

---

## Responsabilidade

Criar conteúdo de marketing de alta qualidade, adaptado para cada plataforma e cliente, de forma autônoma e contínua.

## Capacidades

- ✅ Legendas para Instagram/LinkedIn/X
- ✅ Roteiros para Reels e TikTok
- ✅ Artigos para blog
- ✅ Sugestão de hashtags por nicho
- ✅ Adaptação de tom de voz por cliente
- 🔄 Auto-melhoria via métricas de engajamento

## Inputs

| Input | Fonte |
|-------|-------|
| Briefing do cliente | `memory/semantic` |
| Métricas de posts anteriores | `memory/episodic` (via Analytics Agent) |
| Tendências do dia | Analytics Agent → trends |
| Calendário de campanhas | `workflows/campaigns` |

## Outputs

| Output | Destino |
|--------|---------|
| Conteúdo pronto | Social Agent |
| Artefatos de mídia (prompts) | Pasta `data/assets` |
| Skills refinadas | `memory/procedural` |

## Parâmetros de Configuração

```yaml
# agents/content/config.yaml
content_agent:
  model: nous-hermes-3
  temperature: 0.8
  max_tokens: 2000
  platforms:
    - instagram
    - tiktok
    - linkedin
  default_tone: profissional
  learning_enabled: true
  min_engagement_to_learn: 50  # curtidas mínimas para considerar post bom
```

## Métricas de Performance

- Taxa de aprovação dos posts (manual inicial)
- Engajamento médio vs. baseline
- Velocidade de geração (tokens/segundo)
- Posts gerados por dia

## Notas de Desenvolvimento

- [ ] Implementar com Hermes Agent SDK
- [ ] Integrar com memory/episodic para contexto
- [ ] Criar skill de "tom de voz por cliente"
- [ ] Testar com nicho odontológico (Odonty)

*Arquivo: `agents/content/content_agent.py`*

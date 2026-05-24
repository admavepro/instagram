# ⚙️ Fluxo de Publicação — AvePro

tags: #workflow #publicacao #social-agent #content-agent

---

## Diagrama do Fluxo

```
[CALENDÁRIO] ──► [ORCHESTRATOR]
                      │
                      ▼
              [CONTENT AGENT]
              Gera texto + hashtags
              Sugere prompt de imagem
                      │
                      ▼
              [REVISÃO AUTOMÁTICA]
              Checagem de qualidade
              Verificação de compliance
                      │
              ┌───────┴────────┐
              │   Aprovado?    │
              └───────┬────────┘
                ✅ Sim │ ❌ Não → regenera
                      ▼
              [SOCIAL AGENT]
              Formata para cada plataforma
              Agendamento no melhor horário
                      │
                      ▼
         ┌────────────┼────────────┐
         │            │            │
   [Instagram]  [TikTok]     [LinkedIn]
   Publica       Publica       Publica
         │            │            │
         └────────────┴────────────┘
                      │
                      ▼
              [ANALYTICS AGENT]
              Monitora engajamento
              Armazena em memória episódica
                      │
                      ▼
              [LOOP DE APRENDIZADO]
              Atualiza skills do Content Agent
```

## Cadência de Publicação

| Plataforma | Frequência | Horários |
|------------|------------|---------|
| Instagram (feed) | 1x/dia | 18:00 |
| Instagram (stories) | 3x/dia | 09:00, 13:00, 19:00 |
| TikTok | 2x/dia | 12:00, 20:00 |
| LinkedIn | 3x/semana | Ter, Qui, Sex às 08:00 |

## Parâmetros do Workflow

```yaml
# workflows/posting/config.yaml
posting_workflow:
  auto_approve: false       # true quando Content Agent estiver maduro
  min_quality_score: 0.75   # score mínimo do revisor automático
  retry_on_fail: 3          # tentativas antes de descartar
  notify_on_publish: true   # notificar via Telegram/Slack
  backup_before_publish: true
```

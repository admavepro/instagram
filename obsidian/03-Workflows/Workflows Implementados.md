# Workflows Implementados — AvePro

tags: #workflows #real #implementado

> Apenas workflows com código real e funcional. Status honesto.

---

## workflow_post_instagram.py

**Arquivo:** `workflows/posting/workflow_post_instagram.py`
**Status:** 🟡 Implementado — aguarda credenciais (ANTHROPIC_API_KEY + INSTAGRAM)
**Testado sintaticamente:** ✅

### O que faz
Orquestra ContentAgent → SocialAgent em sequência completa:
1. Gera legenda e hashtags via Anthropic API
2. Verifica arquivo de mídia em disco
3. Publica no Instagram via instagrapi
4. Salva resultado na memória episódica

### Como executar
```bash
# Apenas gerar conteudo (sem publicar)
python workflows/posting/workflow_post_instagram.py \
  --client-id meu_cliente \
  --topic "dica de saude bucal" \
  --dry-run

# Publicar de verdade
python workflows/posting/workflow_post_instagram.py \
  --client-id meu_cliente \
  --topic "dica de saude bucal" \
  --media data/assets/imagem.jpg
```

---

## workflow_weekly_report.py

**Arquivo:** `workflows/reporting/workflow_weekly_report.py`
**Status:** 🟡 Implementado — aguarda credenciais Instagram
**Testado sintaticamente:** ✅

### O que faz
1. Autentica no Instagram via instagrapi
2. Coleta métricas dos últimos 7 dias
3. Gera relatório JSON em `data/analytics/`
4. Exibe tabela no terminal

### Como executar
```bash
python workflows/reporting/workflow_weekly_report.py \
  --client-id meu_cliente \
  --username nomedoperfil
```

---

## Orquestrador 24/7 (APScheduler)

**Arquivo:** `agents/orchestrator.py`
**Status:** 🟡 Implementado — aguarda credenciais
**Testado sintaticamente:** ✅

### Jobs agendados
| Job | Horário | O que faz |
|-----|---------|-----------|
| daily_content | 07:00 todo dia | Gera conteúdo para clientes ativos |
| daily_metrics | 22:00 todo dia | Coleta métricas do Instagram |
| weekly_report | Seg 08:00 | Gera relatório semanal |

### Como iniciar
```bash
python agents/orchestrator.py
```

---

## Workflows Planejados (não existem ainda)

| Workflow | Status |
|----------|--------|
| workflow_email_nurturing.py | 🔴 Planejado |
| workflow_ads_meta.py | 🔴 Planejado |
| workflow_seo_audit.py | 🔴 Planejado |
| workflow_lead_capture.py | 🔴 Planejado |

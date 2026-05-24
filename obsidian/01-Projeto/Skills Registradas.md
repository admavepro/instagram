# Skills Registradas — AvePro

tags: #skills #memoria-procedural #real

> Skills são workflows reutilizáveis com taxa de sucesso rastreada.
> Registradas em `memory/avepro.db` (tabela `procedural`).
> Arquivo de registro: `skills/marketing/skill_content_instagram.py`

---

## Como funciona uma Skill

```
Skill = nome + descrição + passos + success_rate + uses
```

Cada vez que uma skill é executada, o resultado (sucesso/falha)
é registrado. O `success_rate` é atualizado automaticamente.

```python
memory.update_skill_success("content_instagram_post", success=True)
```

---

## Skills Implementadas

### content_instagram_post
**Status:** ✅ Registrada na memória procedural
**Arquivo:** `skills/marketing/skill_content_instagram.py`

Passos:
1. Carregar perfil do cliente da memória semântica
2. Recuperar últimos posts com melhor engajamento
3. Montar prompt com contexto + histórico
4. Chamar API Anthropic (claude-haiku-4-5)
5. Parsear JSON: text + hashtags + image_suggestion
6. Salvar na memória episódica
7. Retornar ContentOutput

---

### social_publish_instagram
**Status:** ✅ Registrada na memória procedural

Passos:
1. Verificar arquivo de mídia em disco
2. Carregar/criar sessão Instagram
3. Montar caption com hashtags
4. Chamar `cl.photo_upload()` ou `cl.clip_upload()`
5. Capturar post_id e URL
6. Salvar evento na memória episódica
7. Retornar PublishResult

---

### analytics_collect_instagram
**Status:** ✅ Registrada na memória procedural

Passos:
1. Autenticar no Instagram
2. Buscar user_id pelo username
3. Listar últimas 50 mídias
4. Filtrar pelo período solicitado
5. Coletar insights (requer conta Business/Creator)
6. Calcular engagement_rate
7. Salvar na memória episódica
8. Retornar lista de PostMetrics

---

## Como registrar as skills no banco

```bash
python skills/marketing/skill_content_instagram.py
```

Saída esperada:
```
Registrando skills na memoria procedural...
✅ Skill registrada: content_instagram_post
✅ Skill registrada: social_publish_instagram
✅ Skill registrada: analytics_collect_instagram
Concluido.
```

---

## Skills Planejadas (não existem ainda)

| Skill | Status |
|-------|--------|
| email_nurturing_sequence | 🔴 Planejado |
| meta_ads_campaign | 🔴 Planejado |
| seo_keyword_research | 🔴 Planejado |
| lead_capture_form | 🔴 Planejado |

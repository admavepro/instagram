# 🤖 Hermes Agent — Nous Research

tags: #hermes #nous-research #agente #open-source #referencia

---

## O que é

**Hermes Agent** é um agente de IA open-source desenvolvido pela **Nous Research**, lançado em **25 de fevereiro de 2026**. É o primeiro agente de grande escala que aprende e cresce com o uso, mantendo memória entre sessões.

> "Install it, give it your messaging accounts, and it becomes a persistent personal agent."

Em 7 semanas após o lançamento, ultrapassou **95.000 ⭐ no GitHub**.

---

## Características-Chave

### 🧠 Memória Persistente
- **FTS5 recall** + LLM summarization
- Lembra projetos, preferências e contexto para sempre
- 3 tipos: episódica, procedural, semântica

### 🔧 Skills Auto-Criadas
- Converte workflows resolvidos em skills reutilizáveis
- Melhora as skills durante o uso
- Compatível com o padrão **agentskills.io**

### 🔗 MCP Nativo
- Integração com Model Context Protocol (v0.4.0+)
- Pode **ser** um MCP Server (v0.6.0+)
- OAuth 2.1 PKCE para servidores autenticados

### 📱 Multi-Plataforma
- Telegram, Discord, Slack, WhatsApp
- 40+ ferramentas nativas
- Roda em qualquer infra: VPS $5/mês → serverless cloud

### 🔒 Privacidade Total
- 100% local com Ollama
- Sem envio de dados para terceiros
- Ideal para compliance

---

## Links Oficiais

- 🌐 [Site Oficial](https://hermes-agent.nousresearch.com)
- 📦 [GitHub](https://github.com/nousresearch/hermes-agent)
- 📖 [Documentação](https://hermes-agent.nousresearch.com/docs/)
- 🏢 [Nous Research](https://nousresearch.com)

---

## Relevância para AvePro

O modelo Hermes é a base perfeita para a AvePro porque:

1. **Memória** → os agentes lembram o histórico de cada cliente
2. **Skills** → aprendem quais tipos de post geram mais engajamento
3. **MCP** → se integra com todas as APIs de redes sociais
4. **24/7** → roda indefinidamente sem supervisão humana
5. **Open-source** → custo controlado, sem lock-in

---

## Instalação

```bash
pip install hermes-agent
hermes init
hermes start
```

# RULES — AvePro (Obsidian)

> Espelho das regras do projeto. Fonte da verdade: `RULES.md` na raiz do repositório.

---

## Regra 1 — Zero Agentes Fantasma
Nenhum `NotImplementedError`, `pass` vazio ou `# TODO` como corpo principal.
Todo código que existir **deve executar e retornar resultado real**.

**Violação detectada em:** 2026-05-24 — todos os agentes iniciais tinham NotImplementedError.
**Corrigido em:** 2026-05-24 — todos reescritos com código funcional.

---

## Regra 2 — Zero Pacotes Falsos
`requirements.txt` só contém pacotes verificados no PyPI.
**Removidos por serem fantasmas:** `hermes-agent`, `python-sendgrid`.
**Substituídos por:** `anthropic`, `sendgrid`, `instagrapi`.

---

## Regra 3 — Tudo em Três Lugares
| Local | Caminho |
|-------|---------|
| Disco local | `D:\AvePro\AvePro\` |
| GitHub | `https://github.com/admavepro/instagram` |
| Obsidian | `D:\AvePro\AvePro\obsidian\` |

---

## Regra 4 — RULES + WORKFLOWS + SKILLS + CONTAINER obrigatórios
Qualquer agente ou feature nova deve ter os quatro elementos.

---

## Regra 5 — Credenciais nunca no código
Tudo via `config/.env`. Arquivo commitado: só `config/.env.example`.

---

## Regra 6 — Status Honesto
- ✅ Implementado e testado
- 🟡 Implementado, aguardando credenciais reais para teste
- 🔴 Planejado — não existe ainda

---

## Regra 7 — Log de Tudo
`loguru` em todos os agentes. Logs em `logs/avepro.log`.

---

## Regra 8 — Memória Persistente Obrigatória
Todo evento salvo em `agents/memory.py` (SQLite + FTS5).

---

*Fonte: [[../../../RULES.md]]*
*Atualizado: 2026-05-24*

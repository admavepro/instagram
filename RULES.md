# RULES — AvePro

> Regras absolutas do projeto. Nenhuma pode ser ignorada ou contornada.

---

## REGRA 1 — Zero Agentes Fantasma
Nenhum agente, função ou módulo pode existir com `NotImplementedError`, `pass` vazio
ou `# TODO` como corpo principal sem implementação real.
Todo código que entrar no repositório deve **executar e retornar resultado real**.

## REGRA 2 — Zero Pacotes Falsos
O `requirements.txt` só pode conter pacotes **verificados e existentes no PyPI**.
Antes de adicionar qualquer pacote: `pip index versions <pacote>`.
Pacotes fantasma detectados e removidos: `hermes-agent`, `python-sendgrid`.

## REGRA 3 — Tudo em Três Lugares
Qualquer arquivo, configuração ou documentação criada deve existir em:
1. `D:\AvePro\AvePro\` (local)
2. `https://github.com/admavepro/instagram` (GitHub)
3. `D:\AvePro\AvePro\obsidian\` (Obsidian)

## REGRA 4 — RULES + WORKFLOWS + SKILLS + CONTAINER obrigatórios
Todo agente, módulo ou feature nova deve vir acompanhado de:
- `RULES.md` ou entrada neste arquivo descrevendo suas restrições
- `workflows/` com o fluxo de execução documentado e funcional
- `skills/` com a skill correspondente registrada na memória
- `CONTAINER` (Docker) atualizado para incluir o novo componente

## REGRA 5 — Credenciais Nunca no Código
Nenhuma chave de API, senha ou token pode estar no código ou ser commitado no Git.
Tudo via `config/.env` (que está no `.gitignore`).
O arquivo `config/.env.example` mostra as variáveis necessárias **sem valores**.

## REGRA 6 — Status Honesto
Nenhum README, nota Obsidian ou comentário pode afirmar que algo "funciona"
se não foi testado. Status permitidos:
- ✅ Implementado e testado
- 🟡 Implementado, aguardando teste com credenciais reais
- 🔴 Planejado — não existe ainda

## REGRA 7 — Log de Tudo
Todo agente deve usar `loguru` para registrar:
- Início e fim de cada execução
- Erros com traceback completo
- Resultados resumidos (nunca dados sensíveis no log)

## REGRA 8 — Memória Persistente Obrigatória
Todo evento relevante (post publicado, métrica coletada, conteúdo gerado,
erro crítico) deve ser salvo na memória episódica via `agents/memory.py`.
Sem memória = sem aprendizado = agente fantasma.

---

*Última revisão: 2026-05-24*
*Autor: Luiz / AvePro*

"""
AvePro — Workflow: Publicação no Instagram (REAL)
Orquestra ContentAgent → SocialAgent em sequência real.
Requer: ANTHROPIC_API_KEY + INSTAGRAM_USERNAME + INSTAGRAM_PASSWORD

Execução direta: python workflows/posting/workflow_post_instagram.py
"""

import sys
import json
from pathlib import Path

from dotenv import load_dotenv
from loguru import logger
from rich.console import Console
from rich.panel import Panel

# Adiciona raiz do projeto ao path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

load_dotenv("config/.env")

from agents.memory import Memory
from agents.content.content_agent import ContentAgent, ContentRequest
from agents.social.social_agent import SocialAgent, PublishRequest

console = Console()


def run_post_workflow(
    client_id: str,
    topic: str,
    media_path: str,
    platform: str = "instagram",
    tone: str = "profissional",
    dry_run: bool = False,
) -> dict:
    """
    Workflow completo de publicação:
    1. Gera conteúdo com ContentAgent (Anthropic API)
    2. Publica com SocialAgent (instagrapi)
    3. Salva resultado na memória episódica

    dry_run=True: gera o conteúdo mas NÃO publica (para testes).
    """

    memory = Memory()
    result = {
        "success": False,
        "content": None,
        "publish_result": None,
        "error": None,
    }

    # ── Etapa 1: Gerar conteúdo ───────────────────────────────
    logger.info(f"[Workflow] Etapa 1: gerando conteúdo para '{topic}'...")

    content_agent = ContentAgent(memory)
    req = ContentRequest(
        client_id=client_id,
        platform=platform,
        content_type="post",
        topic=topic,
        tone=tone,
    )

    output = content_agent.generate(req)
    result["content"] = {
        "text": output.text,
        "hashtags": output.hashtags,
        "image_suggestion": output.image_suggestion,
    }

    console.print(Panel(
        f"[bold]Conteúdo gerado:[/bold]\n\n{output.text}\n\n"
        f"[dim]Hashtags:[/dim] {' '.join(output.hashtags)}\n"
        f"[dim]Sugestão de imagem:[/dim] {output.image_suggestion}",
        title="✅ ContentAgent",
        border_style="green"
    ))

    if dry_run:
        logger.info("[Workflow] dry_run=True — conteúdo gerado, publicação ignorada.")
        result["success"] = True
        return result

    # ── Etapa 2: Verificar mídia ──────────────────────────────
    if not Path(media_path).exists():
        msg = f"Arquivo de mídia não encontrado: {media_path}"
        logger.error(f"[Workflow] ❌ {msg}")
        result["error"] = msg
        return result

    # ── Etapa 3: Publicar ─────────────────────────────────────
    logger.info(f"[Workflow] Etapa 2: publicando no {platform}...")

    social_agent = SocialAgent(memory)
    pub_req = PublishRequest(
        client_id=client_id,
        platform=platform,
        caption=output.text,
        hashtags=output.hashtags,
        media_path=media_path,
    )

    pub_result = social_agent.publish(pub_req)
    result["publish_result"] = {
        "post_id": pub_result.post_id,
        "url": pub_result.url,
        "success": pub_result.success,
        "error": pub_result.error,
    }
    result["success"] = pub_result.success

    if pub_result.success:
        console.print(Panel(
            f"[bold]Post publicado![/bold]\n{pub_result.url}",
            title="✅ SocialAgent",
            border_style="green"
        ))
    else:
        console.print(Panel(
            f"[bold red]Falha na publicação:[/bold red]\n{pub_result.error}",
            title="❌ SocialAgent",
            border_style="red"
        ))

    memory.close()
    return result


# ── Execução direta (linha de comando) ────────────────────────
if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Workflow de publicação AvePro")
    parser.add_argument("--client-id", required=True, help="ID do cliente")
    parser.add_argument("--topic", required=True, help="Tema do conteúdo")
    parser.add_argument("--media", required=False, default="", help="Caminho da imagem/vídeo")
    parser.add_argument("--tone", default="profissional", help="Tom de voz")
    parser.add_argument("--dry-run", action="store_true", help="Gera conteúdo sem publicar")
    args = parser.parse_args()

    logger.remove()
    logger.add(sys.stderr, level="INFO", colorize=True,
               format="<green>{time:HH:mm:ss}</green> | <level>{level}</level> | {message}")

    result = run_post_workflow(
        client_id=args.client_id,
        topic=args.topic,
        media_path=args.media,
        tone=args.tone,
        dry_run=args.dry_run,
    )

    console.print_json(json.dumps(result, ensure_ascii=False))
    sys.exit(0 if result["success"] else 1)

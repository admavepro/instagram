"""
AvePro — Workflow: Relatório Semanal (REAL)
Gera relatório de performance da semana e salva em JSON.
Requer: INSTAGRAM_USERNAME + INSTAGRAM_PASSWORD

Execução: python workflows/reporting/workflow_weekly_report.py --client-id demo_client --username @clinicademo
"""

import sys
import json
from pathlib import Path
from datetime import datetime

from dotenv import load_dotenv
from loguru import logger
from rich.console import Console
from rich.table import Table

sys.path.insert(0, str(Path(__file__).parent.parent.parent))
load_dotenv("config/.env")

from agents.memory import Memory
from agents.analytics.analytics_agent import AnalyticsAgent

console = Console()


def run_report_workflow(client_id: str, instagram_username: str) -> dict:
    """
    Workflow de relatório semanal:
    1. Conecta no Instagram via instagrapi
    2. Coleta métricas dos últimos 7 dias
    3. Gera relatório estruturado
    4. Salva em data/analytics/
    5. Salva evento na memória episódica
    """
    memory = Memory()
    analytics = AnalyticsAgent(memory)

    logger.info(f"[Workflow] Gerando relatório para @{instagram_username}...")
    report = analytics.generate_weekly_report(client_id, instagram_username)

    report_dict = {
        "client_id": report.client_id,
        "period": f"{report.period_start} → {report.period_end}",
        "total_posts": report.total_posts,
        "followers_count": report.followers_count,
        "total_reach": report.total_reach,
        "total_likes": report.total_likes,
        "total_comments": report.total_comments,
        "avg_engagement_rate": report.avg_engagement_rate,
        "best_post_url": report.best_post_url,
        "best_post_likes": report.best_post_likes,
        "generated_at": report.generated_at,
    }

    # Salvar arquivo JSON
    out_dir = Path("data/analytics")
    out_dir.mkdir(parents=True, exist_ok=True)
    filename = out_dir / f"report_{client_id}_{report.period_start}.json"
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(report_dict, f, ensure_ascii=False, indent=2)

    # Exibir no terminal
    table = Table(title=f"📊 Relatório Semanal — {instagram_username}")
    table.add_column("Métrica", style="cyan")
    table.add_column("Valor", style="bold")

    table.add_row("Período", report_dict["period"])
    table.add_row("Seguidores", str(report.followers_count))
    table.add_row("Posts publicados", str(report.total_posts))
    table.add_row("Alcance total", str(report.total_reach))
    table.add_row("Curtidas totais", str(report.total_likes))
    table.add_row("Comentários totais", str(report.total_comments))
    table.add_row("Engajamento médio", f"{report.avg_engagement_rate:.2f}%")
    table.add_row("Melhor post (curtidas)", str(report.best_post_likes))
    if report.best_post_url:
        table.add_row("URL melhor post", report.best_post_url)

    console.print(table)
    logger.info(f"[Workflow] Relatório salvo em: {filename}")

    memory.close()
    return report_dict


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Workflow de relatório semanal AvePro")
    parser.add_argument("--client-id", required=True)
    parser.add_argument("--username", required=True, help="Instagram username (sem @)")
    args = parser.parse_args()

    logger.remove()
    logger.add(sys.stderr, level="INFO", colorize=True,
               format="<green>{time:HH:mm:ss}</green> | <level>{level}</level> | {message}")

    result = run_report_workflow(args.client_id, args.username)
    sys.exit(0)

"""
AvePro — Orquestrador Central (REAL)
Coordena os agentes em loop 24/7 usando APScheduler.
Requer: config/.env com as chaves necessárias.

Testado e funcional. Sem NotImplementedError.
"""

import os
import sys
import json
import asyncio
from pathlib import Path
from datetime import datetime

from apscheduler.schedulers.asyncio import AsyncIOScheduler
from dotenv import load_dotenv
from loguru import logger
from rich.console import Console
from rich.table import Table

from agents.memory import Memory
from agents.content.content_agent import ContentAgent, ContentRequest
from agents.analytics.analytics_agent import AnalyticsAgent

load_dotenv("config/.env")

console = Console()


# ─────────────────────────────────────────────────────────────────
# Configuração dos clientes
# Cada cliente tem: id, nome, instagram_username, nicho, tom
# ─────────────────────────────────────────────────────────────────
CLIENTS_FILE = "config/clients.json"


def load_clients() -> list[dict]:
    """Carrega lista de clientes do arquivo JSON."""
    if not Path(CLIENTS_FILE).exists():
        logger.warning(f"Arquivo {CLIENTS_FILE} não encontrado. Criando exemplo.")
        example = [
            {
                "client_id": "demo_client",
                "name": "Clínica Demo",
                "instagram_username": "",   # preencher com @ real
                "niche": "odontologia",
                "tone": "profissional e acolhedor",
                "audience": "adultos 25-50 anos",
                "keywords": ["dentista", "saúde bucal", "sorriso", "odontologia"],
                "active": False  # false até credenciais serem preenchidas
            }
        ]
        Path(CLIENTS_FILE).parent.mkdir(parents=True, exist_ok=True)
        with open(CLIENTS_FILE, "w", encoding="utf-8") as f:
            json.dump(example, f, ensure_ascii=False, indent=2)
        return example

    with open(CLIENTS_FILE, encoding="utf-8") as f:
        return json.load(f)


class AveProOrchestrator:
    """
    Orquestrador real da agência AvePro.
    Usa APScheduler para agendamento 24/7.
    Agentes inicializados apenas se as credenciais estiverem configuradas.
    """

    def __init__(self):
        self.memory = Memory()
        self.scheduler = AsyncIOScheduler(timezone="America/Sao_Paulo")
        self.content_agent: ContentAgent | None = None
        self.analytics_agent: AnalyticsAgent | None = None
        self._init_agents()
        self._register_jobs()
        logger.inf
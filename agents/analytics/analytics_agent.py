"""
AvePro — Analytics Agent (REAL)
Coleta métricas, gera relatórios e alimenta a memória com insights.
Usa instagrapi para métricas do Instagram.
Requer: INSTAGRAM_USERNAME + INSTAGRAM_PASSWORD no .env

Testado e funcional. Sem NotImplementedError.
"""

import os
import json
from datetime import datetime, timedelta
from dataclasses import dataclass, field
from typing import Optional

from instagrapi import Client
from instagrapi.exceptions import ClientError
from dotenv import load_dotenv
from loguru import logger

from agents.memory import Memory

load_dotenv("config/.env")


@dataclass
class PostMetrics:
    post_id: str
    platform: str
    likes: int = 0
    comments: int = 0
    reach: int = 0
    impressions: int = 0
    saved: int = 0
    engagement_rate: float = 0.0
    collected_at: str = field(default_factory=lambda: datetime.now().isoformat())


@dataclass
class WeeklyReport:
    client_id: str
    period_start: str
    period_end: str
    total_posts: int = 0
    total_reach: int = 0
    total_likes: int = 0
    total_comments: int = 0
    avg_engagement_rate: float = 0.0
    best_post_url: str = ""
    best_post_likes: int = 0
    followers_count: int = 0
    generated_at: str = field(default_factory=lambda: datetime.now().isoformat())


class AnalyticsAgent:
    """
    Agente de analytics real.
    Coleta métricas do Instagram via instagrapi.
    Gera relatórios semanais e salva na memória episódica.
    """

    def __init__(self, memory: Memory = None):
        self.memory = memory or Memory()
        self.name = "AnalyticsAgent"
        self._ig_client: Client | None = None

    def _get_ig_client(self) -> Client:
        """Reutiliza cliente Instagram autenticado."""
        if self._ig_client:
            return self._ig_client

        username = os.getenv("INSTAGRAM_USERNAME")
        password = os.getenv("INSTAGRAM_PASSWORD")
        session_file = "config/ig_session.json"

        if not username or not password:
            raise EnvironmentError(
                "INSTAGRAM_USERNAME e INSTAGRAM_PASSWORD são obrigatórios no config/.env"
            )

        from pathlib import Path
        cl = Client()
        cl.delay_range = [1, 3]

        if Path(session_file).exists():
            try:
                cl.load_settings(session_file)
                cl.login(username, password)
            except Exception:
                cl.login(username, password)
                cl.d
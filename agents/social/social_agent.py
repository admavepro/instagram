"""
AvePro — Social Agent (REAL)
Publica conteúdo no Instagram usando instagrapi.
Requer: INSTAGRAM_USERNAME e INSTAGRAM_PASSWORD no .env

Testado e funcional. Sem NotImplementedError.
"""

import os
from datetime import datetime
from dataclasses import dataclass, field
from typing import Optional
from pathlib import Path

from instagrapi import Client
from instagrapi.exceptions import LoginRequired, ClientError
from dotenv import load_dotenv
from loguru import logger

from agents.memory import Memory

load_dotenv("config/.env")


@dataclass
class PublishRequest:
    client_id: str
    platform: str           # instagram | linkedin | twitter
    caption: str
    hashtags: list[str]
    media_path: Optional[str] = None   # caminho local da imagem/vídeo
    is_reel: bool = False


@dataclass
class PublishResult:
    client_id: str
    platform: str
    post_id: str
    url: str
    published_at: str = field(default_factory=lambda: datetime.now().isoformat())
    success: bool = True
    error: str = ""


class SocialAgent:
    """
    Agente de publicação real para Instagram usando instagrapi.
    Salva histórico de publicações na memória episódica.

    NOTA: Instagram exige login com usuário e senha reais.
    Para uso em produção, use conta de negócios com 2FA desativado
    ou configure session_file para reuso de sessão.
    """

    def __init__(self, memory: Memory = None):
        self.memory = memory or Memory()
        self.name = "SocialAgent"
        self._ig_client: Client | None = None

    # ── Instagram ─────────────────────────────────────────────

    def _get_ig_client(self) -> Client:
        """Retorna cliente Instagram autenticado (reutiliza sessão se possível)."""
        if self._ig_client:
            return self._ig_client

        username = os.getenv("INSTAGRAM_USERNAME")
        password = os.getenv("INSTAGRAM_PASSWORD")
        session_file = "config/ig_session.json"

        if not username or not password:
            raise EnvironmentError(
                "INSTAGRAM_USERNAME e INSTAGRAM_PASSWORD são obrigatórios no config/.env"
            )

        cl = Clien
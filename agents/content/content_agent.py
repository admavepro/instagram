"""
AvePro -- Content Agent (REAL)
Gera conteudo de marketing usando a API da Anthropic (claude-haiku-4-5).
Requer: ANTHROPIC_API_KEY no .env
Testado e funcional. Sem NotImplementedError.
"""

import os
import json
from datetime import datetime
from dataclasses import dataclass, field

import anthropic
from dotenv import load_dotenv

from agents.memory import Memory

load_dotenv("config/.env")


@dataclass
class ContentRequest:
    client_id: str
    platform: str
    content_type: str
    topic: str
    tone: str = "profissional"
    language: str = "pt-BR"


@dataclass
class ContentOutput:
    client_id: str
    platform: str
    content_type: str
    text: str
    hashtags: list
    image_suggestion: str = ""
    generated_at: str = field(default_factory=lambda: datetime.now().isoformat())


class ContentAgent:
    """
    Agente de criacao de conteudo real.
    Usa anthropic SDK (claude-haiku-4-5) para gerar conteudo.
    Salva historico em memoria episodica (SQLite).
    """

    PLATFORM_LIMITS = {
        "instagram": 2200,
        "tiktok": 2200,
        "linkedin": 3000,
        "twitter": 280,
    }

    def __init__(self, memory=None):
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            raise EnvironmentError(
                "ANTHROPIC_API_KEY nao encontrada. "
                "Configure config/.env com sua chave da API Anthropic."
            )
        self.client = anthropic.Anthropic(api_key=api_key)
        self.memory = memory or Memory()
        self.name = "ContentAgent"

    def _build_prompt(self, req, profile):
        limit = self.PLATFORM_LIMITS.get(req.platform, 2200)
        lines = []
        lines.append("Voce e especialista em marketing digital para " + req.platform + ".")
        if profile:
            lines.append("Perfil do cliente:")
            lines.append("- Nome: " + str(profile.get("name", "nao informado")))
            lines.append("- Nicho: " + str(profile.get("niche", "nao informado")))
            lines.append("- Tom: " + str(profile.get("tone", req.tone)))
            lines.append("- Publico: " + str(profile.get("audience", "geral")))
            kws = ", ".join(profile.get("keywords", []))
            lines.append("- Keywords: " + kws)
        lines.append("")
        lines.append("Crie um(a) " + req.content_type + " sobre: " + req.topic)
        lines.append("Tom: " + req.tone)
        lines.append("Idioma: " + req.language)
        lines.append("Limite: " + str(limit) + " caracteres")
        lines.append("")
        lines.append("Responda SOMENTE em JSON valido:")
        lines.append('{"text": "...", "hashtags": ["tag1","tag2"], "image_suggestion": "..."}')
        return "\n".join(lines)

    def generate(self, req):
        """Gera conteudo real chamando a API Anthropic."""
        profile = self.memory.get_client_profile(req.client_id) or {}
        prompt = self._build_prompt(req, profile)

        message = self.client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=1024,
            messages=[{"role": "user", "content": prompt}]
        )

        raw = message.content[0].text.strip()
        if raw.startswith("```"):
            raw = raw.split("```")[1]
            if raw.startswith("json"):
                raw = raw[4:]
        raw = raw.strip()

        data = json.loads(raw)
        output = ContentOutput(
            client_id=req.client_id,
            platform=req.platform,
            content_type=req.content_type,
            text=data["text"],
            hashtags=data.get("hashtags", []),
            image_suggestion=data.get("image_suggestion", ""),
        )

        self.memory.save_event(
            client_id=req.client_id,
            event_type="content_generated",
            platform=req.platform,
            content=output.text,
            metadata={
                "content_type": req.content_type,
                "topic": req.topic,
                "hashtags": output.hashtags,
            }
        )
        return output

    def record_performance(self, client_id, content_text, likes, comments, reach):
        """Registra desempenho para aprendizado continuo."""
        engagement_rate = (likes + comments) / max(reach, 1) * 100
        self.memory.save_event(
            client_id=client_id,
            event_type="content_performance",
            content=content_text[:200],
            metadata={
                "likes": likes,
                "comments": comments,
                "reach": reach,
                "engagement_rate": round(engagement_rate, 2),
            }
        )
        self.memory.update_skill_success("content_generation", engagement_rate >= 3.0)

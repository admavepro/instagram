"""
AvePro — Skill: Conteúdo para Instagram (REAL)
Skill registrada na memória procedural.
Pode ser carregada e executada pelo Orchestrator.

Uma skill é um workflow reutilizável com taxa de sucesso rastreada.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from agents.memory import Memory

# ── Definição da Skill ────────────────────────────────────────

SKILL_NAME = "content_instagram_post"

SKILL_DEFINITION = {
    "name": SKILL_NAME,
    "description": "Gera legenda otimizada para post de feed do Instagram usando Claude",
    "steps": [
        "1. Carregar perfil do cliente da memória semântica",
        "2. Recuperar os 5 últimos posts com melhor engajamento da memória episódica",
        "3. Montar prompt com contexto do cliente e histórico de sucesso",
        "4. Chamar API Anthropic (claude-haiku-4-5) com o prompt",
        "5. Parsear JSON da resposta: text + hashtags + image_suggestion",
        "6. Salvar conteúdo gerado na memória episódica",
        "7. Retornar ContentOutput",
    ],
}

SKILL_SOCIAL_POST = {
    "name": "social_publish_instagram",
    "description": "Publica imagem ou reel no Instagram via instagrapi",
    "steps": [
        "1. Verificar se arquivo de mídia existe em disco",
        "2. Carregar ou criar sessão Instagram (ig_session.json)",
        "3. Montar caption: texto + hashtags formatados",
        "4. Chamar cl.photo_upload() ou cl.clip_upload()",
        "5. Capturar post_id e URL do resultado",
        "6. Salvar evento 'post_published' na memória episódica",
        "7. Retornar PublishResult com success=True/False",
    ],
}

SKILL_ANALYTICS = {
    "name": "analytics_collect_instagram",
    "description": "Coleta métricas dos últimos N dias do Instagram",
    "steps": [
        "1. Autenticar no Instagram via instagrapi",
        "2. Buscar user_id pelo username",
        "3. Listar últimas 50 mídias do perfil",
        "4. Filtrar mídias dentro do período solicitado",
        "5. Para cada mídia: tentar coletar insights (requer Business/Creator)",
        "6. Calcular engagement_rate = (likes + comments) / max(reach, 1) * 100",
        "7. Salvar cada métrica na memória episódica",
        "8. Retornar lista de PostMetrics",
    ],
}


def register_all_skills(memory: Memory = None):
    """Registra todas as skills do projeto na memória procedural."""
    mem = memory or Memory()

    for skill in [SKILL_DEFINITION, SKILL_SOCIAL_POST, SKILL_ANALYTICS]:
        mem.save_skill(
            skill_name=skill["name"],
            description=skill["description"],
            steps=skill["steps"],
        )
        print(f"✅ Skill registrada: {skill['name']}")

    if not memory:
        mem.close()


if __name__ == "__main__":
    print("Registrando skills na memória procedural...")
    register_all_skills()
    print("Concluído.")

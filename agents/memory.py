"""
AvePro — Sistema de Memória Persistente
Baseado na arquitetura do Hermes Agent (Nous Research):
- Episódica: o que aconteceu (posts, campanhas, resultados)
- Procedural: como fazer (skills aprendidas)
- Semântica: quem é (perfil de cliente, nicho, voz)

Implementação real: SQLite com FTS5 (Full Text Search)
sqlite3 é módulo built-in do Python — sem dependência externa.
"""

import sqlite3
import json
import os
from datetime import datetime
from pathlib import Path


class Memory:
    """
    Memória persistente real usando SQLite + FTS5.
    Funciona sem nenhuma dependência externa além do Python padrão.
    """

    def __init__(self, db_path: str = "memory/avepro.db"):
        Path(db_path).parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(db_path, check_same_thread=False)
        self._create_tables()

    def _create_tables(self):
        cur = self.conn.cursor()

        # Memória episódica — eventos e histórico
        cur.execute("""
            CREATE TABLE IF NOT EXISTS episodic (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                client_id   TEXT    NOT NULL,
                event_type  TEXT    NOT NULL,
                platform    TEXT,
                content     TEXT,
                metadata    TEXT,   -- JSON
                created_at  TEXT    DEFAULT (datetime('now'))
            )
        """)

        # Memória procedural — skills e como fazer tarefas
        cur.execute("""
            CREATE TABLE IF NOT EXISTS procedural (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                skill_name  TEXT    NOT NULL UNIQUE,
                description TEXT,
                steps       TEXT,   -- JSON list
                success_rate REAL   DEFAULT 0.0,
                uses        INTEGER DEFAULT 0,
                updated_at  TEXT    DEFAULT (datetime('now'))
            )
        """)

        # Memória semântica — perfis de clientes
        cur.execute("""
            CREATE TABLE IF NOT EXISTS semantic (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                client_id   TEXT    NOT NULL UNIQUE,
                name        TEXT,
                niche       TEXT,
                tone        TEXT,
                audience    TEXT,
                keywords    TEXT,   -- JSON list
                extra       TEXT,   -- JSON
                updated_at  TEXT    DEFAULT (datetime('now'))
            )
        """)

        # FTS5 para busca por texto livre
        cur.execute("""
            CREATE VIRTUAL TABLE IF NOT EXISTS episodic_fts
            USING fts5(client_id, event_type, content, content='episodic', content_rowid='id')
        """)

        self.conn.commit()

    # ── Episódica ──────────────────────────────────────────────
    def save_event(self, client_id: str, event_type: str,
                   content: str, platform: str = None, metadata: dict = None) -> int:
        cur = self.conn.cursor()
        cur.execute("""
            INSERT INTO episodic (client_id, event_type, platform, content, metadata)
            VALUES (?, ?, ?, ?, ?)
        """, (client_id, event_type, platform, content, json.dumps(metadata or {})))
        self.conn.commit()
        rowid = cur.lastrowid
        # Atualiza FTS
        cur.execute("INSERT INTO episodic_fts(rowid, client_id, event_type, content) VALUES (?,?,?,?)",
                    (rowid, client_id, event_type, content))
        self.conn.commit()
        return rowid

    def search_events(self, query: str, client_id: str = None, limit: int = 10) -> list[dict]:
        cur = self.conn.cursor()
        if client_id:
            cur.execute("""
                SELECT e.* FROM episodic e
                JOIN episodic_fts f ON e.id = f.rowid
                WHERE episodic_fts MATCH ? AND e.client_id = ?
                ORDER BY e.created_at DESC LIMIT ?
            """, (query, client_id, limit))
        else:
            cur.execute("""
                SELECT e.* FROM episodic e
                JOIN episodic_fts f ON e.id = f.rowid
                WHERE episodic_fts MATCH ?
                ORDER BY e.created_at DESC LIMIT ?
            """, (query, limit))
        cols = [d[0] for d in cur.description]
        return [dict(zip(cols, row)) for row in cur.fetchall()]

    def get_recent_events(self, client_id: str, event_type: str = None, limit: int = 20) -> list[dict]:
        cur = self.conn.cursor()
        if event_type:
            cur.execute("""SELECT * FROM episodic WHERE client_id=? AND event_type=?
                          ORDER BY created_at DESC LIMIT ?""",
                        (client_id, event_type, limit))
        else:
            cur.execute("""SELECT * FROM episodic WHERE client_id=?
                          ORDER BY created_at DESC LIMIT ?""",
                        (client_id, limit))
        cols = [d[0] for d in cur.description]
        return [dict(zip(cols, row)) for row in cur.fetchall()]

    # ── Procedural ─────────────────────────────────────────────
    def save_skill(self, skill_name: str, description: str, steps: list[str]):
        cur = self.conn.cursor()
        cur.execute("""
            INSERT INTO procedural (skill_name, description, steps)
            VALUES (?, ?, ?)
            ON CONFLICT(skill_name) DO UPDATE SET
                description=excluded.description,
                steps=excluded.steps,
                updated_at=datetime('now')
        """, (skill_name, description, json.dumps(steps)))
        self.conn.commit()

    def update_skill_success(self, skill_name: str, success: bool):
        cur = self.conn.cursor()
        cur.execute("""
            UPDATE procedural
            SET uses = uses + 1,
                success_rate = (success_rate * uses + ?) / (uses + 1),
                updated_at = datetime('now')
            WHERE skill_name = ?
        """, (1.0 if success else 0.0, skill_name))
        self.conn.commit()

    def get_skill(self, skill_name: str) -> dict | None:
        cur = self.conn.cursor()
        cur.execute("SELECT * FROM procedural WHERE skill_name=?", (skill_name,))
        row = cur.fetchone()
        if not row:
            return None
        cols = [d[0] for d in cur.description]
        result = dict(zip(cols, row))
        result["steps"] = json.loads(result["steps"] or "[]")
        return result

    # ── Semântica ──────────────────────────────────────────────
    def save_client_profile(self, client_id: str, name: str, niche: str,
                            tone: str, audience: str, keywords: list[str],
                            extra: dict = None):
        cur = self.conn.cursor()
        cur.execute("""
            INSERT INTO semantic (client_id, name, niche, tone, audience, keywords, extra)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(client_id) DO UPDATE SET
                name=excluded.name, niche=excluded.niche, tone=excluded.tone,
                audience=excluded.audience, keywords=excluded.keywords,
                extra=excluded.extra, updated_at=datetime('now')
        """, (client_id, name, niche, tone, audience,
              json.dumps(keywords), json.dumps(extra or {})))
        self.conn.commit()

    def get_client_profile(self, client_id: str) -> dict | None:
        cur = self.conn.cursor()
        cur.execute("SELECT * FROM semantic WHERE client_id=?", (client_id,))
        row = cur.fetchone()
        if not row:
            return None
        cols = [d[0] for d in cur.description]
        result = dict(zip(cols, row))
        result["keywords"] = json.loads(result["keywords"] or "[]")
        result["extra"] = json.loads(result["extra"] or "{}")
        return result

    def close(self):
        self.conn.close()

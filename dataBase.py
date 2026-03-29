import sqlite3
from typing import List
from models import ItemRequest, ItemResponse
from datetime import datetime

DB_PATH = "items.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # Permite acceder por nombre de columna
    return conn


def create_table():
    """Crea la tabla items si no existe."""
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS items (
                id         INTEGER PRIMARY KEY AUTOINCREMENT,
                name       TEXT    NOT NULL,
                price      REAL    NOT NULL,
                created_at TEXT    NOT NULL DEFAULT (datetime('now'))
            )
        """)
        conn.commit()


def insert_items(items: List[ItemRequest]) -> List[ItemResponse]:
    """Inserta uno o más ítems y retorna los registros creados."""
    with get_connection() as conn:
        inserted = []
        for item in items:
            now = datetime.utcnow().isoformat()
            cursor = conn.execute(
                "INSERT INTO items (name, price, created_at) VALUES (?, ?, ?)",
                (item.name, item.price, now),
            )
            conn.commit()
            row = conn.execute(
                "SELECT * FROM items WHERE id = ?", (cursor.lastrowid,)
            ).fetchone()
            inserted.append(
                ItemResponse(
                    id=row["id"],
                    name=row["name"],
                    price=row["price"],
                    created_at=row["created_at"],
                )
            )
        return inserted


def get_all_items() -> List[ItemResponse]:
    """Retorna todos los ítems de la tabla."""
    with get_connection() as conn:
        rows = conn.execute("SELECT * FROM items ORDER BY id").fetchall()
        return [
            ItemResponse(
                id=r["id"],
                name=r["name"],
                price=r["price"],
                created_at=r["created_at"],
            )
            for r in rows
        ]
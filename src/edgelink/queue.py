
import sqlite3
from pathlib import Path

from src.edgelink.events import Event


class EventQueue:
    """Stores events locally until they can be delivered."""

    def __init__(self, database_path: str = "edgelink.db"):
        self.database_path = database_path

        with self._connect() as connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS event_queue (
                    event_id TEXT PRIMARY KEY,
                    priority TEXT NOT NULL,
                    message TEXT NOT NULL,
                    timestamp TEXT NOT NULL,
                    status TEXT NOT NULL DEFAULT 'PENDING'
                )
            """)

    def _connect(self):
        return sqlite3.connect(self.database_path)

    def add(self, event: Event) -> bool:
        """Store an event. Returns False if its ID is already stored."""
        with self._connect() as connection:
            cursor = connection.execute(
                """
                INSERT OR IGNORE INTO event_queue
                (event_id, priority, message, timestamp)
                VALUES (?, ?, ?, ?)
                """,
                (
                    event.event_id,
                    event.priority.value,
                    event.message,
                    event.timestamp.isoformat(),
                ),
            )

            return cursor.rowcount == 1

    def get_pending(self) -> list[dict]:
        with self._connect() as connection:
            connection.row_factory = sqlite3.Row

            rows = connection.execute(
                """
                SELECT * FROM event_queue
                WHERE status = 'PENDING'
                ORDER BY timestamp ASC
                """
            ).fetchall()

            return [dict(row) for row in rows]

    def mark_delivered(self, event_id: str) -> None:
        with self._connect() as connection:
            connection.execute(
                """
                UPDATE event_queue
                SET status = 'DELIVERED'
                WHERE event_id = ?
                """,
                (event_id,),
            )

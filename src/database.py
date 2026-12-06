import sqlite3


class TriangleDatabase:


    def __init__(self, database_path: str = "triangles.db"):
        # Создаём соединение с БД.
        self.connection = sqlite3.connect(database_path)

        # Позволяет обращаться к значениям строки по названию столбца.
        self.connection.row_factory = sqlite3.Row

        self._create_table()

    def close(self):
        """Закрывает соединение с базой данных."""

        self.connection.close()

    def _create_table(self) -> None:
        """Создаёт таблицу, если она ещё не существует."""

        self.connection.execute(
            """
            CREATE TABLE IF NOT EXISTS triangles (
            length1 TEXT NOT NULL,
            length2 TEXT NOT NULL,
            length3 TEXT NOT NULL,
            triangle_type TEXT NOT NULL,
            error_message TEXT NOT NULL,
            PRIMARY KEY (length1, length2, length3)
            )
            """
        )

        self.connection.commit()

    def add(self, record: dict) -> None:
        """Добавляет результат вычисления в базу данных."""

        self.connection.execute(
            """
            INSERT OR REPLACE INTO triangles (
                length1,
                length2,
                length3,
                triangle_type,
                error_message
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                record["length1"],
                record["length2"],
                record["length3"],
                record["triangle_type"],
                record["error_message"],
            ),
        )

        self.connection.commit()

    def get(
        self,
        side_a: str,
        side_b: str,
        side_c: str
    ) -> dict | None:
        """Получает запись по трём сторонам."""

        row = self.connection.execute(
            """
            SELECT
            length1,
            length2,
            length3,
            triangle_type,
            error_message
            FROM triangles
            WHERE length1 = ?
            AND length2 = ?
            AND length3 = ?
            """,
            (side_a, side_b, side_c),
        ).fetchone()

        if row is None:
            return None

        return dict(row)

    def delete(
        self,
        side_a: str,
        side_b: str,
        side_c: str
    ) -> None:
        """Удаляет запись из базы данных."""

        self.connection.execute(
            """
            DELETE FROM triangles
            WHERE length1 = ?
            AND length2 = ?
            AND length3 = ?
            """,
            (side_a, side_b, side_c),
        )

        self.connection.commit()

        def close(self) -> None:
            """Закрывает соединение с базой данных."""

        self.connection.close()
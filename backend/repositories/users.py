from db import get_conection
from datetime import datetime


class UserRepository:

    def __init__(self):
        self.conn = get_conection()
        self.cursor = self.conn.cursor()

    def get_all(self):
        self.cursor.execute("SELECT * FROM users")
        return self.cursor.fetchall()

    def get_by(self, user_id):
        self.cursor.execute("SELECT * FROM users WHERE id=?", (user_id,))
        return self.cursor.fetchone()

    def get_by_tag(self, tag):
        self.cursor.execute("SELECT * FROM users WHERE tag=?", (tag,))
        return self.cursor.fetchone()

    def create(self, user):

        query = """INSERT INTO users (name, middle_name, last_name, tag, password, experience, levels_completed,lives,last_life_update) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)"""

        self.cursor.execute(
            query,
            (
                user.name,
                user.middle_name,
                user.last_name,
                user.tag,
                user.password,
                0,
                0,
                5,
                datetime.now().isoformat(),
            ),
        )

        self.conn.commit()
        return self.get_by_tag(user.tag)
    
    def add_experience(self, user_id, xp):

        self.cursor.execute(
            """
            UPDATE users
            SET experience = experience + ?
            WHERE id = ?
            """,
            (xp, user_id),
        )

        self.conn.commit()

    def lose_life(self, user_id):

        self.cursor.execute(
            """
            UPDATE users
            SET lives = lives - 1,
                last_life_update = ?
            WHERE id = ? AND lives > 0
            """,
            (datetime.now().isoformat(), user_id),
        )

        self.conn.commit()

    def update():
        pass
    
    def update_lives(self, user_id, lives):

        self.cursor.execute(
            """
            UPDATE users
            SET lives = ?,
                last_life_update = ?
            WHERE id = ?
            """,
        (
              lives,
              datetime.now().isoformat(),
              user_id,
            ),
        )

        self.conn.commit()


    def delete(self, user_id):
        self.cursor.execute("DELETE FROM users WHERE id=?", (user_id,))
        self.conn.commit()

import sqlite3

DB = "api.db"

class Movie:
    def __init__(self, movieId, title, genres):
        self.movieId = movieId
        self.title = title
        self.genres = genres

    def to_dict(self):
        return {
            "movieId": self.movieId,
            "title": self.title,
            "genres": self.genres
        }


def get_movies_from_db():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("SELECT movieId, title, genres FROM movies")
    rows = cur.fetchall()
    conn.close()

    return [Movie(*row) for row in rows]

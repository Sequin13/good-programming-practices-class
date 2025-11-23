import sqlite3

DB = "api.db"

class Link:
    def __init__(self, movieId, imdbId, tmdbId):
        self.movieId = movieId
        self.imdbId = imdbId
        self.tmdbId = tmdbId

    def to_dict(self):
        return {
            "movieId": self.movieId,
            "imdbId": self.imdbId,
            "tmdbId": self.tmdbId
        }


def get_links_from_db():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("SELECT movieId, imdbId, tmdbId FROM links")
    rows = cur.fetchall()
    conn.close()

    return [Link(*row) for row in rows]

import sqlite3

DB = "api.db"

class Tag:
    def __init__(self, userId, movieId, tag, timestamp):
        self.userId = userId
        self.movieId = movieId
        self.tag = tag
        self.timestamp = timestamp

    def to_dict(self):
        return {
            "userId": self.userId,
            "movieId": self.movieId,
            "tag": self.tag,
            "timestamp": self.timestamp
        }


def get_tags_from_db():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("SELECT userId, movieId, tag, timestamp FROM tag")
    rows = cur.fetchall()
    conn.close()

    return [Tag(*row) for row in rows]

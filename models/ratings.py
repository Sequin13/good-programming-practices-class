import sqlite3

DB = "api.db"

class Rating:
    def __init__(self, userId, movieId, rating, timestamp):
        self.userId = userId
        self.movieId = movieId
        self.rating = rating
        self.timestamp = timestamp

    def to_dict(self):
        return {
            "userId": self.userId,
            "movieId": self.movieId,
            "rating": self.rating,
            "timestamp": self.timestamp
        }


def get_ratings_from_db():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("SELECT userId, movieId, rating, timestamp FROM rating")
    rows = cur.fetchall()
    conn.close()

    return [Rating(*row) for row in rows]

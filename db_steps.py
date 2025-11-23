import sqlite3
import pandas as pd

FILES = {
    "links": "database/links.csv",
    "movies": "database/movies.csv",
    "rating": "database/ratings.csv",
    "tag": "database/tags.csv"
}

SCHEMAS = {
    "links": """
        CREATE TABLE IF NOT EXISTS links (
            movieId INTEGER PRIMARY KEY,
            imdbId TEXT,
            tmdbId INTEGER
        );
    """,
    "movies": """
        CREATE TABLE IF NOT EXISTS movies (
            movieId INTEGER PRIMARY KEY,
            title TEXT,
            genres TEXT
        );
    """,
    "rating": """
        CREATE TABLE IF NOT EXISTS rating (
            userId INTEGER,
            movieId INTEGER,
            rating REAL,
            timestamp INTEGER
        );
    """,
    "tag": """
        CREATE TABLE IF NOT EXISTS tag (
            userId INTEGER,
            movieId INTEGER,
            tag TEXT,
            timestamp INTEGER
        );
    """
}

conn = sqlite3.connect("api.db")
cur = conn.cursor()

for table, schema in SCHEMAS.items():
    cur.execute(schema)

conn.commit()

for table, file in FILES.items():
    df = pd.read_csv(file)
    df.to_sql(table, conn, if_exists="append", index=False)

conn.close()

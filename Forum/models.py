import sqlite3

DB_NAME = "database.db"


def get_db():
    return sqlite3.connect(DB_NAME)


class User:

    @staticmethod
    def create(username, password):
        db = get_db()
        db.execute(
            "INSERT INTO users(username,password) VALUES(?,?)", 
            (username, password)
        )
        db.commit()




        

    



    @staticmethod
    def find(username, password):
        db = get_db()



        #  (SQL Injection)
       # query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
        #return db.execute(query).fetchone()





        # (Safe mode)
        query = "SELECT * FROM users WHERE username=? AND password=?"
        return db.execute(query, (username, password)).fetchone()








    @staticmethod
    def get(username):
        db = get_db()
        return db.execute(
            "SELECT * FROM users WHERE username=?",
            (username,)
        ).fetchone()

    @staticmethod
    def update_bio(username, bio):
        conn = sqlite3.connect("database.db")
        cur = conn.cursor()

        cur.execute(
            "UPDATE users SET bio=? WHERE username=?", 
            (bio, username)
        )

        conn.commit()
        conn.close()
        



class Post:

    @staticmethod
    def create(title, content, author):
        db = get_db()

        db.execute(
            "INSERT INTO posts(title,content,author) VALUES(?,?,?)",
            (title, content, author)
        )

        db.commit()

    @staticmethod
    def all():
        db = get_db()
        return db.execute("SELECT * FROM posts").fetchall()

    @staticmethod
    def get(post_id):
        db = get_db()
        return db.execute(
            "SELECT * FROM posts WHERE id=?",
            (post_id,)
        ).fetchone()

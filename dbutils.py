import mysql.connector

class DBUtils:
    def __init__(self, user, password, database, host="127.0.0.1", port=3306):
        self.con = mysql.connector.connect(
            host=host, port=port, user=user, password=password, database=database
        )

    def close(self):
        self.con.close()

    def insert_one(self, sql, params):
        cur = self.con.cursor()
        cur.execute(sql, params)
        self.con.commit()
        cur.close()

    def select(self, sql, params=None):
        cur = self.con.cursor()
        cur.execute(sql, params or ())
        rows = cur.fetchall()
        cur.close()
        return rows

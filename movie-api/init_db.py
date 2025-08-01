import sqlite3

with open("schema.sql") as f:
    sql = f.read()

conn = sqlite3.connect("movies.db")
conn.executescript(sql)
conn.commit()
conn.close()

print("Veritabani olusturuldu ve tablo eklendi.")

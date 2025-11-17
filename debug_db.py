from db_config import DB_USER, DB_PASS, DB_HOST, DB_NAME
import urllib.parse
import pymysql

print("repr(DB_USER) =>", repr(DB_USER))
print("repr(DB_PASS) =>", repr(DB_PASS))
print("repr(DB_HOST) =>", repr(DB_HOST))
print("repr(DB_NAME) =>", repr(DB_NAME))

# show encoded password
print("encoded password =>", urllib.parse.quote_plus(DB_PASS))

try:
    conn = pymysql.connect(host=DB_HOST, user=DB_USER, password=DB_PASS, database=DB_NAME)
    print("pymysql: connected OK")
    conn.close()
except Exception as e:
    print("pymysql connection error:", e)
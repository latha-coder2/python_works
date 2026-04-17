

import mysql.connector
print("program started")

#HOST = "localhost",
#USER = "root",
#PASSWORD = "latharoot123@",
#PORT = 3306,
#DATABASE = "dev"
try:
    print("inside try block")
    conn = mysql.connector.connect(
        host = "127.0.0.1",
        user ="root",
        password = "latharoot123@",
        port = 3306,
        database = "dev",
        use_pure=True
       # connection_timeout = 5
    )
    print(conn)
    print("connected successfully")

except Exception as e:
    print("connection failed")
    print(e)
finally:
    print ("program ended")
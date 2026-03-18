import mysql.connector

con = mysql.connector.connect(host = 'localhost',
                              username = 'root',password = '123456',
                              database = 'nike')

cur = con.cursor()

cur.execute("drop table sales")

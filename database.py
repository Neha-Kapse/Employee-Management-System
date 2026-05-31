import mysql.connector

con=mysql.connector.connect(
    host="localhost",
    user="root",
    password="Adityaneha02",
    database="employee_db"

)

cur=con.cursor()
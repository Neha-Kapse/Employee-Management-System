def views_employee():
    cur.execute("SELECT * FROM employee")

    for row in cur.fetchall():
        print(row)
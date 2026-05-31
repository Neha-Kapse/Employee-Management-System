def add_employee():
    name = input("Enter Name: ")
    dept = input("Enter Department: ")
    salary = float(input("Enter Salary: "))
    email = input("Enter Email: ")

    sql = """
    INSERT INTO employee(name, department, salary, email)
    VALUES(%s,%s,%s,%s)
    """

    cur.execute(sql, (name, dept, salary, email))
    con.commit()

    print("Employee Added Successfully")
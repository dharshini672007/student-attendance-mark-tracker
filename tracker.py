import sqlite3

con = sqlite3.connect('student.db')
con.execute("CREATE TABLE IF NOT EXISTS s (n TEXT, a TEXT, m INT)")

while True:
    x = input("1.Add 2.View 3.Exist: ")
    if x == '1':
        n = input("Name: ")
        a = input("P/A: ")
        m = int(input("Marks: "))
        con.execute("INSERT INTO s (n, a, m) VALUES (?, ?, ?)", (n, a, m))
    elif x == '2':
        for r in con.execute("SELECT * FROM s"): print (r)
    elif x == '3':
        break 
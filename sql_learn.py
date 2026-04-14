import sqlite3
conn=sqlite3.connect("mydatabase.db")
print("База данных создана!")
cursor=conn.cursor()
print("Курсор создан!")
cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY,
        name TEXT,
        age INTEGER
    )
""")
print("Таблица создана!")


conn.commit()
print("data is inserted")
# cursor.execute("SELECT * FROM students where name LIKE 'Z%' or name LIKE 'M%' ") находит то что начинается на буквы в скобках а что бы проверить только первую букву исп %
#cursor.execute("SELECT * FROM students order by age desc ")будет давать от малого к большому возрасту если добавить после 'age' desc Отсортирует в обратную сторону — от большого к маленькому!

cursor.execute("UPDATE students SET age = 20 WHERE name = 'Zhasik'")
conn.commit()
cursor.execute("SELECT * FROM students where name LIKE 'Z%' or name LIKE 'M%' ")# находит то что начинается на буквы в скобках а что бы проверить только первую букву исп %
for row in cursor:
    print(row)
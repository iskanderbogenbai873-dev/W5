import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="postgres",
    user="lazzatukasheva"
)
print("Подключено!")
cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id SERIAL PRIMARY KEY,
        name VARCHAR(100),
        age INTEGER
    )
""")
conn.commit()
print("Таблица создана!")
cursor.execute("DELETE FROM students WHERE name = 'Usha'")
conn.commit()
students=[
    ("Zhasik",18),
    ("Malik",20),
    ("Anuar",21),
    ("Ushangi",22),
]
cursor.execute("DELETE FROM students")
conn.commit()
cursor.execute("SELECT * FROM students WHERE age > 18")
conn.commit()
cursor.executemany("INSERT INTO students (name, age) VALUES (%s, %s)", students)
conn.commit()
cursor.execute("UPDATE students SET age =25 WHERE name = 'Zhasik'")
conn.commit()
cursor.execute("Delete FROM students where name = 'Malik'")
conn.commit()
cursor.execute("SELECT * FROM students")

rows = cursor.fetchall()

for row in rows:
    print(row)
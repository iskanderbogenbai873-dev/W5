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

cursor.execute("SELECT * FROM students")
rows = cursor.fetchall()
for row in rows:
    print(row)
try:
    cursor.execute("INSERT INTO students (name, age) VALUES (%s, %s)", ("Anna", 20))
    conn.commit()
    print("Успешно!")
except Exception as e:
    conn.rollback()
    print(f"Ошибка: {e}")
try:
        cursor.execute("INSERT INTO students (name, age) VALUES (%s, %s)", ("Bob", "не число"))
        conn.commit()
        print("Успешно!")
except Exception as e:
        conn.rollback()
        print(f"Ошибка поймана: {e}")

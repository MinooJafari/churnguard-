import sqlite3

conn = sqlite3.connect("exercises/students.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS grades (
    id INTEGER PRIMARY KEY,
    student_id INTEGER,
    course TEXT,
    score REAL,
    FOREIGN KEY (student_id) REFERENCES students(id)
)
""")

students = [
    (1, "Ali"),
    (2, "Sara"),
    (3, "Reza"),
    (4, "Mina"),
    (5, "Omid"),
]
cur.executemany("INSERT OR IGNORE INTO students VALUES (?, ?)", students)

grades = [
    (1, 1, "Math", 18),
    (2, 1, "Physics", 15),
    (3, 2, "Math", 20),
    (4, 2, "Physics", 17),
    (5, 3, "Math", 12),
    (6, 3, "Physics", 14),
    (7, 4, "Math", 16),
    (8, 4, "Physics", 19),
    (9, 5, "Math", 13),
    (10, 5, "Physics", 11),
]
cur.executemany("INSERT OR IGNORE INTO grades VALUES (?, ?, ?, ?)", grades)

conn.commit()
conn.close()
print("Database created!")
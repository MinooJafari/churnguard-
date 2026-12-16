import sqlite3

conn = sqlite3.connect("exercises/students.db")
cur = conn.cursor()

print("--- JOIN: name, course and score of each student ---")
cur.execute("""
SELECT students.name, grades.course, grades.score
FROM students
JOIN grades ON students.id = grades.student_id
""")
for row in cur.fetchall():
    print(row)

print()
print("--- GROUP BY: average score of each student ---")
cur.execute("""
SELECT students.name, AVG(grades.score)
FROM students
JOIN grades ON students.id = grades.student_id
GROUP BY students.name
""")
for row in cur.fetchall():
    print(row)

conn.close()
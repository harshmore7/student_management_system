from db import get_connection

class StudentManager:

    def add_student(self, name, age, course, email):
        conn = get_connection()

        if conn is None:
            return

        try:
            cursor = conn.cursor()

            query = "INSERT INTO students (name, age, course, email) VALUES (%s, %s, %s, %s)"
            values = (name, age, course, email)

            cursor.execute(query, values)
            conn.commit()

            print("✅ Student added successfully!")

        except Exception as e:
            print("❌ Error while adding student:", e)

        finally:
            cursor.close()
            conn.close()

    def view_students(self):
        conn = get_connection()

        if conn is None:
            return

        try:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM students")
            students = cursor.fetchall()

            if not students:
                print("⚠ No students found.")
            else:
                for student in students:
                    print(student)

        except Exception as e:
            print("❌ Error while fetching students:", e)

        finally:
            cursor.close()
            conn.close()

    def delete_student(self, student_id):
        conn = get_connection()

        if conn is None:
            return

        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM students WHERE id = %s", (student_id,))
            conn.commit()

            if cursor.rowcount == 0:
                print("⚠ Student not found.")
            else:
                print("✅ Student deleted successfully!")

        except Exception as e:
            print("❌ Error while deleting student:", e)

        finally:
            cursor.close()
            conn.close()

    def update_student(self, student_id, name, age, course, email):
        conn = get_connection()
        cursor = conn.cursor()

        query = """
        UPDATE students
        SET name=%s, age=%s, course=%s, email=%s
        WHERE id=%s
        """

        cursor.execute(query, (name, age, course, email, student_id))
        conn.commit()

        print("Student updated successfully!")

        cursor.close()
        conn.close()

    def search_student(self, student_id):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM students WHERE id = %s", (student_id,))
        student = cursor.fetchone()

        if student:
            print(student)
        else:
            print("Student not found")

        cursor.close()
        conn.close()
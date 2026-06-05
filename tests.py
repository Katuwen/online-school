import unittest
from storage import SchoolSystem


class TestSchoolSystem(unittest.TestCase):
    def setUp(self):
        self.system = SchoolSystem()
        # Создаем тестовые данные
        self.teacher = self.system.add_teacher("Иван", "Python")
        self.student = self.system.add_student("Петр", "petr@test.com")
        self.course = self.system.add_course(
            "Основы Python", "Программирование", self.teacher.id
        )

    def test_add_student(self):
        self.assertIsNotNone(self.student)
        self.assertIn(self.student.id, self.system.students)

    def test_add_teacher(self):
        self.assertIsNotNone(self.teacher)
        self.assertIn(self.teacher.id, self.system.teachers)

    def test_add_course(self):
        self.assertIsNotNone(self.course)
        self.assertIn(self.course.id, self.system.courses)


if __name__ == '__main__':
    unittest.main()

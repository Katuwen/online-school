class Student:
    def __init__(self, student_id: str, name: str, email: str):
        self.id = student_id
        self.name = name
        self.email = email
        self.courses_history: list[dict] = []

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "courses_history": self.courses_history
        }

    @staticmethod
    def from_dict(data: dict) -> 'Student':
        s = Student(data['id'], data['name'], data['email'])
        s.courses_history = data.get('courses_history', [])
        return s


class Teacher:
    def __init__(self, teacher_id: str, name: str, specialization: str):
        self.id = teacher_id
        self.name = name
        self.specialization = specialization

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "specialization": self.specialization
        }

    @staticmethod
    def from_dict(data: dict) -> 'Teacher':
        return Teacher(data['id'], data['name'], data['specialization'])


class Assignment:
    """Домашнее задание к уроку"""
    def __init__(self, assignment_id: str, title: str):
        self.id = assignment_id
        self.title = title
        self.grades: dict[str, int] = {}

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "grades": self.grades
        }

    @staticmethod
    def from_dict(data: dict) -> 'Assignment':
        a = Assignment(data['id'], data['title'])
        a.grades = data.get('grades', {})
        return a


class Lesson:
    """Урок внутри модуля"""
    def __init__(self, lesson_id: str, title: str):
        self.id = lesson_id
        self.title = title
        self.assignments: list[Assignment] = []

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "assignments": [a.to_dict() for a in self.assignments]
        }

    @staticmethod
    def from_dict(data: dict) -> 'Lesson':
        li = Lesson(data['id'], data['title'])
        li.assignments = [
            Assignment.from_dict(a)
            for a in data.get('assignments', [])
        ]
        return li


class Module:
    """Модуль курса, содержащий уроки"""
    def __init__(self, module_id: str, title: str):
        self.id = module_id
        self.title = title
        self.lessons: list[Lesson] = []

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "lessons": [li.to_dict() for li in self.lessons]
        }

    @staticmethod
    def from_dict(data: dict) -> 'Module':
        m = Module(data['id'], data['title'])
        m.lessons = [Lesson.from_dict(li) for li in data.get('lessons', [])]
        return m


class Course:
    STATUS_ACTIVE = "активен"
    STATUS_COMPLETED = "завершён"

    def __init__(
        self,
        course_id: str,
        title: str,
        topic: str,
        teacher_id: str
    ):
        self.id = course_id
        self.title = title
        self.topic = topic
        self.teacher_id = teacher_id
        self.status = Course.STATUS_ACTIVE
        self.students_ids: list[str] = []
        self.modules: list[Module] = []

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "topic": self.topic,
            "teacher_id": self.teacher_id,
            "status": self.status,
            "students_ids": self.students_ids,
            "modules": [m.to_dict() for m in self.modules]
        }

    @staticmethod
    def from_dict(data: dict) -> 'Course':
        c = Course(
            data['id'],
            data['title'],
            data['topic'],
            data['teacher_id']
        )
        c.status = data['status']
        c.students_ids = data['students_ids']
        c.modules = [Module.from_dict(m) for m in data.get('modules', [])]
        return c

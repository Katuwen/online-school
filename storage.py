import json
import os
from models import Student, Teacher, Course, Module, Lesson, Assignment
from typing import Dict
from datetime import datetime

DATA_FILE = "school_data.json"


class SchoolSystem:
    def __init__(self):
        self.students: Dict[str, Student] = {}
        self.teachers: Dict[str, Teacher] = {}
        self.courses: Dict[str, Course] = {}
        if os.path.exists(DATA_FILE):
            self.load_data()
        else:
            print("База данных не найдена. Создана новая.")

    # --- Операции с данными (Задание 2 + 6) ---

    def add_student(self, name: str, email: str) -> Student:
        sid = f"S_{len(self.students) + 1}"
        student = Student(sid, name, email)
        self.students[sid] = student
        return student

    def add_teacher(self, name: str, specialization: str) -> Teacher:
        tid = f"T_{len(self.teachers) + 1}"
        teacher = Teacher(tid, name, specialization)
        self.teachers[tid] = teacher
        return teacher

    def add_course(self, title: str, topic: str, teacher_id: str) -> Course:
        cid = f"C_{len(self.courses) + 1}"
        if teacher_id not in self.teachers:
            raise ValueError(f"Преподаватель с ID {teacher_id} не найден")
        course = Course(cid, title, topic, teacher_id)
        self.courses[cid] = course
        return course

    def enroll_student(self, course_id: str, student_id: str) -> bool:
        """Зачисляет студента на курс."""
        course = self.courses.get(course_id)
        student = self.students.get(student_id)
        if not course or not student:
            return False
        if student_id in course.students_ids:
            return False  # уже зачислен
        course.students_ids.append(student_id)
        return True
    # --- Задание 6: Модули и уроки ---

    def add_module_to_course(self, course_id: str, module_title: str) -> bool:
        course = self.courses.get(course_id)
        if not course or course.status != Course.STATUS_ACTIVE:
            return False
        mid = f"M_{len(course.modules) + 1}"
        module = Module(mid, module_title)
        course.modules.append(module)
        return True

    def add_lesson_to_module(
        self, course_id: str, module_id: str, lesson_title: str
    ) -> bool:
        course = self.courses.get(course_id)
        if not course:
            return False
        module = next((m for m in course.modules if m.id == module_id), None)
        if not module:
            return False
        lid = f"L_{len(module.lessons) + 1}"
        lesson = Lesson(lid, lesson_title)
        module.lessons.append(lesson)
        return True

    def add_assignment_to_lesson(
        self,
        course_id: str,
        module_id: str,
        lesson_id: str,
        assignment_title: str
    ) -> bool:
        course = self.courses.get(course_id)
        if not course:
            return False
        module = next((m for m in course.modules if m.id == module_id), None)
        if not module:
            return False
        lesson = next(
            (li for li in module.lessons if li.id == lesson_id),
            None
        )
        if not lesson:
            return False
        aid = f"A_{len(lesson.assignments) + 1}"
        assignment = Assignment(aid, assignment_title)
        lesson.assignments.append(assignment)
        return True

    # --- Задание 7: Работа с оценками (через задания) ---
    def set_assignment_grade(
        self,
        course_id: str,
        module_id: str,
        lesson_id: str,
        assignment_id: str,
        student_id: str,
        grade: int
    ) -> bool:
        """Выставляет оценку за конкретное домашнее задание"""
        course = self.courses.get(course_id)
        if not course or student_id not in self.students:
            return False
        module = next((m for m in course.modules if m.id == module_id), None)
        if not module:
            return False
        lesson = next(
            (li for li in module.lessons if li.id == lesson_id),
            None
        )
        if not lesson:
            return False
        assignment = next(
            (a for a in lesson.assignments if a.id == assignment_id),
            None
        )
        if not assignment:
            return False
        if student_id not in assignment.grades:
            assignment.grades[student_id] = grade
            return True
        return False

    def calculate_course_average(
        self, student_id: str, course_id: str
    ) -> float:
        """Собирает все оценки студента по курсу из всех заданий"""
        course = self.courses.get(course_id)
        student = self.students.get(student_id)
        if not course or not student or student_id not in course.students_ids:
            return 0.0
        all_grades = []
        for module in course.modules:
            for lesson in module.lessons:
                for assignment in lesson.assignments:
                    if student_id in assignment.grades:
                        all_grades.append(assignment.grades[student_id])
        if not all_grades:
            return 0.0
        return sum(all_grades) / len(all_grades)

    def complete_course(self, course_id: str) -> bool:
        course = self.courses.get(course_id)
        if not course or course.status == Course.STATUS_COMPLETED:
            return False

        course.status = Course.STATUS_COMPLETED
        # Обновление истории студентов с учетом новых оценок
        for sid in course.students_ids:
            if sid in self.students:
                student = self.students[sid]
                avg_score = self.calculate_course_average(sid, course_id)
                history_record = {
                    "course_id": course_id,
                    "course_title": course.title,
                    "date_completed": datetime.now().strftime("%Y-%m-%d"),
                    "average_grade": round(avg_score, 2),
                    "total_assignments_graded": sum(
                        1
                        for m in course.modules
                        for li in m.lessons
                        for a in li.assignments
                        if sid in a.grades
                    )
                }
                student.courses_history.append(history_record)
        return True

    # --- Сохранение и загрузка (Задание 5) ---

    def save_data(self):
        data = {
            "students": [s.to_dict() for s in self.students.values()],
            "teachers": [t.to_dict() for t in self.teachers.values()],
            "courses": [c.to_dict() for c in self.courses.values()]
        }
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
        print(f"Данные успешно сохранены в {DATA_FILE}")

    def load_data(self):
        try:
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)
            # Восстановление связей
            for s_data in data.get('students', []):
                self.students[s_data['id']] = Student.from_dict(s_data)
            for t_data in data.get('teachers', []):
                self.teachers[t_data['id']] = Teacher.from_dict(t_data)
            for c_data in data.get('courses', []):
                course = Course.from_dict(c_data)
                if course.teacher_id in self.teachers:
                    self.courses[course.id] = course
                else:
                    print(f"Курс {course.id} пропущен: нет преподавателя.")
            print("Данные успешно загружены.")
        except FileNotFoundError:
            pass
        except json.JSONDecodeError:
            print("Ошибка чтения файла данных.")

    # --- Добавляем этот метод в класс SchoolSystem ---
    def export_report_csv(
        self, report_type: str, entity_id: str, filename: str
    ):
        import csv
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            if report_type == 'student':
                student = self.students.get(entity_id)
                if not student:
                    print("Студент не найден.")
                    return
                writer.writerow(
                    ["ID", "Имя", "Email", "Средний балл", "Курсы"]
                )
                # Расчет среднего балла по истории
                total_avg = 0
                count = 0
                courses_list = []
                for h in student.courses_history:
                    total_avg += h['average_grade']
                    count += 1
                    courses_list.append(h['course_title'])
                avg = round(total_avg / count, 2) if count > 0 else 0
                courses_str = ", ".join(courses_list)
                writer.writerow(
                    [student.id, student.name, student.email, avg, courses_str]
                )
                print(f"Отчёт по студенту сохранён в {filename}")

            elif report_type == 'teacher':
                teacher = self.teachers.get(entity_id)
                if not teacher:
                    print("Преподаватель не найден.")
                    return
                # Подсчет активных курсов
                active_count = sum(
                    1
                    for c in self.courses.values()
                    if c.teacher_id == entity_id
                    and c.status == Course.STATUS_ACTIVE
                )
                writer.writerow(
                    ["ID", "Имя", "Специализация", "Активные курсы"]
                )
                writer.writerow(
                    [teacher.id,
                     teacher.name,
                     teacher.specialization,
                     active_count]
                )
                print(f"Отчёт по преподавателю сохранён в {filename}")

            elif report_type == 'course':
                course = self.courses.get(entity_id)
                if not course:
                    print("Курс не найден.")
                    return
                # Расчет среднего балла курса
                all_scores: list[int] = []
                for module in course.modules:
                    for lesson in module.lessons:
                        for assignment in lesson.assignments:
                            all_scores.extend(assignment.grades.values())
                avg = round(
                    sum(all_scores) / len(all_scores), 2
                ) if all_scores else 0
                writer.writerow(
                    ["ID",
                     "Название",
                     "Тема",
                     "Статус",
                     "Учащихся",
                     "Ср. балл"]
                )
                writer.writerow(
                    [course.id,
                     course.title,
                     course.topic,
                     course.status,
                     len(course.students_ids), avg]
                )
                print(f"Отчёт по курсу сохранён в {filename}")
            else:
                print("Неверный тип отчёта.")

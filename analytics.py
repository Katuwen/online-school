from models import Course


def print_student_report(student, courses_db):
    """Формирует отчет по студенту с учетом новых оценок за задания"""
    print(f"\n--- Отчёт по студенту: {student.name} ({student.email}) ---")
    print(f"Всего пройденных курсов: {len(student.courses_history)}")
    if not student.courses_history:
        print("История прохождений пуста.")
        return

    for i, record in enumerate(student.courses_history, 1):
        course_title = record['course_title']
        course_id = record['course_id']
        date_completed = record['date_completed']
        avg_grade = record['average_grade']
        print(f"\n{i}. Курс: {course_title} (ID: {course_id})")
        print(f"   Дата завершения: {date_completed}")
        print(f"   Средняя оценка: {avg_grade}")
        if 'total_assignments_graded' in record:
            print(f"Выполнено заданий: {record['total_assignments_graded']}")

    # Общая средняя успеваемость
    total = sum(r['average_grade'] for r in student.courses_history)
    overall_avg = total / len(student.courses_history)
    print(f"\nОбщая средняя успеваемость: {round(overall_avg, 2)}")


def print_all_courses(courses_db, teachers_db):
    """Выводит список всех курсов с новой структурой данных"""
    print("\n--- Список всех курсов ---")
    if not courses_db:
        print("Курсы отсутствуют.")
        return
    for cid, course in courses_db.items():
        teacher_name = (
            teachers_db[course.teacher_id].name
            if course.teacher_id in teachers_db
            else "Неизвестно"
        )
        status_icon = (
            "[ЗАВЕРШЁН]"
            if course.status == Course.STATUS_COMPLETED
            else "[АКТИВЕН]"
        )
        print(f"\nID: {cid}")
        print(f"Название: {course.title}")
        print(f"Тема: {course.topic}")
        print(f"Преподаватель: {teacher_name}")
        print(f"Статус: {course.status} {status_icon}")
        print(f"Учащихся: {len(course.students_ids)}")
        # Расчет среднего балла по всем заданиям курса
        all_scores = []
        for module in course.modules:
            for lesson in module.lessons:
                for assignment in lesson.assignments:
                    all_scores.extend(assignment.grades.values())  # 1
        if course.status == Course.STATUS_COMPLETED and all_scores:
            avg = sum(all_scores) / len(all_scores)
            print(f"Средний балл группы: {round(avg, 2)}")
        elif all_scores:
            avg_score = sum(all_scores) / len(all_scores)
            print(f"Текущий ср. балл (активный курс): {round(avg_score, 2)}")


def print_teacher_report(teacher, courses_db):
    """Отчет по преподавателю (Задание 8)"""
    print(f"\n=== Отчёт по преподавателю: {teacher.name} ===")
    active_courses = [
        c for c in courses_db.values()
        if c.teacher_id == teacher.id
        and c.status == Course.STATUS_ACTIVE
    ]
    completed_courses = [
        c for c in courses_db.values()
        if c.teacher_id == teacher.id
        and c.status == Course.STATUS_COMPLETED
    ]
    print(f"Количество активных курсов: {len(active_courses)}")
    print(f"Количество завершённых курсов: {len(completed_courses)}")
    print("\nЗавершённые курсы:")
    for c in completed_courses:
        print(f"- {c.title} - Завершен")
    # Средняя успеваемость по всем оценкам всех курсов
    all_grades = []
    for c in active_courses + completed_courses:
        for module in c.modules:
            for lesson in module.lessons:
                for assignment in lesson.assignments:
                    all_grades.extend(list(assignment.grades.values()))
    if all_grades:
        avg = sum(all_grades) / len(all_grades)
        print(f"Средняя успеваемость студентов: {round(avg, 2)}")
    else:
        print("Нет оценок для анализа.")


def visualize_student_stats(student, courses_db):
    """Визуализация статистики студента (Задание 10)"""
    print(f"\n📊 Визуализация статистики студента: {student.name}")
    hist = student.courses_history
    if not hist:
        print("Нет пройденных курсов.")
        return
    grades = [h['average_grade'] for h in hist]
    titles = [h['course_title'] for h in hist]
    bar_width = 30
    print(f"{'Курс':<25} | {'Оценка'}")
    print("-" * 40)
    for title, grade in zip(titles, grades):
        bars = int((grade / 100) * bar_width)
        bar_char = "█" * bars
        spaces = bar_width - bars
        print(f"{title:<25} | [{bar_char}{spaces*' '}] {grade}")

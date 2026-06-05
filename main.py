from storage import SchoolSystem
from analytics import (
    print_student_report,
    print_all_courses,
    print_teacher_report,
    visualize_student_stats
)


def get_input(prompt, is_int=False):
    while True:
        val = input(prompt)
        if is_int:
            try:
                return int(val)
            except ValueError:
                print("Пожалуйста, введите число.")
        else:
            return val


def main_menu():
    system = SchoolSystem()
    while True:
        print("\n=== Меню системы управления онлайн-школой v2.0 ===")
        print("1. Добавить студента")
        print("2. Добавить преподавателя")
        print("3. Создать курс")
        print("4. Вывести список всех курсов")
        print("5. Зачислить студента на курс")
        print("6. Добавить модуль к курсу")
        print("7. Добавить урок к модулю")
        print("8. Добавить задание к уроку")
        print("9. Выставить оценку за задание")
        print("10. Завершить курс")
        print("11. Показать отчёт по студенту")
        print("12. Отчёт по преподавателю")
        print("13. Экспорт отчёта в CSV")
        print("14. Визуализация статистики студента")
        print("15. Сохранить и выйти")
        choice = get_input("Выберите действие: ")

        if choice == '1':
            name = get_input("Имя студента: ")
            email = get_input("Email студента: ")
            s = system.add_student(name, email)
            print(f"Студент создан! ID: {s.id}")

        elif choice == '2':
            name = get_input("Имя преподавателя: ")
            spec = get_input("Специализация: ")
            t = system.add_teacher(name, spec)
            print(f"Преподаватель создан! ID: {t.id}")

        elif choice == '3':
            title = get_input("Название курса: ")
            topic = get_input("Тема курса: ")
            tid = get_input("ID преподавателя (например, T_1): ")
            try:
                c = system.add_course(title, topic, tid)
                print(f"Курс создан! ID: {c.id}")
            except ValueError as e:
                print(f"Ошибка: {e}")

        elif choice == '4':
            print_all_courses(system.courses, system.teachers)

        elif choice == '5':
            cid = get_input("ID курса: ")
            sid = get_input("ID студента: ")
            if system.enroll_student(cid, sid):
                print("Студент зачислен успешно.")
            else:
                print("Ошибка: Неверный ID или студент уже зачислен.")

        elif choice == '6':
            cid = get_input("ID курса: ")
            m_title = get_input("Название модуля: ")
            if system.add_module_to_course(cid, m_title):
                print("Модуль добавлен.")
            else:
                print("Ошибка: Неверный ID или курс завершён.")

        elif choice == '7':
            cid = get_input("ID курса: ")
            mid = get_input("ID модуля: ")
            l_title = get_input("Название урока: ")
            if system.add_lesson_to_module(cid, mid, l_title):
                print("Урок добавлен.")
            else:
                print("Ошибка: Неверный ID или модуль не найден.")

        elif choice == '8':
            cid = get_input("ID курса: ")
            mid = get_input("ID модуля: ")
            lid = get_input("ID урока: ")
            a_title = get_input("Название задания: ")
            if system.add_assignment_to_lesson(cid, mid, lid, a_title):
                print("Задание добавлено.")
            else:
                print("Ошибка: Проверьте ID модуля и урока.")

        elif choice == '9':
            cid = get_input("ID курса: ")
            mid = get_input("ID модуля: ")
            lid = get_input("ID урока: ")
            aid = get_input("ID задания: ")
            sid = get_input("ID студента: ")
            grade = get_input("Оценка (1-100): ", is_int=True)
            if system.set_assignment_grade(cid, mid, lid, aid, sid, grade):
                print("Оценка выставлена.")
            else:
                print("Ошибка: Проверьте ID или статус курса/студента.")

        elif choice == '10':
            cid = get_input("ID курса для завершения: ")
            if system.complete_course(cid):
                print(f"Курс {cid} завершён. История студентов обновлена.")
                system.save_data()
            else:
                print("Ошибка: Неверный ID или курс уже завершён.")

        elif choice == '11':
            sid = get_input("ID студента: ")
            if sid in system.students:
                print_student_report(system.students[sid], system.courses)
            else:
                print("Студент не найден.")

        elif choice == '12':
            tid = get_input("ID преподавателя: ")
            if tid in system.teachers:
                print_teacher_report(system.teachers[tid], system.courses)
            else:
                print("Преподаватель не найден.")

        elif choice == '13':
            r_type = get_input("Тип отчёта (student/teacher/course): ").lower()
            eid = get_input("ID объекта: ")
            fname = get_input("Имя файла (.csv): ")
            if not fname.endswith('.csv'):
                fname += '.csv'
            system.export_report_csv(r_type, eid, fname)

        elif choice == '14':
            sid = get_input("ID студента: ")
            if sid in system.students:
                visualize_student_stats(system.students[sid], system.courses)
            else:
                print("Студент не найден.")

        elif choice == '15':
            system.save_data()
            print("До свидания!")
            break
        else:
            print("Некорректный выбор.")


if __name__ == "__main__":
    main_menu()

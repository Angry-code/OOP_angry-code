class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer, Lecturer) and course in lecturer.courses_attached:
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return "Ошибка"

    def _avarege_score(self):
        if len(self.grades) != 0:
            return sum(sum(array) for array in self.grades.values()) / len(self.grades)
        else:
            return 0

    def __str__(self):
        if len(self.finished_courses) != 0:
            return f"Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за домашние задания: {(self._avarege_score())}\nКурсы в процессе изучения: {','.join(self.courses_in_progress)}\nЗавершенные курсы: {','.join(self.finished_courses)}\n"
        else:
            return f"Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за домашние задания: {(self._avarege_score())}\nКурсы в процессе изучения: {','.join(self.courses_in_progress)}\nЗавершенные курсы: Нет завершенных курсов\n"

    def __gt__(self, other):
        return self._avarege_score() > other._avarege_score()


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def _avarege_score(self):
        if len(self.grades) != 0:
            return sum(sum(array) for array in self.grades.values()) / len(self.grades)
        else:
            return 0

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за лекции: {self._avarege_score()}\n"

    def __eq__(self, other):
        return self._avarege_score() == other._avarege_score()


class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def rate_hw(self, student, course, grade):
        if (
            isinstance(student, Student)
            and course in self.courses_attached
            and course in student.courses_in_progress
        ):
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return "Ошибка"

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}\n"


def avarage_course_score_student(students, course):
    count = 0
    total = 0
    for student in students:
        if course in student.courses_in_progress:
            total += sum(student.grades[course])
            count += len(student.grades[course])
    if count == 0:
        return "Нет оценок"
    else:
        return total / count


def avarage_course_score_lecture(lecturers, course):
    count = 0
    total = 0
    for lecturer in lecturers:
        if course in lecturer.courses_attached:
            total += sum(lecturer.grades[course])
            count += len(lecturer.grades[course])
    if count == 0:
        return "Нет оценок"
    else:
        return total / count


students_all = []
lecturer_all = []

student1 = Student("Ruoy", "Eman", "your_gender")
student2 = Student("Ольга", "Алехина", "Ж")
student1.courses_in_progress += ["Python", "Java"]
student2.courses_in_progress += ["Python", "C++", "Java"]
students_all.append(student1)
students_all.append(student2)

mentor1 = Mentor("Some", "Buddy")
mentor2 = Mentor("Nick", "New")

lecturer1 = Lecturer("Иван", "Иванов")
lecturer2 = Lecturer("Саша", "Шведов")
lecturer1.courses_attached += ["Python", "C++"]
lecturer2.courses_attached += ["Python", "Java"]
lecturer_all.append(lecturer1)
lecturer_all.append(lecturer2)

student1.rate_lecture(lecturer1, "Python", 7)
student2.rate_lecture(lecturer1, "С++", 8)
student2.rate_lecture(lecturer2, "Java", 7)

reviewer1 = Reviewer("Пётр", "Петров")
reviewer2 = Reviewer("Jane", "Kasper")
reviewer1.courses_attached += ["Python", "C++", "Java"]
reviewer2.courses_attached += ["Python", "Java"]

reviewer1.rate_hw(student1, "Python", 7)
reviewer2.rate_hw(student1, "Java", 8)
reviewer1.rate_hw(student2, "C++", 9)
reviewer1.rate_hw(student1, "Java", 5)
reviewer2.rate_hw(student2, "Java", 9)

course = "Java"

print(avarage_course_score_student(students_all, course))
print(avarage_course_score_lecture(lecturer_all, course))

print(student1 > student2)

print(student1)

print(lecturer1)

print(reviewer1)

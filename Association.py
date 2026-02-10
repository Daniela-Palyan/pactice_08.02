# Խնդիր 5 — Association
# Ստեղծել Student և Course class-եր։
# Պահանջներ․
# Student-ը պետք է ունենա name
# Course-ը պետք է ունենա title
# Ստեղծել մի քանի ուսանող և մի քանի դասընթաց
# Գրել ֆունկցիա կամ մեթոդ, որով ուսանողը «գրանցվում է» դասընթացի (association)
# Տպել՝ որ ուսանողը որ դասընթացում է գրանցվել
class Student:
    def __init__(self, name):
        self.name = name
    def add_course(self, course):
        if not isinstance(course, Course):
            raise TypeError("Incorrect type!")

        print("Student: ", self.name, "has been signed up on course:", course.title)


class Course:
    def __init__(self, title):
        self.title = title


s1 = Student("Katrin")
chess = Course("Chess")
Matan = Course("Matanaliz")

s1.add_course(chess)
s1.add_course(Matan)

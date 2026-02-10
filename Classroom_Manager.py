# Խնդիր 3 — Classroom Manager
# Ստեղծել Classroom class․
# attributes: name, students (list)
# operations:
# mutator: add_student(name) (չթող duplicate)
# mutator: remove_student(name) (եթե չկա՝ ոչինչ չանի)
# selector: count_students()
# selector: has_student(name) → True/False

class Classroom:
    def __init__(self, name, students):
        if not isinstance(name, str) or isinstance(students, list):
            raise TypeError("Incorrect type of arguments!")
        
        self.__name = name
        self.__students = students
    
    def add_student(self, name):
        if not isinstance(name, str):
            raise TypeError("Incorrect type of argument!")
        
        if not name in self.__students:
            self.__students.append(name)
        
    def remove_student(self, name):
        if not isinstance(name, str):
            raise TypeError("Incorrect type of argument!")
        
        if name in self.__students:
            self.__students.remove(name)

    def count_students(self):
        return len(self.__students)
    
    def has_student(self, name):
        if not isinstance(name, str):
            raise TypeError("Incorrect type of argument!")

        return name in self.__students
        
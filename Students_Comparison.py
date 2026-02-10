# Խնդիր 4 — Students Comparison
# Ստեղծել Student class․
# attributes: name, average_grade
# operations:
# selector: is_better_than(other_student) → True եթե իր միջինը մեծ է մյուսից
#  Task
# Ստեղծել 3 ուսանող
# Համեմատել՝ ով է լավագույնը
# Տպել լավագույն ուսանողի անունը
class Student:
    def __init__(self, name, average_grade):
        if not isinstance(name, str) or not isinstance(average_grade, (int, float)):
            raise TypeError("Incorrect type")
        
        if average_grade < 0:
            raise ValueError("Grade can't be negative")
        
        self.name = name
        self.average_grade = average_grade

    def is_better_than(self, other_student):
        if not isinstance(other_student, Student):
            raise TypeError("Incorrect type")
        
        return self.average_grade > other_student.average_grade



s1 = Student('Katrin', 6)
s2 = Student("Dany", 4)
s3 = Student("Nare", 7)

if (s1.is_better_than(s2)):
    if s1.is_better_than(s3):
        print (s1.name, "is the best student!")

    else:
        print (s3.name, "is the best student!")
else:
    if s2.is_better_than(s3):
        print (s2.name, "is the best student!")

    else:
        print (s3.name, "is the best student!")
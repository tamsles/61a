class Person:
    pass

class Worker:
     pass

class Student:
    pass

class Teacher:
    pass

# zhongdian
class Factory:
    def get_person(self, p_type):
        if p_type == "worker":
            return Worker()
        elif p_type == "student":
            return Student()
        elif p_type == "teacher":
            return Teacher()

pf = Factory()
worker = pf.get_person("worker")
teacher = pf.get_person("teacher")
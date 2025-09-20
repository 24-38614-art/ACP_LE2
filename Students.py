class Student:
    def __init__(self, student_id, student_name, email, grades=None, courses = None):
        self.id_name = (student_id, student_name) #tuple combine ID and name 
        self.email = email # string 
        self.grades = grades if grades is not None else{} #dictionary {subject: score}
        self.courses =courses if courses is not None else set() # set of enrolled
    def __str__(self):
        return (f"Student ID:  {self.id_name[0]} \n"
               f"Name: {self.id_name[1]}\n"
               f"Email: {self.email}\n"
               f"grades: {self.grades}\n"
               f"Courses: {', '.join(self.courses) if self.courses else 'None'}") 
    
class Student_records:
    def __init__(self):
        self.students = []
    
    #adding students 
    def add_students(self, student_id, email = None, grades = None, courses = None):
        new_students(self, student_id, email, grades,courses)
        self.students.append(new_student)
        return "Student added successfully"

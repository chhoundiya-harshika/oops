class student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    
    def calculate_per(self):
        return sum(self.marks)/len(self.marks)
    
    def display(self):
        print("student name:", self.name)
        print("percentage:", self.calculate_per())
        
        if self.calculate_per() >=40:
            print("result: pass")
        else:
            print("resul:fail")
try:
    name= input("enter name")
    
    marks = []
    for i in range(3):
        mark= int(input("enter marks"))
        if mark<0 and mark>100:
            raise ValueError("Marks mus b")
        marks.append(mark)
    s=student(name,marks)
    s.display( )
except ValueError as e:
    print("Error:",e)
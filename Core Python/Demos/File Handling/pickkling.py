#Write a program to write a object of student in list
import pickle
class Student:
    def __init__(self, id, name):
        self.id = id
        self.name = name 
    def display(self):
        print(f"Id={self.id}, Name={self.name}")
    def __str__(self):
        return f"{self.id}\t{self.name}"
s1=Student(12,"Reva")
s2=Student(1,"Shree")
s3=Student(3,"Vishu")
s1.display()
s2.display()
s3.display()

# with open("student.txt",'r')as f:
#     d=f.read()
#     print(d)
#     d.display()

# f=open("student.dat",'ab')
# pickle.dump(s3,f)
# pickle.dump(s2,f)

# f=open("student.dat",'rb+')
# d=pickle.load(f)
# d.display()
# d1=pickle.load(f)
# d1.display()

f=open("demo2.dat",'wb+')
li=[s1,s2,s3]
pickle.dump(li,f)
f.seek(0)
d=pickle.load(f)
for i in d:
    i.display()

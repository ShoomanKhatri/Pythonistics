# class Dog:
#     def __init__(self,name):
#         self.name = name
       


#     def bark(self):
#         print(self.name,"dog is barking")

# d1 = Dog("Tommy")
# d2 = Dog("lily")

# d1.bark()
# d2.bark()

class student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade
        # print(self.name,self.grade)
    
    def show(self):
        print("student",self.name)
        print("grade", self.grade)

s1 = student("rose",1)
s1.show()
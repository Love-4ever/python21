class student:
    grade = 10
    mark = 500

    def __init__(self, name, age):
        self.name = name
        self.age = age
    
Michelle = student("Michelle",10)
Phoenix = student("Phoenix",11)
Jayda = student("Jayda",10)

print("My name is", Michelle.name,"and I am",Michelle.age,"and my grade is",Michelle.mark)
print("My name is", Phoenix.name,"and I am",Phoenix.age,"and my grade is",Phoenix.mark)
print("My name is", Jayda.name,"and I am",Jayda.age,"and my grade is",Jayda.grade)

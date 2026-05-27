name = "Penguin"
age = 15
is_student = True
weight = 25.6

print("Name:", name)
print("Data type of Name is", type(name))

print("Age:", age)
print("Data Type of Age is", type(age))

print("is student", is_student)
print("Data Type of is student is", type(is_student))

print("Weight:", weight)
print("Data Type of Weight is", type(weight))

print("\n After Typecasting ...")
age = str(age)
print(age)
print("Data type of Age is", type(age))

weight = int(weight)
print(weight)
print("Data Type of Weight is", type(weight))
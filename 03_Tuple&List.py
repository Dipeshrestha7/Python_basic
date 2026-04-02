#List

marks = [50,60.5,88.5,91]
print(marks)
print(type(marks))
print(len(marks))
print(marks[0])

student = ["Dipesh", 85, "Gorkha"]
print(student)

student[0] ="Alina"

print(student) 

print(student[1])

student[2] = " Shrestha"
print(student) 

student[1]= "Maa"

print(student)

List = ["c","d","f","a"]
List.append("z")
print(List)
print(List.sort(reverse=True))
print(List)
print(List.sort())
print(List)

print(List.insert(1,"y"))
print(List)

#Tuples
Tuples = (1,2,5,2,4)
print(type(Tuples))
print(Tuples[1:3])

print(Tuples.index(2))
print(Tuples.count(2))

#Practice1
movies = []
# movies.append(input("Enter the first movie name : "))
# movies.append(input("Enter the second movie name : "))
# movies.append(input("Enter the third movie name : "))
# print(movies)

#Practice1
listNum1 = [1,2,1]
listNum2 = [1,2,3]


listNum1_copy = listNum1.copy()
listNum1_copy.reverse()

if(listNum1 == listNum1_copy):
    print("It is palindrone")
else:
    print("Not a palindrone")

listNum2_copy = listNum2.copy()
listNum2_copy.reverse()

if(listNum2 == listNum2_copy):
    print(" It is palindrone")
else:
    print("Not a palindrone")

#practice 3:
grade = ["c","D","A","A","B","B","A"]

print(grade.count("A"))

grade.sort()
print(grade)


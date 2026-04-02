name = " Dipesh"
age = -24
price = 25.55

print("my name is:" , name)
print("my age is:" , age)
print("my price is:" , price)

print(type(name))
print(type(age))
print(type(price))

old = False
print(type(old))


#Operators

a = 5
b= 10 

#arithmetic operators

print(a+ b)
print(a- b)
print(a* b)
print(a/ b)
print(a% b)

#relational operator
print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)

#assignment operator
num = 10
num += 10
num -= 10
num *= 10
num /= 10
num %= 10
num **= 10

print(num)


#logical operator

print(not False)
print(not True)

a= 50
b= 30
print( not (a> b))

val1 = True
val2 = True

print("and operator", val1 and val2)

#type conversion
a = "2"
b = 4.25
sum = float(a) + b #2.0 + 4.25
print(sum)

#Input

a = int(input('Enter your first number :'))
b = int(input('Enter your second number :'))

sum = a+ b
print(sum)

side = int(input("Enterr the side of square :"))
side **= 2

print(side)
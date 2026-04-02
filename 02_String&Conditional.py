str1 = "Dipesh Shrestha \nI'm 24 years old"

print(str1)

# concat
str2 = "Dipesh"
str3 = "Shrestha"

total = str2 + str3
totalLen = len(total)
print(totalLen)

length = len(str2)
print(length)

#Indexing
str4 = "Dipesh"
print(str4[0]) 

#Slicing
str = "dipesh Shrestha"

print(str[2:4]) #[starting index : ending index]
print(str[:4]) #[0: 4]
print(str[4:]) #[4: end or len(str)]

print(str[-15:-9])

print(str.endswith("tha"))

print(str.capitalize())

print(str.replace("dipesh", "alina"))

print(str.find("a"))

inputName= input("Enter the First Name:")
length = len(inputName)
print(length)

nameString = "seui$dhv$krfm$"

print(nameString.count("$"))


#Conditional
#eg: 1
a = 5
b= 4

if(a>b):
    print("correct")
else:
    print("incorrect")

#eg: 2
first = input('Enter first number')
second = input('Enter second number')
third = input('Enter third number')

if(first > second  and first >third ):
    print(first, " number is greater than", second ,"and", third)
    
elif(second > first and second > third):
    print(second, " number is greater than", first, "and", third)

else:
    print(third, " number is greater than", first, "and", second )


#eg: 3
number1 = 8

if(number1%7 == 0):
    print(number1, " is multipe of 7")

else:
    print(number1, " is not multiple of 7")
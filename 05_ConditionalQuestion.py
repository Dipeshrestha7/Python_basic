#Q1. Age Group Categorization
# Classify a person's age group: Child (<13), Teenager (13-19) , Adult (20-59), Senior (60+):

# age = int(input("Enter the age :"))

# if (age < 13):
#     print("This", age, "group is Child.")
# elif(age < 20 ):
#     print("This", age, "group is Teenager.")
# elif(age < 60):
#     print("This", age, "group is Adult.")
# elif(age > 59):
#     print("This", age," group is Senior")
# else:
#     print("Please inter the valid age.")

#Q2. Movie Ticket Pricing
#Movie tickets are priced based on age: $12 for adults( 18 and over), $8 for children . Everyone gets a $2 disount on Wendesday.

# age = int(input('Enter the age : '))
# day = input("Enter the day : ")
# price = 12 if age >= 18 else 8 

# if day == "Wednesday":
#     price -= 2
#     print(" The price of ticket is :", price)
# else:
#     print(" The price of ticket is :", price)

#Q3. COffee Customization
# Customize a coffee order:"Small", "Medium", or "Large" with on option for "Extra shot" of espresso.

order_size = "Medium"
extra_shot = True

if extra_shot:
    coffee = order_size + " coffee with an extra shot of espresso."
else:
    coffee = order_size + " coffee without an extra shot of espresso."
print(coffee)   
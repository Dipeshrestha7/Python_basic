numbers = [1,2,3,4,5,6,7,8,9,10]
even_numbers = []
sum_even = 0

for num in numbers:
    if num % 2 == 0:
        even_numbers.append(num)
        sum_even += num
print("Even numbers in the list are : ", even_numbers)
print("Sum of even numbers is : ", sum_even)
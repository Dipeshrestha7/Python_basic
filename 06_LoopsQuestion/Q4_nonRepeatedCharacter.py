myString = "teeteracdacd"

for char in myString:
    print(char)
    if myString.count(char) == 1:
        print("The non-repeated character is :", char)
        # break
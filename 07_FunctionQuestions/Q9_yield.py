def even_generator(limit):
    for i in range(2, limit +1, 2):
        yield i              #yield = return + pause the function and resume from there when next() is called

for num in even_generator(10):
    print(num)
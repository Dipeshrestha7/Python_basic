def print_kwargs(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")



print_kwargs(name = "Dipesh")
print_kwargs(name = "Dipesh", age = 24)
print_kwargs(name = "Dipesh", age = 24, city = "Gorkha")


def is_even(num):
    return num % 2 == 0

def find_even_num(num_list):
    return [i for i in num_list if is_even(i)]

def moneky():
    print("Monkey likes bananas")

print(find_even_num([1, 3, 6, 4, 14, 21, 9, 8, 10])) # [6, 4, 14, 8, 10]
moneky()
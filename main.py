def is_power_of_8(n):
    if n<1 :
        return False

    while n % 8 == 0:
        n //= 8

    return n == 1


test_numbers = [1,8,64,512,4096, 10,27,100,32, 256]

for num in test_numbers:
    result = is_power_of_8(num)
    print(f"{num} is a power of 8: {result}")


print("\nInteractive Mode" )
user_input = input("Enter a number to check: ")
try:
    number = int(user_input)
    if is_power_of_8(number):
        print(f"{number} is a power of 8!")
    else:
        print(f"{number} is NOT a power of 8.")
except ValueError:
    print("Please enter a valid integer.")
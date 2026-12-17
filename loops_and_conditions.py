"""Practice with if/else and loops."""

number = 17

if number % 2 == 0:
    print(number, "is even")
else:
    print(number, "is odd")

print("Numbers from 1 to 5:")
for value in range(1, 6):
    print(value)

print("Countdown:")
count = 3
while count > 0:
    print(count)
    count -= 1

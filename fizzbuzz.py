# FizzBuzz — my first finished Python program
# Written Dec 1-2, 2026, for my boss at Lee Spring,
# who asked me to show what I learned in my Noble Desktop classes.
# AI only asked questions; I typed every line myself.
# I found and fixed two bugs myself: the 15 trap (both-check must come
# first, because the first yes wins) and a TypeError from putting the
# whole range into n instead of one number.
# My boss's verdict after seeing it: "great."

for n in range(1, 101):
    if n % 3 == 0 and n % 5 == 0:
        print("FizzBuzz")
    elif n % 3 == 0:
        print("Fizz")
    elif n % 5 == 0:
        print("Buzz")
    else:
        print(n)

import random
user = input("Please type if you want "
             "head or tail: ")
x = random.randint(1,2)
print(x)
if user == "head" and x == 1:
    print("Wow head! You won")
elif user == "tail" and x == 2:
        print("Wow tail! You won")
else:
    print("You lost")

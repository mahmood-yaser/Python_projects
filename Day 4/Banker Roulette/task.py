import random
friends = ["Alice", "Bob", "Charlie", "David", "Emanuel", "Nasir"]
x = len(friends)
l = x-1
a = random.randint(0, l)
b = friends[a]
#option1
print(b)
#option2
print(random.choice(friends))

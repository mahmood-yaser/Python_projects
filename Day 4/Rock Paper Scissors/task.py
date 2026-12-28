import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
jo = [rock, paper, scissors]
sam = [rock, paper, scissors]
z = len(jo)
l = z-1
a = random.randint(0, l)
b = random.randint(0, l)


g = print(sam[b])
print(f'Sam')

h = print(jo[a])
print(f'Jo')


if jo[a] == rock and sam[b] == scissors:
    print("Jo wins!")
if jo [a] == scissors and sam [b] == rock:
    print("Sam wins!")
if jo [a] == rock and sam [b] == paper:
    print("Sam wins!")
if jo [a] == paper and sam [b] == rock:
    print("Jo wins!")
if jo [a] == scissors and sam [b] == paper:
    print("Jo wins!")
if jo [a] == paper and sam [b] == scissors:
    print("Sam wins!")
if jo [a] == scissors and sam[b] == scissors:
    print("Tie, do again!")
if jo [a] == rock and sam [b] == rock:
    print("Tie, do again!")
if jo [a] == paper and sam [b] == paper:
    print("Tie, do again!")



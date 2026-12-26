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
person_1 = [rock, paper, scissors]
person_2 = [rock, paper, scissors]
z = len(person_1)
l = z-1
a = random.randint(0, l)
b = random.randint(0, l)
print(person_1[a])
print(person_2[b])
if person_1[a] == rock and person_2[b] == scissors:
    print("Rock wins!")
if person_1[a] == scissors and person_2[b] == rock:
    print("Rock wins!")
if person_1[a] == rock and person_2[b] == paper:
    print("Paper wins!")
if person_1[a] == paper and person_2[b] == rock:
    print("Paper wins!")
if person_1[a] == scissors and person_2[b] == paper:
    print("Scissors wins!")
if person_1[a] == paper and person_2[b] == scissors:
    print("Scissors wins!")
if person_1[a] == scissors and person_2[b] == scissors:
    print("Tie, do again!")
if person_1[a] == rock and person_2[b] == rock:
    print("Tie, do again!")
if person_1[a] == paper and person_2[b] == paper:
    print("Tie, do again!")
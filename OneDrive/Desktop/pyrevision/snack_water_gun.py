import random
computer = random.randint(1,3)

user = int(input("""Enter Your Choice: 
         1. Snake
         2. Water
         3. Gun: """))

if user == computer:
    print("It's Draw")

elif(user == 1 and computer == 2) or\
    (user == 2 and computer == 3) or\
    (user ==3 and computer == 1):
    print("You Win")

else:
    print("Computer Win")

import random

play = "yes"
while(play == "yes"):
    print("1.easy(1-10)\n2.medium(1-50)\n3.hard(1-100)\n")
    choice = int(input("choose difficulty:"))

    if choice == 1:
        secret_number = random.randint(1,10)
        max_range = 10
        max_attempt = 7

    elif choice == 2:    
        secret_numbe = random.randint(1,50)
        max_range = 50
        max_attempt = 5

    elif choice == 3:
        secret_number = random.randint(1,100)
        max_range = 100
        max_attempt = 3

    else:
        print("enter input as 1,2 or 3")
        exit()

    guess = 0
    attempt = 0
    while(secret_number != guess and attempt < max_attempt):
        guess = int(input(f"guess the number between 1 to {max_range} in {max_attempt} attempts:"))
        attempt+=1
        print(f"you have {max_attempt-attempt} attempt left")

        if secret_number == guess:
            print("you win!")
            print(f"total attempts {attempt}")

        elif guess < secret_number:
            print("too low!")

        else:
            print("too high!")

    if guess != secret_number:
        print("you lose!")
        print(f"secret_number was {secret_number}")
    play = input("want to play(yes or no):").lower()

else:
    print("Thank you!")
import random

random_number = random.randint(1,100)
print(random_number)


def check_lives(lives):
    lives -=1
    if(lives==0):
            print("You ran out of lives ")
    else:
            print(f"remanining lives. {lives}")
    return lives

def difficulty_level(level):
    # level = int(input("enter a dificulty level for Easy choose 1 and for hard choose 2"))
    match level:
        case '1':
            return 10
        case '2':
           return 5   
        case _:
            print("invalid choice defaulting to easy")
            return 5
level = input("enter a dificulty level for Easy choose 1 and for hard choose 2")
lives = difficulty_level(level)
while True:
    try:
        guess = int(input("Enter your guess. "))
    except:
        # print("Enter a valid number")    
        continue
    
    if 1<=guess<=100:
        if guess<random_number:
            print("the number is larger")
            lives = check_lives(lives)
        elif guess>random_number:
            print("The number is smaller")
            lives = check_lives(lives)
        elif guess == random_number:
            print("You guessed correctly")
            break
        if lives == 0:
            break
    else:
        print("Enter a valid number between 1 to 100")
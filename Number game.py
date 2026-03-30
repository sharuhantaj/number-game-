import random
print( "Let's play a game")
print( "guess the number between 1-100")
secret_number= random.randint(1,100)
for i in range (7):
    try:
        user_input=int(input("enter your guess:"))
        if  user_input < 1 or  user_input>100:
            print("oops! not in the range...")
        elif user_input <secret_number:
            print ("guessed value is lesser than the secret number")
        elif  user_input >secret_number:
            print("guessed value is higher than the secret number")
        else:
            print("congrats!! you found the number...")
            break
    except ValueError:
        print("please give numbers...")
            
if secret_number== user_input :
    print(f"you have guessed the value {secret_number} in {i} tries ")
else:
    print("your trails are over try again!")

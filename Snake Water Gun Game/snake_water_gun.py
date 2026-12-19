from random import randint

print("LETS SEE HOW GOOD YOU ARE IN SNAKE WATER AND GUN\nYou have 5 chances to win this game your opponent is the computer")
Game = {1: "Snake", 2: "Water", 3: "Gun"}
print(Game)

user_score = 0
computer_score = 0

try:
    for i in range(1, 6):
        try:
            user = int(input("Enter your choice :"))
        except ValueError:
            print("Numbers only (1, 2, or 3).")
            continue

        if user not in Game:
            print("You have entered wrong choice")
            continue

        computer_move = randint(1, 3)
        print(f"your choice {Game[user]} and computer chooses {Game[computer_move]}")

        if user == computer_move:
            print("you and computer chooses the same sign")
        elif (user == 1 and computer_move == 2) or (user == 2 and computer_move == 3) or (user == 3 and computer_move == 1):
            print("You win")
            user_score += 1
        else:
            print("Computer win!")
            computer_score += 1
except KeyboardInterrupt:
    print("\nGame stopped.")

print(f"\nFinal Score -> You: {user_score} | Computer: {computer_score}")
if user_score > computer_score:
    print("Winner: You!")
elif computer_score > user_score:
    print("Winner: Computer!")
else:
    print("Result: It's a tie!")
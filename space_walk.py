import random 
def print_divider():
    print("-" * 115)
def spacewalk_game():
    lives = 3
    score = 0
    danger_count = 0
    safe_count = 0
    while lives > 0 and score < 5:
        danger_or_safe = input(" (a) Would like to go on a space walk? (b) Or be lame and look from the window? Please respond with 'a' or 'b'.")
        danger_or_safe = danger_or_safe.lower()
        safe = "b"
        danger = "a"
        if danger_or_safe == safe:
            score = score + 1
            safe_count = safe_count + 1
            print("You are saved, make another decision. " + "Points: " + str(score) + ", Lives = " + str(lives))
            print_divider()
        elif danger_or_safe == danger:
            danger_count = danger_count + 1
            print("Starting Risky spacewalk...")
            for i in range(3, 0, -1):
                print(i)
            outcome = random.choice(["Safe", "Hurt"])
            print(outcome)
            if outcome == "Safe":
                score = score + 1
                print("You survived. Points:", str(score), "Lives:", str(lives))
                print_divider()
            elif outcome == "Hurt":
                lives = lives - 1
                print("You've made a foolish decision, please keep making them. " + "Points = " + str(score) + ", Lives = " + str(lives))
                print_divider()
        else:
            print("That is not a valid choice, please type 'a' or 'b'.")
            print_divider()
    if lives == 0:
        print("Game over, you are out of lives. You chose safe", str(safe_count), "times. You chose the risky one", str(danger_count), "times. GG")
    elif score == 5:
        print("You have won the game!! You chose safe", str(safe_count), "times. You chose the risky one", str(danger_count), "times. GG")
while True:
    print("What would you like to do?")
    print("1. Add supply")
    print("2. View supplies")
    print("3. Update supplies")
    print("4. Play Space Walk game")
    print("5. Quit")
    
    user_input = input("Enter a number: ")
    if not user_input.isdigit():
        print("Invalid, please try again")
        continue
    choice = int(user_input)
    if choice == 1:
        print("Supply Added") # choice 1-3 are filler for now, will update function later. 
        print_divider()
    elif choice == 2:
        print("Viewing Supplies")
        print_divider()
    elif choice == 3:
        print("Supplies have been updated")
        print_divider()
    elif choice == 4:
        print_divider()
        print("Playing Space Walk")
        spacewalk_game()
    elif choice == 5:
        print("I hope you enjoyed! Follow for updates & future games")
        break
    else:
        print("Invalid selection, please try again.")
        print_divider()

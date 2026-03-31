import random
print("🎲 Welcome to Dice Game: Player vs Computer 🎲")
player_score = 0
computer_score = 0
rounds = 5
for i in range(1, rounds + 1):
    input(f"\nPress Enter to roll the dice (Round {i})...")
    player_roll = random.randint(1, 6)
    computer_roll = random.randint(1, 6)
    print(f"You rolled: {player_roll}")
    print(f"Computer rolled: {computer_roll}")
    if player_roll > computer_roll:
        print("You win this round!")
        player_score += 1
    elif computer_roll > player_roll:
        print("Computer wins this round!")
        computer_score += 1
    else:
        print("It's a draw!")
print("\n🎯 Final Results 🎯")
print(f"Your Score: {player_score}")
print(f"Computer Score: {computer_score}")
if player_score > computer_score:
    print("🏆 You are the overall winner!")
elif computer_score > player_score:
    print("💻 Computer is the overall winner!")
else:
    print("🤝 It's a tie!")

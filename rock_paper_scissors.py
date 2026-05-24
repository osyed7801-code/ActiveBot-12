import random

def get_computer_choice():
    """Computer randomly selects rock, paper, or scissors"""
    choices = ['rock', 'paper', 'scissors']
    return random.choice(choices)

def get_player_choice():
    """Get valid player input"""
    while True:
        choice = input("\nEnter your choice (rock/paper/scissors): ").lower().strip()
        if choice in ['rock', 'paper', 'scissors']:
            return choice
        else:
            print("Invalid choice! Please enter 'rock', 'paper', or 'scissors'.")

def determine_winner(player, computer):
    """Determine who wins the round"""
    if player == computer:
        return "tie"
    
    # Player wins scenarios
    winning_combinations = {
        'rock': 'scissors',      # Rock beats scissors
        'paper': 'rock',         # Paper beats rock
        'scissors': 'paper'      # Scissors beats paper
    }
    
    if winning_combinations[player] == computer:
        return "player"
    else:
        return "computer"

def display_round_result(player, computer, result):
    """Display the result of a round"""
    print(f"\n--- Round Result ---")
    print(f"You chose: {player}")
    print(f"Computer chose: {computer}")
    
    if result == "tie":
        print("It's a tie!")
    elif result == "player":
        print("🎉 You win this round!")
    else:
        print("💻 Computer wins this round!")

def play_game():
    """Main game loop"""
    print("=" * 50)
    print("Welcome to Rock Paper Scissors!")
    print("=" * 50)
    
    player_score = 0
    computer_score = 0
    
    while True:
        player_choice = get_player_choice()
        computer_choice = get_computer_choice()
        
        result = determine_winner(player_choice, computer_choice)
        display_round_result(player_choice, computer_choice, result)
        
        # Update scores
        if result == "player":
            player_score += 1
        elif result == "computer":
            computer_score += 1
        
        # Display current score
        print(f"\n📊 Score - You: {player_score} | Computer: {computer_score}")
        
        # Ask to play again
        play_again = input("\nPlay another round? (yes/no): ").lower().strip()
        if play_again != 'yes' and play_again != 'y':
            break
    
    # Display final score
    print("\n" + "=" * 50)
    print("Game Over!")
    print(f"Final Score - You: {player_score} | Computer: {computer_score}")
    
    if player_score > computer_score:
        print("🏆 Congratulations! You won the game!")
    elif computer_score > player_score:
        print("💻 The computer won the game!")
    else:
        print("🤝 It's a tie!")
    print("=" * 50)

if __name__ == "__main__":
    play_game()

import random

def get_computer_choice():
    """Returns a random choice: rock, paper, or scissors"""
    choices = ["rock", "paper", "scissors"]
    return random.choice(choices)

def determine_winner(player_choice, computer_choice):
    """
    Determines the winner of a round.
    Returns: 'player', 'computer', or 'tie'
    """
    if player_choice == computer_choice:
        return 'tie'
    
    # Player wins
    if (player_choice == "rock" and computer_choice == "scissors") or \
       (player_choice == "paper" and computer_choice == "rock") or \
       (player_choice == "scissors" and computer_choice == "paper"):
        return 'player'
    
    # Computer wins
    return 'computer'
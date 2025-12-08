from tkinter import Label, Button
from tkinter.font import Font
import tkinter as tk

class GameGUI:
    def __init__(self, master):
        self.master = master
        master.title("Rock Paper Scissors Game")
        master.geometry("400x500")

        self.player_score = 0
        self.computer_score = 0
        self.ties = 0

        # Title
        title_font = Font(family="Arial", size=24, weight="bold")
        self.title_label = Label(master, text="Rock Paper Scissors", font=title_font, fg="blue")
        self.title_label.pack(pady=10)

        # Player vs Computer display
        vs_frame = tk.Frame(master)
        vs_frame.pack(pady=10)
        
        Label(vs_frame, text="Player", font=("Arial", 12, "bold")).pack(side="left", padx=40)
        Label(vs_frame, text="vs", font=("Arial", 12, "bold")).pack(side="left", padx=20)
        Label(vs_frame, text="Computer", font=("Arial", 12, "bold")).pack(side="left", padx=40)

        # Result display box
        self.result_label = Label(master, text="", font=("Arial", 11), 
                                 relief="solid", borderwidth=2, height=3, wraplength=350)
        self.result_label.pack(pady=15, padx=20, fill="both")

        # Button frame
        button_frame = tk.Frame(master)
        button_frame.pack(pady=15)

        self.rock_button = Button(button_frame, text="Rock", command=lambda: self.play("rock"), 
                                 font=("Arial", 10), width=8)
        self.rock_button.pack(side="left", padx=5)

        self.paper_button = Button(button_frame, text="Paper", command=lambda: self.play("paper"),
                                  font=("Arial", 10), width=8)
        self.paper_button.pack(side="left", padx=5)

        self.scissors_button = Button(button_frame, text="Scissors", command=lambda: self.play("scissors"),
                                     font=("Arial", 10), width=8)
        self.scissors_button.pack(side="left", padx=5)

        # Scoreboard
        self.score_label = Label(master, text=self._format_score(), font=("Arial", 10),
                                relief="solid", borderwidth=1, padx=10, pady=5)
        self.score_label.pack(pady=10, fill="x", padx=20)

        # Reset button
        self.reset_button = Button(master, text="Reset Game", command=self.reset_game,
                                  font=("Arial", 10), fg="white", bg="red")
        self.reset_button.pack(pady=10)

    def _format_score(self):
        return f"Wins: {self.player_score}  |  Losses: {self.computer_score}  |  Ties: {self.ties}"

    def play(self, player_choice):
        from .game_logic import get_computer_choice, determine_winner

        computer_choice = get_computer_choice()
        
        winner = determine_winner(player_choice, computer_choice)
        if winner == 'player':
            self.player_score += 1
            result_text = f"You win!\nYou chose {player_choice}, Computer chose {computer_choice}"
        elif winner == 'computer':
            self.computer_score += 1
            result_text = f"Computer wins!\nYou chose {player_choice}, Computer chose {computer_choice}"
        else:
            self.ties += 1
            result_text = f"It's a tie!\nBoth chose {player_choice}"

        self.result_label.config(text=result_text)
        self.score_label.config(text=self._format_score())

    def reset_game(self):
        self.player_score = 0
        self.computer_score = 0
        self.ties = 0
        self.result_label.config(text="")
        self.score_label.config(text=self._format_score())
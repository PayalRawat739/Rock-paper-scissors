import random
import tkinter as tk
from tkinter import messagebox

class RockPaperScissorsGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Rock Paper Scissors")
        self.root.geometry("500x400")
        self.root.configure(bg="#2c3e50")
        
        # Game variables
        self.player_score = 0
        self.computer_score = 0
        self.choices = ["Rock", "Paper", "Scissors"]
        
        # Title
        title = tk.Label(
            self.root,
            text="Rock Paper Scissors",
            font=("Helvetica", 24, "bold"),
            bg="#2c3e50",
            fg="#ecf0f1"
        )
        title.pack(pady=20)
        
        # Score display
        self.score_label = tk.Label(
            self.root,
            text=f"You: {self.player_score}  |  Computer: {self.computer_score}",
            font=("Helvetica", 14),
            bg="#2c3e50",
            fg="#f39c12"
        )
        self.score_label.pack(pady=10)
        
        # Result display
        self.result_label = tk.Label(
            self.root,
            text="",
            font=("Helvetica", 12),
            bg="#2c3e50",
            fg="#2ecc71"
        )
        self.result_label.pack(pady=10)
        
        # Button frame
        button_frame = tk.Frame(self.root, bg="#2c3e50")
        button_frame.pack(pady=20)
        
        # Choice buttons
        rock_btn = tk.Button(
            button_frame,
            text="Rock",
            font=("Helvetica", 12, "bold"),
            bg="#e74c3c",
            fg="white",
            width=10,
            command=lambda: self.play("Rock")
        )
        rock_btn.pack(side=tk.LEFT, padx=10)
        
        paper_btn = tk.Button(
            button_frame,
            text="Paper",
            font=("Helvetica", 12, "bold"),
            bg="#3498db",
            fg="white",
            width=10,
            command=lambda: self.play("Paper")
        )
        paper_btn.pack(side=tk.LEFT, padx=10)
        
        scissors_btn = tk.Button(
            button_frame,
            text="Scissors",
            font=("Helvetica", 12, "bold"),
            bg="#9b59b6",
            fg="white",
            width=10,
            command=lambda: self.play("Scissors")
        )
        scissors_btn.pack(side=tk.LEFT, padx=10)
        
        # Details frame
        details_frame = tk.Frame(self.root, bg="#34495e")
        details_frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)
        
        self.details_label = tk.Label(
            details_frame,
            text="",
            font=("Helvetica", 11),
            bg="#34495e",
            fg="#ecf0f1",
            justify=tk.LEFT
        )
        self.details_label.pack(pady=10)
        
        # Reset button
        reset_btn = tk.Button(
            self.root,
            text="Reset Game",
            font=("Helvetica", 10),
            bg="#95a5a6",
            fg="white",
            command=self.reset_game
        )
        reset_btn.pack(pady=10)
    
    def play(self, player_choice):
        computer_choice = random.choice(self.choices)
        
        # Determine winner
        if player_choice == computer_choice:
            result = "It's a Tie!"
            result_color = "#f39c12"
        elif self.win(player_choice, computer_choice):
            result = "You Win!"
            result_color = "#2ecc71"
            self.player_score += 1
        else:
            result = "Computer Wins!"
            result_color = "#e74c3c"
            self.computer_score += 1
        
        # Update result label color
        self.result_label.config(fg=result_color)
        self.result_label.config(text=result)
        
        # Update score
        self.score_label.config(
            text=f"You: {self.player_score}  |  Computer: {self.computer_score}"
        )
        
        # Show details
        details_text = f"Your choice: {player_choice}\nComputer's choice: {computer_choice}"
        self.details_label.config(text=details_text)
    
    def win(self, player, computer):
        # Rock beats Scissors, Scissors beats Paper, Paper beats Rock
        if player == "Rock" and computer == "Scissors":
            return True
        if player == "Scissors" and computer == "Paper":
            return True
        if player == "Paper" and computer == "Rock":
            return True
        return False
    
    def reset_game(self):
        self.player_score = 0
        self.computer_score = 0
        self.result_label.config(text="")
        self.details_label.config(text="")
        self.score_label.config(
            text=f"You: {self.player_score}  |  Computer: {self.computer_score}"
        )

if __name__ == "__main__":
    root = tk.Tk()
    game = RockPaperScissorsGame(root)
    root.mainloop()

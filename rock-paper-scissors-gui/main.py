import tkinter as tk
from src.gui import GameGUI

def main():
    root = tk.Tk()
    root.title("Rock Paper Scissors")
    game_gui = GameGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
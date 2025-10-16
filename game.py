# game.py
import random
import bisect
import sys

class WordleGame:
    def __init__(self, words_file="words.txt"):
        self.words = self._load_words(words_file)
        self.reset()

    def _load_words(self, filename):
        try:
            with open(filename, "r") as f:
                return sorted([line.strip().lower() for line in f if len(line.strip()) == 5])
        except FileNotFoundError:
            print(f"Error: The file '{filename}' was not found.")
            sys.exit()

    def reset(self):
        self.solution = random.choice(self.words)
        self.guesses = [""] * 6
        self.current_guess_row = 0
        self.current_guess_str = ""
        self.game_over = False
        self.feedback = ""

    def add_char_to_guess(self, char):
        if len(self.current_guess_str) < 5 and not self.game_over:
            self.current_guess_str += char
            self.feedback = ""

    def remove_char_from_guess(self):
        if not self.game_over:
            self.current_guess_str = self.current_guess_str[:-1]
            self.feedback = ""
    
    def is_valid_guess(self, guess):
        index = bisect.bisect_left(self.words, guess)
        return index < len(self.words) and self.words[index] == guess

    def submit_guess(self):
        if self.game_over:
            return

        if len(self.current_guess_str) < 5:
            self.feedback = "Not enough letters"
            return

        if not self.is_valid_guess(self.current_guess_str):
            self.feedback = "Not in word list"
            return

        self.guesses[self.current_guess_row] = self.current_guess_str
        
        if self.current_guess_str == self.solution:
            self.feedback = "You won! Press Enter to play again."
            self.game_over = True
        elif self.current_guess_row == 5:
            self.feedback = f"The word was: {self.solution.upper()}"
            self.game_over = True
        
        self.current_guess_row += 1
        self.current_guess_str = ""
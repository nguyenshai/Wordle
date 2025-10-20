# game.py
import random
import bisect
import sys

class WordleGame:
    def __init__(self, word_list_path="words.txt"):
        self.words = self._load_words(word_list_path)
        self.reset()

    def _load_words(self, filename):
        try:
            with open(filename, "r") as f:
                # Chỉ lấy các từ dài 5 ký tự và chuyển thành chữ thường
                return sorted([line.strip().lower() for line in f if len(line.strip()) == 5])
        except FileNotFoundError:
            print(f"Lỗi: Không tìm thấy tệp '{filename}'.")
            sys.exit()

    def reset(self):
        self.solution = random.choice(self.words)
        self.guesses = [""] * 6  # Lưu trữ các lần đoán đã nộp
        self.guess_num = 0       # Số thứ tự của lần đoán hiện tại (0-5)
        self.current_guess = ""  # Chuỗi ký tự của lần đoán hiện tại
        self.game_over = False
        self.feedback = ""

    def add_char(self, char):
        if len(self.current_guess) < 5 and not self.game_over:
            self.current_guess += char
            self.feedback = ""

    def remove_char(self):
        if not self.game_over and self.current_guess:
            self.current_guess = self.current_guess[:-1]
            self.feedback = ""
    
    def is_valid_word(self, word):
        # Sử dụng tìm kiếm nhị phân để kiểm tra từ có hợp lệ không
        index = bisect.bisect_left(self.words, word)
        return index < len(self.words) and self.words[index] == word

    def submit_guess(self):
        if self.game_over:
            return

        if len(self.current_guess) < 5:
            self.feedback = "Not enough letters"
            return

        if not self.is_valid_word(self.current_guess):
            self.feedback = "Not in word list"
            return

        self.guesses[self.guess_num] = self.current_guess
        
        if self.current_guess == self.solution:
            self.feedback = "You won!"
            self.game_over = True
        elif self.guess_num == 5: # Đã hết 6 lượt đoán (index 5)
            self.feedback = f"The word was: {self.solution.upper()}"
            self.game_over = True
        
        self.guess_num += 1
        self.current_guess = ""
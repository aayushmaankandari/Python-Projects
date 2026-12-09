import random
import time
import tkinter as tk

OPERATORS = ["+", "-", "*"]
MIN_OPERAND = 3
MAX_OPERAND = 25
TOTAL_PROBLEMS = 10

class MathQuiz:
    def __init__(self, root):
        self.root = root
        self.root.title("Math Quiz")
        self.root.geometry("360x230")

        self.problem_number = 0
        self.wrong = 0
        self.start_time = None

        self.title_label = tk.Label(root, text="Math Quiz", font=("Arial", 18))
        self.title_label.pack(pady=10)

        self.problem_label = tk.Label(root, text="Press Start to begin", font=("Arial", 16))
        self.problem_label.pack(pady=8)

        self.answer_entry = tk.Entry(root, font=("Arial", 14), justify="center")
        self.answer_entry.pack(pady=5)
        self.answer_entry.bind("<Return>", lambda event: self.check_answer())

        self.status_label = tk.Label(root, text="")
        self.status_label.pack(pady=5)

        self.submit_button = tk.Button(root, text="Start", command=self.start_quiz)
        self.submit_button.pack(pady=5)

    def start_quiz(self):
        self.problem_number = 0
        self.wrong = 0
        self.start_time = time.time()
        self.submit_button.config(text="Submit", command=self.check_answer)
        self.next_problem()

    def next_problem(self):
        if self.problem_number >= TOTAL_PROBLEMS:
            elapsed = time.time() - self.start_time
            self.problem_label.config(text=f"Finished! Time: {elapsed:.1f} seconds")
            self.answer_entry.delete(0, tk.END)
            self.answer_entry.config(state="disabled")
            self.submit_button.config(text="Play Again", command=self.restart_quiz)
            self.status_label.config(text=f"Incorrect attempts: {self.wrong}")
            return

        left = random.randint(MIN_OPERAND, MAX_OPERAND)
        right = random.randint(MIN_OPERAND, MAX_OPERAND)
        self.operator = random.choice(OPERATORS)

        self.expression = f"{left} {self.operator} {right}"
        if self.operator == "+":
            self.answer = left + right
        elif self.operator == "-":
            self.answer = left - right
        else:
            self.answer = left * right

        self.problem_label.config(
            text=f"Problem {self.problem_number + 1}:  {self.expression} = ?"
        )
        self.answer_entry.config(state="normal")
        self.answer_entry.delete(0, tk.END)
        self.answer_entry.focus()

    def check_answer(self):
        try:
            guess = int(self.answer_entry.get())
        except ValueError:
            self.status_label.config(text="Enter a whole number.")
            return

        if guess == self.answer:
            self.problem_number += 1
            self.status_label.config(text="Correct!")
            self.next_problem()
        else:
            self.wrong += 1
            self.status_label.config(text="Not quite. Try again!")

    def restart_quiz(self):
        self.answer_entry.config(state="normal")
        self.start_quiz()

root = tk.Tk()
quiz = MathQuiz(root)
root.mainloop()

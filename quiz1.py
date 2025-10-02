import tkinter as tk
from tkinter import messagebox
import random

# ------------------- QUESTIONS BANK -------------------
questions_bank = [
    {"q": "What is the smallest prime number?", "options": ["a) 0", "b) 1", "c) 2", "d) 3"], "ans": "c) 2"},
    {"q": "Which is the only even prime number?", "options": ["a) 2", "b) 4", "c) 6", "d) 8"], "ans": "a) 2"},
    {"q": "What is the HCF of 18 and 24?", "options": ["a) 6", "b) 12", "c) 18", "d) 24"], "ans": "a) 6"},
    {"q": "What is the LCM of 5 and 7?", "options": ["a) 35", "b) 57", "c) 12", "d) 70"], "ans": "a) 35"},
    {"q": "Which of these is a prime number?", "options": ["a) 21", "b) 33", "c) 37", "d) 39"], "ans": "c) 37"},
    {"q": "What is the HCF of 16 and 28?", "options": ["a) 2", "b) 4", "c) 8", "d) 16"], "ans": "b) 4"},
    {"q": "Which of these numbers is divisible by 9?", "options": ["a) 234", "b) 123", "c) 567", "d) 245"], "ans": "c) 567"},
    {"q": "Which number is divisible by 11?", "options": ["a) 1331", "b) 1234", "c) 567", "d) 202"], "ans": "a) 1331"},
    {"q": "LCM of 12 and 18 is?", "options": ["a) 36", "b) 54", "c) 24", "d) 72"], "ans": "a) 36"},
    {"q": "HCF of 45 and 60 is?", "options": ["a) 5", "b) 10", "c) 15", "d) 20"], "ans": "c) 15"},
    {"q": "A number divisible by both 2 and 3 is divisible by?", "options": ["a) 5", "b) 4", "c) 6", "d) 12"], "ans": "c) 6"},
    {"q": "Which of these is a composite number?", "options": ["a) 13", "b) 17", "c) 19", "d) 20"], "ans": "d) 20"},
    {"q": "What is the smallest composite number?", "options": ["a) 2", "b) 4", "c) 6", "d) 8"], "ans": "b) 4"},
    {"q": "The HCF of 20 and 28 is?", "options": ["a) 2", "b) 4", "c) 6", "d) 8"], "ans": "b) 4"},
    {"q": "Which number is divisible by both 2 and 5?", "options": ["a) 25", "b) 30", "c) 45", "d) 75"], "ans": "b) 30"},
    {"q": "What is the LCM of 9 and 12?", "options": ["a) 18", "b) 24", "c) 36", "d) 48"], "ans": "c) 36"},
    {"q": "The smallest prime number greater than 50 is?", "options": ["a) 51", "b) 53", "c) 55", "d) 57"], "ans": "b) 53"},
    {"q": "Which of these is divisible by 3?", "options": ["a) 124", "b) 225", "c) 402", "d) 511"], "ans": "b) 225"},
    {"q": "Which of these is divisible by 2, 3 and 5?", "options": ["a) 10", "b) 20", "c) 30", "d) 60"], "ans": "c) 30"},
    {"q": "The HCF of 9 and 28 is?", "options": ["a) 1", "b) 3", "c) 7", "d) 9"], "ans": "a) 1"},
    {"q": "The LCM of 14 and 21 is?", "options": ["a) 42", "b) 28", "c) 56", "d) 63"], "ans": "a) 42"},
    {"q": "Which of these is NOT a prime number?", "options": ["a) 11", "b) 17", "c) 19", "d) 21"], "ans": "d) 21"},
    {"q": "The HCF of 24, 36 and 60 is?", "options": ["a) 6", "b) 12", "c) 24", "d) 60"], "ans": "b) 12"},
    {"q": "The LCM of 8, 9 and 12 is?", "options": ["a) 72", "b) 90", "c) 108", "d) 120"], "ans": "a) 72"},
    {"q": "Which number is divisible by 4?", "options": ["a) 212", "b) 314", "c) 402", "d) 511"], "ans": "a) 212"},
    {"q": "Which number is divisible by 8?", "options": ["a) 124", "b) 216", "c) 402", "d) 511"], "ans": "b) 216"},
    {"q": "What is the LCM of 15 and 25?", "options": ["a) 50", "b) 75", "c) 100", "d) 150"], "ans": "b) 75"},
    {"q": "What is the HCF of 81 and 108?", "options": ["a) 9", "b) 18", "c) 27", "d) 36"], "ans": "c) 27"},
    {"q": "Which of these is divisible by 7?", "options": ["a) 210", "b) 211", "c) 212", "d) 213"], "ans": "a) 210"},
    {"q": "Which is the smallest 2-digit prime number?", "options": ["a) 10", "b) 11", "c) 13", "d) 17"], "ans": "b) 11"}
]

# pick 10 random questions
questions = random.sample(questions_bank, 10)

# ---------------- QUIZ APP ----------------
class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🌟 Young Talents Math Quiz 🌟")
        self.root.geometry("900x650")
        self.root.config(bg="#f7f5f0")

        self.score = 0
        self.q_index = 0
        self.wrong_answers = []

        # Canvas for background animations
        self.canvas = tk.Canvas(root, width=900, height=650, bg="#f7f5f0", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        # Title
        self.title_label = tk.Label(
            self.canvas, text="🌟 Welcome to Young Talents Math Quiz 🌟",
            font=("Comic Sans MS", 24, "bold"), bg="#f7f5f0", fg="#8338ec"
        )
        self.title_label.place(relx=0.5, rely=0.2, anchor="center")

        # Start button
        self.start_btn = tk.Button(
            self.canvas, text="▶ START QUIZ", font=("Comic Sans MS", 16, "bold"),
            bg="#ffd6a5", fg="black", width=18, height=2, command=self.start_quiz
        )
        self.start_btn.place(relx=0.5, rely=0.5, anchor="center")

        # Create animated numbers and symbols
        self.anim_objects = []
        for _ in range(40):
            x, y = random.randint(50, 850), random.randint(50, 600)
            char = str(random.randint(0, 9)) if random.random() < 0.7 else random.choice(["+", "-", "×", "÷", "%"])
            obj = self.canvas.create_text(x, y, text=char, font=("Arial", 24, "bold"),
                                          fill=random.choice(["#ff006e","#06d6a0","#ffd60a","#8338ec"]))
            dx, dy = random.choice([-2,2]), random.choice([-1,1])
            self.anim_objects.append([obj, dx, dy])
        self.animate_background()

    def animate_background(self):
        for i, (obj, dx, dy) in enumerate(self.anim_objects):
            x, y = self.canvas.coords(obj)
            if x + dx < 0 or x + dx > 900: dx *= -1
            if y + dy < 0 or y + dy > 650: dy *= -1
            self.canvas.move(obj, dx, dy)
            self.anim_objects[i][1], self.anim_objects[i][2] = dx, dy
        self.root.after(100, self.animate_background)

    def start_quiz(self):
        self.title_label.destroy()
        self.start_btn.destroy()
        self.show_question_ui()

    def show_question_ui(self):
        # Question
        self.question_label = tk.Label(self.canvas, text="", font=("Comic Sans MS", 18, "bold"),
                                       wraplength=800, bg="#f7f5f0", fg="#5a189a")
        self.question_label.place(relx=0.5, rely=0.2, anchor="center")

        # Option buttons
        self.buttons = []
        colors = ["#ffadad", "#ffd6a5", "#fdffb6", "#caffbf"]
        for i in range(4):
            btn = tk.Button(self.canvas, text="", font=("Comic Sans MS", 14),
                            width=25, height=2, bg=colors[i],
                            command=lambda i=i: self.check_answer(i))
            btn.place(relx=0.5, rely=0.35+0.1*i, anchor="center")
            self.buttons.append(btn)

        # Feedback
        self.feedback_label = tk.Label(self.canvas, text="", font=("Comic Sans MS", 14, "bold"), bg="#f7f5f0")
        self.feedback_label.place(relx=0.5, rely=0.75, anchor="center")

        # Score
        self.score_label = tk.Label(self.canvas, text="Score: 0", font=("Comic Sans MS", 14, "bold"),
                                    bg="#f7f5f0", fg="#d00000")
        self.score_label.place(relx=0.5, rely=0.85, anchor="center")

        self.load_question()

    def load_question(self):
        if self.q_index < len(questions):
            q = questions[self.q_index]
            self.question_label.config(text=f"Q{self.q_index+1}. {q['q']}")
            opts = q["options"][:]
            random.shuffle(opts)
            for i in range(4):
                self.buttons[i].config(text=opts[i])
            self.feedback_label.config(text="")
        else:
            self.show_result()

    def show_happy_emoji(self, x, y):
        emoji = self.canvas.create_text(x, y, text="😊", font=("Arial", 32, "bold"))
        for size in range(32, 48, 2):
            self.canvas.itemconfig(emoji, font=("Arial", size, "bold"))
            self.root.update()
            self.root.after(20)
        self.root.after(800, lambda: self.canvas.delete(emoji))

    def check_answer(self, i):
        chosen = self.buttons[i].cget("text")
        correct = questions[self.q_index]["ans"]
        if chosen == correct:
            self.score += 1
            self.score_label.config(text=f"Score: {self.score}")
            self.feedback_label.config(text="✅ Correct!", fg="green")
            # Emoji near clicked button
            bx = self.buttons[i].winfo_x() + self.buttons[i].winfo_width()//2
            by = self.buttons[i].winfo_y() - 20
            self.show_happy_emoji(bx, by)
        else:
            self.feedback_label.config(text=f"❌ Wrong! Correct answer: {correct}", fg="red")
            self.wrong_answers.append(f"Q{self.q_index+1}: {questions[self.q_index]['q']}\nCorrect: {correct}\n")
        self.q_index += 1
        self.root.after(1000, self.load_question)

    def show_result(self):
        result_text = f"Your Final Score: {self.score}/{len(questions)}"
        if self.wrong_answers:
            result_text += "\n\n❌ Review Incorrect Answers:\n" + "\n".join(self.wrong_answers)
        messagebox.showinfo("🎯 Quiz Over!", result_text)
        self.root.destroy()

# Run the app
root = tk.Tk()
app = QuizApp(root)
root.mainloop()

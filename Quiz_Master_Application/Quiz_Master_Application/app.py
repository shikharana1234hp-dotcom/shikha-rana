import tkinter as tk
from tkinter import messagebox

questions = [
    ("What does CPU stand for?", ["Central Processing Unit", "Computer Personal Unit", "Central Program Utility", "Control Processing User"], "Central Processing Unit"),
    ("Which language are you using in this project?", ["HTML", "Python", "CSS", "SQL"], "Python"),
    ("Which is an input device?", ["Monitor", "Printer", "Keyboard", "Speaker"], "Keyboard"),
    ("What is the extension of a Python file?", [".html", ".py", ".java", ".docx"], ".py"),
    ("Which company developed Windows?", ["Apple", "Google", "Microsoft", "IBM"], "Microsoft"),
    ("Which data type stores True or False?", ["String", "Integer", "Boolean", "Float"], "Boolean"),
    ("Which symbol starts a comment in Python?", ["//", "#", "/*", "$"], "#"),
    ("Which function displays output in Python?", ["input()", "show()", "print()", "display()"], "print()"),
    ("Which one is a web browser?", ["Chrome", "Python", "Windows", "Excel"], "Chrome"),
    ("What does URL stand for?", ["Uniform Resource Locator", "Universal Record Link", "User Resource Line", "Uniform Read Link"], "Uniform Resource Locator")
]

class QuizMaster:
    def __init__(self, root):
        self.root = root
        self.root.title("Quiz Master Application")
        self.root.geometry("620x520")
        self.root.resizable(False, False)
        self.root.configure(bg="#211b3a")
        self.index = 0
        self.score = 0
        self.choice = tk.StringVar()

        tk.Label(root, text="QUIZ MASTER", font=("Arial", 24, "bold"),
                 fg="white", bg="#211b3a").pack(pady=(22, 5))
        tk.Label(root, text="Test your knowledge and have fun!",
                 font=("Arial", 11), fg="#d8d2ef", bg="#211b3a").pack(pady=(0, 15))

        self.progress = tk.Label(root, text="", font=("Arial", 10, "bold"),
                                 fg="#cbb8ff", bg="#211b3a")
        self.progress.pack(pady=5)
        self.question_label = tk.Label(root, text="", font=("Arial", 15, "bold"),
            fg="white", bg="#30284f", wraplength=520, justify="left",
            padx=18, pady=20)
        self.question_label.pack(fill="x", padx=28, pady=12)

        self.options_frame = tk.Frame(root, bg="#211b3a")
        self.options_frame.pack(fill="x", padx=45)
        self.buttons = []
        for _ in range(4):
            b = tk.Radiobutton(self.options_frame, text="", variable=self.choice,
                value="", font=("Arial", 11), fg="white", bg="#211b3a",
                selectcolor="#514174", activebackground="#211b3a",
                activeforeground="white", anchor="w", padx=10, pady=7)
            b.pack(fill="x", anchor="w")
            self.buttons.append(b)

        tk.Button(root, text="Next Question", command=self.next_question,
            font=("Arial", 12, "bold"), bg="#9b7bdb", fg="white",
            activebackground="#8060c0", relief="flat", cursor="hand2"
            ).pack(pady=18, ipadx=20, ipady=8)
        self.show_question()

    def show_question(self):
        q, options, answer = questions[self.index]
        self.progress.config(text=f"QUESTION {self.index + 1} OF {len(questions)}")
        self.question_label.config(text=q)
        self.choice.set("")
        for button, option in zip(self.buttons, options):
            button.config(text=option, value=option)

    def next_question(self):
        selected = self.choice.get()
        if not selected:
            messagebox.showwarning("Choose an answer", "Please select an option.")
            return
        if selected == questions[self.index][2]:
            self.score += 1
        self.index += 1
        if self.index < len(questions):
            self.show_question()
        else:
            self.show_result()

    def show_result(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        percent = self.score / len(questions) * 100
        tk.Label(self.root, text="QUIZ COMPLETED!", font=("Arial", 24, "bold"),
                 fg="white", bg="#211b3a").pack(pady=(90, 25))
        tk.Label(self.root, text=f"Your Score: {self.score} / {len(questions)}",
                 font=("Arial", 20, "bold"), fg="#d8c8ff",
                 bg="#211b3a").pack(pady=10)
        tk.Label(self.root, text=f"Percentage: {percent:.0f}%",
                 font=("Arial", 15), fg="white", bg="#211b3a").pack(pady=8)
        tk.Button(self.root, text="Play Again", command=self.restart,
                 font=("Arial", 12, "bold"), bg="#9b7bdb", fg="white",
                 relief="flat", cursor="hand2").pack(pady=28, ipadx=22, ipady=9)

    def restart(self):
        self.index = 0
        self.score = 0
        self.choice = tk.StringVar()
        for widget in self.root.winfo_children():
            widget.destroy()
        self.__init__(self.root)

if __name__ == "__main__":
    window = tk.Tk()
    QuizMaster(window)
    window.mainloop()

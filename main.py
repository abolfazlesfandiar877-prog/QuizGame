import tkinter as tk
from tkinter import ttk

from engine import Question


questions = [
    Question("پایتخت ژاپن کدام است؟", ["توکیو", "کیوتو", "اوساکا", "سئول"], "A"),
    Question("خروجی len('سلام') چیست؟", ["3", "4", "5", "خطا"], "B"),
    Question("بزرگ‌ترین سیاره‌ی منظومه‌ی شمسی؟", ["زمین", "زحل", "مشتری", "نپتون"], "C"),
    Question("نماد شیمیایی طلا چیست؟", ["Ag", "Au", "Fe", "Gd"], "B"),
    Question("شاهنامه اثر کیست؟", ["حافظ", "سعدی", "فردوسی", "مولوی"], "C"),
]


class QuizBattleApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Quiz Battle")
        self.root.geometry("650x520")
        self.root.minsize(520, 420)

        self.score = 0
        self.correct_count = 0
        self.question_index = 0

        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)

        self.container = ttk.Frame(self.root, padding=24)
        self.container.grid(row=0, column=0, sticky="nsew")
        self.container.columnconfigure(0, weight=1)

        self.show_menu()

    def clear_container(self) -> None:
        for widget in self.container.winfo_children():
            widget.destroy()

    def show_menu(self) -> None:
        self.clear_container()

        title = ttk.Label(
            self.container,
            text="Quiz Battle",
            font=("Segoe UI", 28, "bold"),
            anchor="center",
        )
        title.grid(row=0, column=0, pady=(30, 40))

        new_game = ttk.Button(
            self.container,
            text="بازی جدید",
            command=self.start_game,
        )
        new_game.grid(row=1, column=0, ipadx=25, ipady=12, pady=8)

        exit_game = ttk.Button(
            self.container,
            text="خروج",
            command=self.root.destroy,
        )
        exit_game.grid(row=2, column=0, ipadx=25, ipady=12, pady=8)

    def start_game(self) -> None:
        self.score = 0
        self.correct_count = 0
        self.question_index = 0
        self.show_question()

    def show_question(self) -> None:
        self.clear_container()

        if self.question_index >= len(questions):
            self.show_results()
            return

        question = questions[self.question_index]

        progress = ttk.Label(
            self.container,
            text=f"سؤال {self.question_index + 1} از {len(questions)}",
            anchor="e",
        )
        progress.grid(row=0, column=0, sticky="ew", pady=(0, 12))

        question_label = ttk.Label(
            self.container,
            text=question.text,
            font=("Segoe UI", 18, "bold"),
            wraplength=560,
            justify="right",
            anchor="e",
        )
        question_label.grid(row=1, column=0, sticky="ew", pady=(10, 24))

        for row, (letter, option) in enumerate(zip("ABCD", question.options), start=2):
            button = ttk.Button(
                self.container,
                text=f"{letter})  {option}",
                command=lambda chosen=letter: self.answer(chosen),
            )
            button.grid(row=row, column=0, sticky="ew", pady=6, ipady=8)

    def answer(self, chosen: str) -> None:
        question = questions[self.question_index]

        if question.is_correct(chosen):
            self.score += 10
            self.correct_count += 1

        self.question_index += 1
        self.show_question()

    def show_results(self) -> None:
        self.clear_container()

        total = len(questions)
        percent = self.correct_count / total * 100

        title = ttk.Label(
            self.container,
            text="بازی تمام شد!",
            font=("Segoe UI", 24, "bold"),
            anchor="center",
        )
        title.grid(row=0, column=0, pady=(20, 30))

        results = ttk.Label(
            self.container,
            text=(
                f"امتیاز: {self.score}\n"
                f"پاسخ‌های درست: {self.correct_count} از {total}\n"
                f"درصد موفقیت: {percent:.0f}٪"
            ),
            font=("Segoe UI", 16),
            justify="center",
        )
        results.grid(row=1, column=0, pady=(0, 35))

        play_again = ttk.Button(
            self.container,
            text="بازی دوباره",
            command=self.start_game,
        )
        play_again.grid(row=2, column=0, ipadx=25, ipady=10, pady=8)

        menu = ttk.Button(
            self.container,
            text="بازگشت به منوی اصلی",
            command=self.show_menu,
        )
        menu.grid(row=3, column=0, ipadx=25, ipady=10, pady=8)


if __name__ == "__main__":
    root = tk.Tk()
    app = QuizBattleApp(root)
    root.mainloop()


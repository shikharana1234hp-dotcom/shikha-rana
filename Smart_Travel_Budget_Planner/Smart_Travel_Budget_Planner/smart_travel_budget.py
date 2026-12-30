import tkinter as tk
from tkinter import ttk, messagebox

class TravelBudgetPlanner:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Travel Budget Planner")
        self.root.geometry("760x720")
        self.root.configure(bg="#171329")
        self.root.resizable(False, False)

        title = tk.Label(root, text="✈ SMART TRAVEL BUDGET PLANNER",
                         font=("Arial", 20, "bold"), bg="#171329", fg="#d8b4fe")
        title.pack(pady=(18, 4))
        tk.Label(root, text="Plan your trip. Track your expenses. Stay on budget.",
                 font=("Arial", 10), bg="#171329", fg="#d1c8e8").pack(pady=(0, 14))

        form = tk.Frame(root, bg="#241d3d", padx=22, pady=16)
        form.pack(padx=25, fill="x")

        self.entries = {}
        fields = [
            ("Destination", "e.g. Manali"),
            ("Number of Days", "e.g. 3"),
            ("Total Budget (₹)", "e.g. 10000"),
            ("Travel Cost (₹)", "e.g. 2000"),
            ("Hotel Cost (₹)", "e.g. 3000"),
            ("Food Cost (₹)", "e.g. 1500"),
            ("Shopping Cost (₹)", "e.g. 1000"),
            ("Other Expenses (₹)", "e.g. 500"),
        ]
        for row, (label, hint) in enumerate(fields):
            tk.Label(form, text=label, bg="#241d3d", fg="white",
                     font=("Arial", 10, "bold")).grid(row=row, column=0, sticky="w", pady=6)
            entry = tk.Entry(form, width=32, font=("Arial", 10),
                             bg="#f5f0ff", fg="#241d3d", relief="flat")
            entry.grid(row=row, column=1, sticky="w", padx=14, ipady=5, pady=4)
            entry.insert(0, hint)
            entry.bind("<FocusIn>", lambda event, e=entry, h=hint: self.clear_hint(e, h))
            self.entries[label] = entry

        tk.Button(root, text="CALCULATE MY TRIP BUDGET", command=self.calculate,
                  bg="#a855f7", fg="white", activebackground="#9333ea",
                  font=("Arial", 11, "bold"), relief="flat", padx=18, pady=10,
                  cursor="hand2").pack(pady=16)

        self.result = tk.Frame(root, bg="#241d3d", padx=20, pady=14)
        self.result.pack(padx=25, fill="both", expand=True)
        self.output = tk.Label(self.result, text="Your trip summary will appear here.",
                               bg="#241d3d", fg="#e9ddff", font=("Arial", 12),
                               justify="left", anchor="nw")
        self.output.pack(fill="both", expand=True)

    def clear_hint(self, entry, hint):
        if entry.get() == hint:
            entry.delete(0, tk.END)

    def calculate(self):
        try:
            destination = self.entries["Destination"].get().strip()
            days = int(self.entries["Number of Days"].get())
            budget = float(self.entries["Total Budget (₹)"].get())
            travel = float(self.entries["Travel Cost (₹)"].get())
            hotel = float(self.entries["Hotel Cost (₹)"].get())
            food = float(self.entries["Food Cost (₹)"].get())
            shopping = float(self.entries["Shopping Cost (₹)"].get())
            other = float(self.entries["Other Expenses (₹)"].get())

            if not destination or days <= 0 or budget < 0 or min(travel, hotel, food, shopping, other) < 0:
                raise ValueError

            total = travel + hotel + food + shopping + other
            remaining = budget - total
            per_day = total / days

            status = "Within Budget" if remaining >= 0 else "Budget Exceeded"
            status_color = "#86efac" if remaining >= 0 else "#fca5a5"

            summary = (
                f"TRIP SUMMARY — {destination.upper()}\\n\\n"
                f"Travel cost:       ₹{travel:,.2f}\\n"
                f"Hotel cost:        ₹{hotel:,.2f}\\n"
                f"Food cost:         ₹{food:,.2f}\\n"
                f"Shopping cost:     ₹{shopping:,.2f}\\n"
                f"Other expenses:    ₹{other:,.2f}\\n"
                f"--------------------------------\\n"
                f"Total expenses:    ₹{total:,.2f}\\n"
                f"Your budget:       ₹{budget:,.2f}\\n"
                f"Remaining amount:  ₹{remaining:,.2f}\\n"
                f"Average per day:   ₹{per_day:,.2f}\\n"
                f"Trip duration:     {days} day(s)\\n\\n"
                f"STATUS: {status}"
            )
            self.output.config(text=summary, fg=status_color)
        except (ValueError, ZeroDivisionError):
            messagebox.showerror("Invalid Input",
                "Please enter a destination, positive number of days, and valid non-negative amounts.")

if __name__ == "__main__":
    root = tk.Tk()
    app = TravelBudgetPlanner(root)
    root.mainloop()

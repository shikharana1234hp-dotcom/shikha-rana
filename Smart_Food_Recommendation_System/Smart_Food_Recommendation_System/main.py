import tkinter as tk
from tkinter import ttk, messagebox

# Smart Food Recommendation System
# Beginner-friendly Python project using Tkinter (no extra installation required).

FOODS = [
    {"name": "Veg Sandwich", "category": "Vegetarian", "meal": "Breakfast", "budget": "Low", "spice": "Mild", "time": 10, "description": "A quick sandwich with vegetables and fresh chutney."},
    {"name": "Poha", "category": "Vegetarian", "meal": "Breakfast", "budget": "Low", "spice": "Mild", "time": 15, "description": "Light flattened rice with peanuts, onion and lemon."},
    {"name": "Masala Dosa", "category": "Vegetarian", "meal": "Breakfast", "budget": "Medium", "spice": "Medium", "time": 25, "description": "Crispy dosa filled with spiced potato, served with chutney."},
    {"name": "Oats Bowl", "category": "Vegetarian", "meal": "Breakfast", "budget": "Medium", "spice": "Mild", "time": 10, "description": "A simple bowl of oats, fruit and nuts."},
    {"name": "Paneer Tikka", "category": "Vegetarian", "meal": "Lunch", "budget": "Medium", "spice": "Hot", "time": 30, "description": "Grilled paneer cubes with aromatic spices."},
    {"name": "Veg Pulao", "category": "Vegetarian", "meal": "Lunch", "budget": "Low", "spice": "Medium", "time": 25, "description": "Rice cooked with seasonal vegetables and mild spices."},
    {"name": "Rajma Chawal", "category": "Vegetarian", "meal": "Lunch", "budget": "Low", "spice": "Medium", "time": 35, "description": "Comforting kidney bean curry served with rice."},
    {"name": "Chicken Biryani", "category": "Non-Vegetarian", "meal": "Lunch", "budget": "High", "spice": "Hot", "time": 45, "description": "Fragrant rice layered with chicken and spices."},
    {"name": "Dal Makhani", "category": "Vegetarian", "meal": "Dinner", "budget": "Medium", "spice": "Medium", "time": 35, "description": "Slow-cooked creamy lentils, great with roti or rice."},
    {"name": "Chole Bhature", "category": "Vegetarian", "meal": "Dinner", "budget": "Medium", "spice": "Hot", "time": 40, "description": "Spicy chickpea curry served with fluffy bhature."},
    {"name": "Grilled Fish", "category": "Non-Vegetarian", "meal": "Dinner", "budget": "High", "spice": "Medium", "time": 25, "description": "Grilled fish with herbs and a light side salad."},
    {"name": "Fruit Salad", "category": "Vegetarian", "meal": "Snack", "budget": "Low", "spice": "Mild", "time": 5, "description": "A refreshing mix of seasonal fruits."},
    {"name": "Sprout Chaat", "category": "Vegetarian", "meal": "Snack", "budget": "Low", "spice": "Medium", "time": 10, "description": "Healthy sprouts tossed with onion, tomato and lemon."},
    {"name": "Egg Roll", "category": "Non-Vegetarian", "meal": "Snack", "budget": "Medium", "spice": "Medium", "time": 15, "description": "A tasty egg wrap with vegetables and chutney."},
    {"name": "Paneer Wrap", "category": "Vegetarian", "meal": "Snack", "budget": "Medium", "spice": "Mild", "time": 15, "description": "Soft wrap filled with paneer and crunchy vegetables."},
]

BG = "#f4f7fb"
DARK = "#17324d"
ACCENT = "#2878a8"

class FoodRecommender:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Food Recommendation System")
        self.root.geometry("820x650")
        self.root.minsize(760, 600)
        self.root.configure(bg=BG)

        header = tk.Frame(root, bg=DARK, padx=22, pady=18)
        header.pack(fill="x")
        tk.Label(header, text="🍽 Smart Food Recommendation System",
                 font=("Segoe UI", 20, "bold"), fg="white", bg=DARK).pack(anchor="w")
        tk.Label(header, text="Find a meal that matches your taste, budget and time.",
                 font=("Segoe UI", 10), fg="#dceaf5", bg=DARK).pack(anchor="w", pady=(5, 0))

        body = tk.Frame(root, bg=BG, padx=22, pady=18)
        body.pack(fill="both", expand=True)

        filters = tk.LabelFrame(body, text="  Choose your preferences  ", bg="white",
                                fg=DARK, font=("Segoe UI", 11, "bold"), padx=14, pady=12)
        filters.pack(fill="x")

        self.category = tk.StringVar(value="Any")
        self.meal = tk.StringVar(value="Any")
        self.budget = tk.StringVar(value="Any")
        self.spice = tk.StringVar(value="Any")
        self.max_time = tk.StringVar(value="Any")

        fields = [
            ("Food type", self.category, ["Any", "Vegetarian", "Non-Vegetarian"]),
            ("Meal", self.meal, ["Any", "Breakfast", "Lunch", "Dinner", "Snack"]),
            ("Budget", self.budget, ["Any", "Low", "Medium", "High"]),
            ("Spice level", self.spice, ["Any", "Mild", "Medium", "Hot"]),
            ("Available time", self.max_time, ["Any", "10", "15", "20", "30", "45"]),
        ]
        for index, (label, variable, options) in enumerate(fields):
            row, col = divmod(index, 3)
            cell = tk.Frame(filters, bg="white")
            cell.grid(row=row, column=col, sticky="ew", padx=8, pady=8)
            tk.Label(cell, text=label, bg="white", fg="#40566b",
                     font=("Segoe UI", 9, "bold")).pack(anchor="w")
            combo = ttk.Combobox(cell, textvariable=variable, values=options,
                                 state="readonly", width=19)
            combo.pack(fill="x", pady=(4, 0))
        for col in range(3):
            filters.columnconfigure(col, weight=1)

        buttons = tk.Frame(body, bg=BG)
        buttons.pack(fill="x", pady=14)
        tk.Button(buttons, text="Find My Food", command=self.recommend,
                  bg=ACCENT, fg="white", activebackground="#1d638c",
                  activeforeground="white", relief="flat", padx=18, pady=9,
                  font=("Segoe UI", 10, "bold"), cursor="hand2").pack(side="left")
        tk.Button(buttons, text="Show All Foods", command=self.show_all,
                  bg="#e1eaf1", fg=DARK, relief="flat", padx=16, pady=9,
                  font=("Segoe UI", 10), cursor="hand2").pack(side="left", padx=9)
        tk.Button(buttons, text="Clear Filters", command=self.clear,
                  bg="#e1eaf1", fg=DARK, relief="flat", padx=16, pady=9,
                  font=("Segoe UI", 10), cursor="hand2").pack(side="left")

        result_frame = tk.LabelFrame(body, text="  Recommended for you  ", bg="white",
                                     fg=DARK, font=("Segoe UI", 11, "bold"), padx=12, pady=10)
        result_frame.pack(fill="both", expand=True)
        self.canvas = tk.Canvas(result_frame, bg="white", highlightthickness=0)
        scrollbar = ttk.Scrollbar(result_frame, orient="vertical", command=self.canvas.yview)
        self.results = tk.Frame(self.canvas, bg="white")
        self.results.bind("<Configure>", lambda event: self.canvas.configure(
            scrollregion=self.canvas.bbox("all")))
        self.canvas.create_window((0, 0), window=self.results, anchor="nw")
        self.canvas.configure(yscrollcommand=scrollbar.set)
        self.canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.show_foods(FOODS)

    def recommend(self):
        matches = []
        for food in FOODS:
            if self.category.get() != "Any" and food["category"] != self.category.get():
                continue
            if self.meal.get() != "Any" and food["meal"] != self.meal.get():
                continue
            if self.budget.get() != "Any" and food["budget"] != self.budget.get():
                continue
            if self.spice.get() != "Any" and food["spice"] != self.spice.get():
                continue
            if self.max_time.get() != "Any" and food["time"] > int(self.max_time.get()):
                continue
            matches.append(food)
        self.show_foods(matches)

    def show_all(self):
        self.show_foods(FOODS)

    def clear(self):
        self.category.set("Any")
        self.meal.set("Any")
        self.budget.set("Any")
        self.spice.set("Any")
        self.max_time.set("Any")
        self.show_foods(FOODS)

    def show_foods(self, foods):
        for widget in self.results.winfo_children():
            widget.destroy()
        if not foods:
            tk.Label(self.results, text="No exact match found. Try changing one or more filters.",
                     bg="white", fg="#a04444", font=("Segoe UI", 11), pady=22).pack(anchor="w")
            return
        tk.Label(self.results, text=f"{len(foods)} food option(s) found",
                 bg="white", fg="#63788a", font=("Segoe UI", 9, "italic")).pack(anchor="w", pady=(0, 8))
        for food in foods:
            card = tk.Frame(self.results, bg="#f5f9fc", padx=12, pady=9,
                            highlightbackground="#dce7ef", highlightthickness=1)
            card.pack(fill="x", pady=5, padx=2)
            top = tk.Frame(card, bg="#f5f9fc")
            top.pack(fill="x")
            tk.Label(top, text=food["name"], bg="#f5f9fc", fg=DARK,
                     font=("Segoe UI", 11, "bold")).pack(side="left")
            tk.Label(top, text=f'{food["time"]} min  •  {food["budget"]} budget',
                     bg="#f5f9fc", fg=ACCENT, font=("Segoe UI", 9, "bold")).pack(side="right")
            tk.Label(card, text=food["description"], bg="#f5f9fc", fg="#42596c",
                     font=("Segoe UI", 9), wraplength=680, justify="left").pack(anchor="w", pady=3)
            details = f'{food["category"]}  |  {food["meal"]}  |  Spice: {food["spice"]}'
            tk.Label(card, text=details, bg="#f5f9fc", fg="#6a7e8e",
                     font=("Segoe UI", 8)).pack(anchor="w")

if __name__ == "__main__":
    root = tk.Tk()
    app = FoodRecommender(root)
    root.mainloop()

import pandas as pd
import tkinter as tk
from tkinter import Canvas, Scrollbar, Frame, Entry, Button

# -----------------------------
# 1️⃣ Load Dataset
# -----------------------------
df = pd.read_csv("africa.csv")  # Columns: Country, Capital

country_to_capital = {}
capital_to_country = {}

for index, row in df.iterrows():
    country = row["Country"].strip().lower()
    capital = row["Capital"].strip().lower()
    country_to_capital[country] = capital.title()
    capital_to_country[capital] = row["Country"].title()

# -----------------------------
# 2️⃣ Send Message Function
# -----------------------------
def send_message():
    user_input = entry.get().strip()
    if not user_input:
        return

    add_message(f"You: {user_input}", "user")

    # Bot logic
    key = user_input.lower()
    if key in country_to_capital:
        msg = f"The capital city of {key.title()} is {country_to_capital[key]}"
    elif key in capital_to_country:
        msg = f"{capital_to_country[key]} has {key.title()} as its capital"
    elif "capital of" in key:
        country = key.replace("capital of", "").strip()
        if country in country_to_capital:
            msg = f"The capital city of {country.title()} is {country_to_capital[country]}"
        else:
            msg = "I don't recognize that country."
    elif "which country" in key:
        words = key.split()
        capital = words[-1]
        if capital in capital_to_country:
            msg = f"{capital.title()} is the capital of {capital_to_country[capital]}"
        else:
            msg = "I don't recognize that capital."
    else:
        msg = "Please enter a valid African country or capital."

    add_message(f"Bot: {msg}", "bot")
    entry.delete(0, tk.END)

# -----------------------------
# 3️⃣ Helper function for chat bubbles
# -----------------------------
def add_message(text, sender):
    bubble_color = "#1a73e8" if sender == "user" else "#0b8043"
    text_color = "white"
    anchor = "e" if sender == "user" else "w"

    frame = Frame(chat_frame, bg=canvas["bg"])
    label = tk.Label(frame, text=text, bg=bubble_color, fg=text_color, wraplength=350, justify="left",
                     font=("Helvetica", 12), padx=10, pady=5)
    label.pack(anchor=anchor, padx=5, pady=5)
    frame.pack(fill=tk.BOTH, expand=True, anchor=anchor)

    # Auto-scroll to the bottom
    canvas.update_idletasks()
    canvas.yview_moveto(1.0)

# -----------------------------
# 4️⃣ GUI Setup
# -----------------------------
root = tk.Tk()
root.title("🌍 African Capital ChatBot")
root.geometry("600x600")
root.configure(bg="#f0f4f7")

# Scrollable chat area
canvas = Canvas(root, bg="#f0f4f7")
scrollbar = Scrollbar(root, orient="vertical", command=canvas.yview)
chat_frame = Frame(canvas, bg="#f0f4f7")

chat_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
)

canvas.create_window((0, 0), window=chat_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

# Input box and send button
entry = Entry(root, font=("Helvetica", 12), bg="#e8f0fe")
entry.pack(side=tk.LEFT, fill=tk.X, padx=(10, 0), pady=10, expand=True)
entry.bind("<Return>", lambda event: send_message())

send_btn = Button(root, text="Send", command=send_message, bg="#1a73e8", fg="white",
                  font=("Helvetica", 12, "bold"))
send_btn.pack(side=tk.RIGHT, padx=(0, 10), pady=10)

root.mainloop()

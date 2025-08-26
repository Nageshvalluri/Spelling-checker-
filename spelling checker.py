import tkinter as tk
from textblob import TextBlob

root = tk.Tk()
root.title("Spelling Checker")
root.geometry("700x400")
root.config(background="#dae6f6")

def check_spelling():
    word = enter_text.get()
    a = TextBlob(word)
    corrected_text = str(a.correct())  # Correct the spelling using TextBlob
    
    cs = tk.Label(root, text="Corrected text is:", font=("Poppins", 20), bg="#dae6f6", fg="#364971")
    cs.place(x=100, y=250)
    
    spell.config(text=corrected_text)  # Update label with the corrected text

# Heading label
heading = tk.Label(root, text="Spelling Checker", font=("Trebuchet MS", 30, "bold"), bg="#dae6f6", fg="#364971")
heading.pack(pady=(50, 0))

# Entry field for input
enter_text = tk.Entry(root, justify="center", width=30, font=("Poppins", 25), bg="white", borderwidth=2)
enter_text.pack(pady=10)
enter_text.focus()

# Check button
button = tk.Button(root, text="Check", font=("Arial", 20, "bold"), fg="white", bg="red", command=check_spelling)
button.pack()

# Label for corrected text display
spell = tk.Label(root, font=("Poppins", 20), bg="#dae6f6", fg="#364971")
spell.place(x=350, y=250)

root.mainloop()

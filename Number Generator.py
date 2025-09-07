import random
from idlelib.undo import Command

import customtkinter as ctk
from customtkinter import CTkComboBox

app= ctk.CTk()

app.geometry("300x300")
app.title("Number Generator")

lbl = ctk.CTkLabel(app, text="Press The Button To Get A Number")
lbl.pack(pady=10)

bbc = ctk.CTkLabel(app, text="_", font=("Arial", 40, "bold"))
bbc.pack(pady=10)

def number ():
    random_number = random.randint(1,100)
    print(random_number)
    bbc.configure(text=random_number)



jbl = ctk.CTkButton(app, text="Click Me", command=number)
jbl.pack()


app.mainloop()
import tkinter as tk
from tkinter import Tk, Button, BOTTOM
from tkinter import messagebox
from tkinter import simpledialog   # <-- add this

# create tkinter window
root = Tk()

# root window title and dimensions
root.title("Greetings")
root.geometry("500x300")

def onClick():
    name = simpledialog.askstring("Name", "Please enter your name:")  # <-- fixed
    message = f"Hello, {name}! Welcome!"
    messagebox.showinfo("Greeting", message)

button = Button(root, text="Click Me", command=onClick, height=5, width=10)

button.pack(side=BOTTOM)

root.mainloop()
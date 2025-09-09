# Import necessary libraries
from tkinter import *

# Create window
window = Tk()
window.title("Event Handler")
window.geometry("100x100")

# Event Handler for Keypress
def handle_keypress(event):
    """Print the character associated to the key pressed"""
    print(event.char)

# Bind keypress event to handle_keypress()
window.bind("<Key>", handle_keypress)

# Event handler for button click
def handle_click(event):
    print("\nThe button was clicked!")

button = Button(text="Click me!")
from tkinter import *
from tkinter import messagebox

root = Tk()
root.geometry("400x400")

def msg():
    messagebox.showwarning("", "T")

button = Button(root, text = "", command = msg)
button.place(x=40, y=180)

root.mainloop()
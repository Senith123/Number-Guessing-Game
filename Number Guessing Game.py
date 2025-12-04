from tkinter import*
import random
import tkinter.messagebox
screen = Tk()
screen.geometry("500x500")
screen.title("sample")
screen.config(background = 'gray26')
computer = random.randint(1,20)

def gtn():
    global computer
    user = int(title5.get())
    if user == computer:
        tkinter.messagebox.showinfo("messagebox", "Your guess is correct")
    elif user < computer:
        tkinter.messagebox.showinfo("messagebox", "Your guess was too low")
    elif user > computer:
        tkinter.messagebox.showinfo("messagebox", "Your guess was too high")

def greet():
    name = title3.get()
    tkinter.messagebox.showinfo("messagebox", "Hi " + name + ", please take a guess of a number 1 - 20")

title1 = Label(screen, text = "Number Guessing Game", bg = "gray42", fg = "gray67", font = ("times", 29, "bold"))
title1.place(x = 47, y = 50)
title2 = Label(screen, text = "Enter Your Name", bg = "gray42", fg = "gray67", font = ("times", 15, "bold"))
title2.place(x = 150, y = 150)
title3 = Entry(bd = 5, bg = "gray42", fg = "gray67", width = 30, font = ("times", 15, "bold"))
title3.place(x = 30, y = 200)
ok = Button (screen, text = "Okay", bg = "gray47", fg = "gray67", font = ("times", 15, "bold"), command = greet)
ok.place(x = 375, y = 200)
title4 = Label(screen, text = "Enter Your Number", bg = "gray42", fg = "gray67", font = ("times", 15, "bold"))
title4.place(x = 140, y = 250)
title5 = Entry(bd = 5, bg = "gray42", fg = "gray67", width = 30, font = ("times", 15, "bold"))
title5.place(x = 30, y = 300)
guess = Button (screen, text = "Guess", bg = "gray47", fg = "gray67", font = ("times", 15, "bold"), command = gtn)
guess.place(x = 375, y = 300)
screen.mainloop()

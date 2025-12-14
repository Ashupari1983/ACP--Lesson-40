from tkinter import *
import random

w = Tk()
w.geometry("400x400")
w.title("Rock Paper and Scissors")

choice = ""
li = ["Rock", "Paper", "Scissors"]

l1 = Label(w, text="Computer's choice is:")
l1.pack()
e1 = Entry(w, width=30)
e1.pack(pady=20)

l2 = Label(w, text="The winner is:")
l2.pack()
e2 = Entry(w, width=30)
e2.pack(pady=20)

def rock():
    global choice
    choice = "Rock"
    check()

def paper():
    global choice
    choice = "Paper"
    check()

def scissors():
    global choice
    choice = "Scissors"
    check()

def check():

    comp_choice = random.choice(li)
    e1.insert(END, comp_choice)

    if choice == comp_choice:
        e2.insert(END, "Draw")
    elif choice == "Rock" and comp_choice == "Scissors":
        e2.insert(END, "You")
    elif choice == "Paper" and comp_choice == "Rock":
        e2.insert(END, "You")
    elif choice == "Scissors" and comp_choice == "Paper":
        e2.insert(END, "You")
    else:
        e2.insert(END, "Computer")

b1 = Button(w, text="Rock", bg="red", fg="white", command=rock)
b1.pack(pady=20)

b2 = Button(w, text="Paper", bg="blue", fg="white", command=paper)
b2.pack(pady=20)

b3 = Button(w, text="Scissors", bg="green", fg="white", command=scissors)
b3.pack(pady=20)

w.mainloop()

import tkinter as tk
from tkinter import messagebox
import random
screen= tk.Tk()
screen.geometry("1000x1000")
screen.configure(bg="lightgrey")
screen.title("Riddle Wrath")
questions = []
colours = ["crimson","red","yellow","green"]
score =0
count = 1
riddles= {"What word starts with E, ends with E, and usually has only one letter inside?":"envolope","What runs all around a backyard, yet never moves?": "fence","What belongs to you, but other people use it more than you do?": "your name", "What has a head and a tail, but no body?": "coin","What gets wetter the more it dries?": "towel","What can you hold in your right hand, but never in your left hand?": "your left hand","What's red and really bad for your teeth?": "A brick","What has hands but can't clap?": "clock"," Which single word is misspelled in every dictionary?": "incorrect"," What rises and falls without changing position?": "temperature","": ""}
for i in riddles.keys():
    questions.append(i)
currentquestion= questions[0]

def Start():
    global questions,currentquestion,riddles
    label2.config(text=currentquestion)
    awnser =riddles[currentquestion]
    awnserlist = list(awnser)
    random.shuffle(awnserlist)
    shuffledawnser = "".join(awnserlist)
    label3.config(text=shuffledawnser)
def Next():
    global questions,colours,riddles,currentquestion, score, count
    count = count+1
    awnser = e1.get()
    e1.delete(0, tk.END)
    if awnser == riddles[currentquestion]:
        messagebox.showinfo("Correct","Your awnser was correct!")
        score = score+1
        label4.config(text="Score:  "+ str(score))

    elif count == 11:
        if score > 7:
            messagebox.showinfo("You Won","You won the riddle game!")
            screen.destroy()
        else:
            messagebox.showinfo("You lost..","Unfortunately you lost")
            screen.destroy()

    else:
        messagebox.showinfo("Incorrect","your awnser was incorrect, better luck nect time..")
    key_iter = iter(riddles)
    for key in key_iter:
        if key == currentquestion: 
            next_key = next(key_iter, None) 
            break
    print(next_key)
    currentquestion = next_key

    Start()

label1 = tk.Label(text="Riddle Game",font=("Creepster", 20), width=30,height=2,bg="lightgrey",fg="black")
label1.place(x=250, y=50)
label2 = tk.Label(text="Riddle question will show here ",font=("Creepster", 16), width=70,height=2,bg="lightgrey",fg=random.choice(colours))
label2.place(x=200, y=200)
label3 = tk.Label(text="Jumbled awnser will show here(clue)",font=("Rubik Glitch", 20), width=0,height=2,bg="lightgrey",fg=random.choice(colours))
label3.place(x=250, y=300)
label4 = tk.Label(text="Score:  0",font=("Rubik Glitch", 20), width=30,height=2,bg="lightgrey",fg="green")
label4.place(x=200, y=700)
e1= tk.Entry(width=30)
e1.place(x=400,y=425)
b1= tk.Button(text="Start",font=("Creepster", 16), width=25,height=2,bg="lightblue",fg="grey",command=Start)
b1.place(x=200,y=500)
b2= tk.Button(text="Next",font=("Creepster", 16), width=25,height=2,bg="lightblue",fg="grey",command=Next)
b2.place(x=500,y=500)
#show people
screen.mainloop()
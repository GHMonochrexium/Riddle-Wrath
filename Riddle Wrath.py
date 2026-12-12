import tkinter as tk
screen= tk.Tk()
screen.geometry("1000x1000")
screen.configure(bg="lightgrey")
screen.title("Riddle Wrath")
colours = ["crimson","red","yelllow","green"]

riddles= {"What word starts with E, ends with E, and usually has only one letter inside?":"An envolope"}
label1 = tk.Label(text="Riddle Game",font=("Creepster", 20), width=30,height=2,bg="lightgrey",fg="black")
label1.place(x=250, y=50)
label2 = tk.Label(text="Riddle question will show here ",font=("Creepster", 16), width=30,height=2,bg="lightgrey",fg="red")
label2.place(x=300, y=200)
label3 = tk.Label(text="Jumbled awnser will show here(clue)",font=("Rubik Glitch", 20), width=30,height=2,bg="lightgrey",fg="green")
label3.place(x=250, y=300)
label4 = tk.Label(text="Score:  0",font=("Rubik Glitch", 20), width=30,height=2,bg="lightgrey",fg="green")
label4.place(x=200, y=700)
e1= tk.Entry(width=30)
e1.place(x=400,y=425)
b1= tk.Button(text="Start",font=("Creepster", 16), width=25,height=2,bg="lightblue",fg="grey")
b1.place(x=200,y=500)
b2= tk.Button(text="Next",font=("Creepster", 16), width=25,height=2,bg="lightblue",fg="grey")
b2.place(x=500,y=500)

screen.mainloop()
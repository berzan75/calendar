from tkinter import *
import calendar

gui=Tk()
gui.geometry("300x250")
gui.title("calandar")

def show():
    try:
        new_win=Tk()
        new_win.geometry("600x700")
        new_win.title("calendar")

        #fetch the year from entry box
        year=int(get.get())
        year_content=calendar.calendar(year)

heading= Label(gui,text="calandar"
              ,font=("Times New Roman",20,"bold"),bg="light blue",fg="black")
enter=Label(gui,text="enter the year"
              ,font=("Times New Roman",15),fg="black")
get=Entry(gui,width=15
          )
button=Button(gui,text="show calendar"
              ,font=("Times New Roman",15),bg="white",fg="black",command=show)
heading.pack(pady=15)
enter.pack(pady=10)
get.pack(pady=13)
button.pack(pady=11)


gui.mainloop()
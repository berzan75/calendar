from tkinter import *
import calendar

gui=Tk()
gui.geometry("300x250")
gui.title("calendar")

def show():
    newgui=Toplevel()
    newgui.geometry("550x600")
    newgui.title("calendar")
    newgui.config(background="White")
    try:
        
        #fetch the year from entry box
        year=int(get.get())

        year_content=calendar.calendar(year)
        text_area=Text(newgui,wrap=NONE,font=("consolas",10))
        text_area.insert(END,year_content)
        #read only file
        text_area.config(state=DISABLED)
        text_area.pack()
        
        scrollbar=Scrollbar(newgui,command=text_area.yview)
        scrollbar.pack(side=RIGHT,fill=Y)
        text_area.config(yscrollcommand=scrollbar.set)

    except ValueError:
        error=Label(newgui,text="error enter a valid year",
                    fg="black",bg="white",font=("consolas",10))
        error.pack()


        #driver code
if __name__=="__main__": 
    heading= Label(gui,text="calendar"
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

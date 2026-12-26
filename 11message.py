from tkinter import *
from PIL import  ImageTk, Image
from tkinter import messagebox

root = Tk()
root.title('Learn To Code in Python')

# root.icobitmap('python.ico') # Works in wondows with correct ico file Path
# icon = PhotoImage(file="python.png") # For Ubuntu when default is not set
# root.iconphoto(True, icon)

# showInfo, showWarning, showerror, askquestion, askokcancel, askyesno

def popup():
    response = messagebox.showerror("This is my Popup!", "Hello World!")
    Label(root, text=response).pack()
    # if response == "yes":
    #     Label(root, text="You Clicked Yes!").pack()
    # else:
    #     Label(root, text="You Clickes No!").pack()

Button(root, text="Popup", command=popup).pack()

mainloop()
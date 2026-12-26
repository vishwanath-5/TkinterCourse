from tkinter import *
from PIL import  ImageTk, Image

root = Tk()
root.title('Learn To Code in Python')

# root.icobitmap('python.ico') # Works in wondows with correct ico file Path
# icon = PhotoImage(file="python.png") # For Ubuntu when default is not set
# root.iconphoto(True, icon)

def open():
    global my_img
    top = Toplevel()
    top.title('My Second Window')
    my_img = ImageTk.PhotoImage(Image.open("images/c.png"))
    my_label = Label(top, image=my_img).pack()
    btn2 = Button(top, text="close window", command=top.destroy).pack()

btn = Button(root, text="Open Second Window", command=open).pack()


mainloop()
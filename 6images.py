from tkinter import *
from PIL import  ImageTk, Image

root = Tk()
root.title('Learn To Code in Python')

# root.icobitmap('python.ico') # Works in wondows with correct ico file Path
# icon = PhotoImage(file="python.png") # For Ubuntu when default is not set
# root.iconphoto(True, icon)

button_quit = Button(root, text="Exit Program", command=root.quit)
button_quit.pack()

my_img = ImageTk.PhotoImage(Image.open("python.png"))
my_label = Label(image=my_img)
my_label.pack()

root.mainloop()
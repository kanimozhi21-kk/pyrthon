import tkinter
var=tkinter.Tk()
var.mainloop()

from tkinter import*
root=Tk()
root.geometry("300x300")
frame=Frame(root,bg="green",height=10,width=900)
frame.pack()
root.mainloop()

from tkinter import*
root=Tk()
frame=Frame(root,bg="blue",height=700,width=700)
frame.pack()
root.mainloop()

import tkinter
from tkinter import messagebox
def content():
    messagebox.showwarning("hello python","helo python")
value=tkinter.Tk()
b=tkinter.Button(value,text="new",command=content)
b.pack()
value.mainloop()

import tkinter
t=tkinter.Tk()
frame=tkinter.Frame(t,bg="blue",height=450,width=450)
b=tkinter.Button(t,text="hello",activebackground="green")
frame.pack()
b.pack()
t.mainloop()

from tkinter import*
root=Tk()
for fm in["white","grey","blue","pink","purple"]:
    Frame(height=200,width=640,bg=fm).pack()
root.mainloop()
            

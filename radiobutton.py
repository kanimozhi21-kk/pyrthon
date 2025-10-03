from tkinter import*
def sel():
    selection="you selected the option",str(var.get())
    label.config(text=selection)
root=Tk()
var=IntVar()
R1=Radiobutton(root,text="option1",variable=var,value=1,command=sel)
R1.pack(anchor=N)

R2=Radiobutton(root,text="option2",variable=var,value=1,command=sel)
R2.pack(anchor=E)


R3=Radiobutton(root,text="option3",variable=var,value=1,command=sel)
R3.pack(anchor=N)


R4=Radiobutton(root,text="option4",variable=var,value=1,command=sel)
R4.pack(anchor=W)

label=Label(root)
label.pack()
root.mainloop()


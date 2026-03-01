from tkinter import *
from tkinter import messagebox
def login():
    username = Entryuser.get()
    password = Entrypass.get()
    
    
    if username == "admin" and password == "123":
        messagebox.showinfo("done")
    else:
        messagebox.showerror("error")
main=Tk()
main.title("Login")
main.geometry("300x300")

Labeluser = Label(main, text="Username")
Labeluser.pack(pady=(20, 5))

Entryuser = Entry(main,bg="pink")
Entryuser.pack(pady=5)

Labelpass = Label(main, text="Password")
Labelpass.pack(pady=5)

Entrypass = Entry(main, show="*",bg="pink")
Entrypass.pack(pady=5)


btnlogin =Button(main, text="Login", command=login)
btnlogin.pack(pady=20)

main.mainloop()
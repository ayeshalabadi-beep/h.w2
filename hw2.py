from tkinter import *

main = Tk()
main.title("tk")
main.geometry("400x300")


titleLabel = Label(main, text="My APP", bg="black", fg="white")
titleLabel.grid(row=0, column=0, columnspan=2, sticky="ew")


nameLabel = Label(main, text="User_Name")
nameLabel.grid(row=1, column=0, pady=30)

nameEntry = Entry(main)
nameEntry.grid(row=1, column=1, padx=20)



passwordLabel = Label(main, text="Password")
passwordLabel.grid(row=2, column=0, padx=10)

passwordEntry = Entry(main, show="*")
passwordEntry.grid(row=2, column=1, pady=30, padx=10)


emailLabel = Label(main, text="Email")
emailLabel.grid(row=3, column=0)

emailEntry = Entry(main)
emailEntry.grid(row=3, column=1, padx=30)

main.mainloop()
# ---------------------------- PASSWORD GENERATOR ------------------------------- #

# ---------------------------- SAVE PASSWORD ------------------------------- #

# ---------------------------- UI SETUP ------------------------------- #


window = TK()
windows.title("password Manager")
windows.config(pad=20,pad=20)

canvas = Canvas(height=200, width=200)
log_log = PhotoImage(file = "logo.png")
canvas.create_image(100,100,image = "logo.png")
canvas.pack()
canvas.grid(rows=0, column=1)

#Labels
website_label = Label(text="Website")
website_label.grid(row=1,column=0)
email_label = Label(text="Email/Username")
email_label_label.grid(row=2,column=0)
password_label = Label(text = "password")
password_label.grid(row=3,column=1)


window.mainloop()
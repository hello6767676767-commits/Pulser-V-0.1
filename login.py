import customtkinter as ctk
from register import open_register

login_app = ctk.CTk()
login_app.title("Login Page")
login_app.geometry("800x600")

login_username = ctk.CTkEntry(login_app)
login_username.place(relx=0.5, rely=0.3, anchor="center")

user_label = ctk.CTkLabel(login_app, text="Enter Username")
user_label.place(relx=0.5, rely=0.2, anchor="center")

login_password = ctk.CTkEntry(login_app)
login_password.place(relx=0.5, rely=0.5, anchor="center")

password_label = ctk.CTkLabel(login_app, text="Enter Password")
password_label.place(relx=0.5, rely=0.4, anchor="center")

def login():
    username = login_username.get()
    password = login_password.get()
    print(username, password)

login_btn = ctk.CTkButton(login_app, text="Login", command=login)
login_btn.place(relx=0.5, rely=0.6, anchor="center")

register_btn = ctk.CTkButton(login_app, text="Register", command=lambda: open_register(login_app))
register_btn.place(relx=0.5, rely=0.7, anchor="center")

login_app.mainloop()

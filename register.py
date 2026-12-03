import customtkinter as ctk

def open_register(login_app):
    login_app.withdraw()
    reg_window = ctk.CTkToplevel()
    reg_window.title("Register")
    reg_window.geometry("800x600")

    register_username = ctk.CTkEntry(reg_window)
    register_username.place(relx=0.5, rely=0.3, anchor="center")

    register_label = ctk.CTkLabel(reg_window, text="Enter Username")
    register_label.place(relx=0.5, rely=0.25, anchor="center")

    register1_password = ctk.CTkEntry(reg_window, show="*")
    register1_password.place(relx=0.5, rely=0.45, anchor="center")

    confirm_label = ctk.CTkLabel(reg_window, text="Confirm Password")
    confirm_label.place(relx=0.5, rely=0.55, anchor="center")

    register2_password = ctk.CTkEntry(reg_window, show="*")
    register2_password.place(relx=0.5, rely=0.6, anchor="center")

    password_label = ctk.CTkLabel(reg_window, text="Create Password")
    password_label.place(relx=0.5, rely=0.4, anchor="center")

    def create_account():
        password1 = register1_password.get()
        password2 = register2_password.get()
        if password1 == password2:
            print("Login Successful")
        else:
            print("Password Does not match")


    register_btn = ctk.CTkButton(reg_window, text="Register", command=create_account)
    register_btn.place(relx=0.5, rely=0.7, anchor="center")

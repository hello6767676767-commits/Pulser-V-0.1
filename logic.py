import subprocess

def color_options(choice,root):
    print(choice)
    root.configure(fg_color=choice)

def launch_cmd():
    subprocess.Popen(["cmd.exe"], creationflags=subprocess.CREATE_NEW_CONSOLE)

def quit_Dashboard(root):
    root.destroy()

def login_quit(login_app):
    login_app.destroy()

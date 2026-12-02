import subprocess

def color_options(choice,root):
    print(choice)
    root.configure(fg_color=choice)

def launch_cmd():
    subprocess.Popen(["cmd.exe"], creationflags=subprocess.CREATE_NEW_CONSOLE)

def quit_Dashboard(root):
    root.destroy()

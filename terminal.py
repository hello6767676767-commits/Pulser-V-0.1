import subprocess
import customtkinter as ctk

def term_cmds(root):
    global cmd_process
    cmd_window = ctk.CTkToplevel(master=root)
    cmd_window.title("Terminal Commands")

    def quit_cmds():
        cmd_window.destroy()

    def run_dir():
        subprocess.run("%USERPROFILE% dir", shell=True)

    run_dir_btn = ctk.CTkButton(cmd_window,text="Run dir",command=run_dir)
    run_dir_btn.configure(fg_color="#C2BF3E")
    run_dir_btn.pack()

    quit_cmd = ctk.CTkButton(cmd_window,text="Quit",command=quit_cmds)
    quit_cmd.configure(fg_color="#C2BF3E")
    quit_cmd.pack()

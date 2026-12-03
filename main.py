import customtkinter as ctk
from logic import launch_cmd, color_options, quit_Dashboard
from terminal import term_cmds

root = ctk.CTk()
root.geometry("800x600")

side_panel = ctk.CTkFrame(master=root,fg_color="#404040", width=150, height=600)
side_panel.pack(side="left")

about_text = ctk.CTkTextbox(root,fg_color="#404040")
about_text.insert("0.0", "ABOUT: This is a Dashboard/Tool for almost all uses(when it is done)")
about_text.configure(state="disabled")
about_text.configure(text_color="Black")
about_text.place(anchor="n",rely=0.01, relx=0.87)

AppearanceLabel = ctk.CTkLabel(root,fg_color="#404040",bg_color="#404040",text_color="#C2BF3E", text="Appearance Modes:")
AppearanceLabel.place(relx=0.0, rely=0.6)

settings_btn = ctk.CTkButton(root,text="Settings")
settings_btn.configure(fg_color="#C2BF3E", bg_color="#C2BF3E",text_color="Black")
settings_btn.place(relx=0.09, rely=0.8, anchor="center")

message = ctk.CTkButton(root,text="Message")
message.configure(fg_color="#C2BF3E", text_color="Black")
message.place(relx=0.09, rely=0.1, anchor="center")

terminal_btn = ctk.CTkButton(root,text="Terminal",command=launch_cmd)
terminal_btn.configure(fg_color="#C2BF3E",text_color="Black")
terminal_btn.place(relx=0.09, rely=0.3, anchor="center")

file_btn = ctk.CTkButton(root,text="File")
file_btn.configure(fg_color="#C2BF3E", text_color="Black",)
file_btn.place(relx=0.09, rely=0.2, anchor="center")

quitbtn = ctk.CTkButton(root, text="Quit", command=lambda: quit_Dashboard(root))
quitbtn.configure(fg_color="#C2BF3E", text_color="Black")
quitbtn.place(relx=0.09, rely=0.9, anchor="center")

terminal_cmds = ctk.CTkButton(root, text="Terminal Commands", command=lambda: term_cmds(root))
terminal_cmds.configure(fg_color="#C2BF3E", text_color="Black")
terminal_cmds.place(relx=0.09, rely=0.4, anchor="center")

color_dropdown = ctk.CTkComboBox(root,
                                 values=["Red", "green", "blue", "gray", "white", "black", "cyan", "magenta"],
                                 fg_color="gray",
                                 command=lambda c: color_options(c, root))

color_dropdown.place(relx=0.0, rely=0.7, anchor="sw")
color_dropdown.set("gray")
color_dropdown.configure(bg_color="#404040")

root.configure(fg_color="gray")

root.mainloop()

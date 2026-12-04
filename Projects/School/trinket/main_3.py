#   a214_simple_window1.py
#   A program creates a window on your screen using Tkinter.
import tkinter as authorization

# main window
root = authorization.Tk()
root.wm_geometry("200x100")
frame_login = authorization.Frame(root)
frame_login.grid()
lbl_username = authorization.Label(frame_login, text="Username:", font="Wingdings")
label = authorization.Label(frame_login, text="Password:", font="Wingdings")
lbl_username.pack()
label.pack()
root.mainloop()
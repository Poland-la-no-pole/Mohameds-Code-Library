# p227_starter_one_button_shell.py
# Note this will not run in the code editor and must be downloaded

import subprocess
import tkinter as tk
import tkinter.scrolledtext as tksc
from tkinter import filedialog
from tkinter.filedialog import asksaveasfilename

def do_command(command):
    global command_textbox, url_entry

    # Clear previous output from the ScrolledText box
    command_textbox.delete(1.0, tk.END)
    command_textbox.insert(tk.END, command + " working....\n")
    command_textbox.update()

    # Grab the target URL/domain typed by the user (fallback to localhost if blank)
    url_val = url_entry.get()
    if len(url_val) == 0:
        url_val = "::1"

    # Run the command with the user's target URL and stream the output
    if command == "ping":
        cmd = ["ping", "-c", "1", url_val]

    elif command == "nslookup":
        cmd = ["nslookup", url_val]

    elif command == "dig":
        cmd = ["dig", url_val]

    elif command == "traceroute":
        cmd = ["traceroute", "-c", "1", url_val]

    p = subprocess.Popen(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    cmd_results, cmd_errors = p.communicate()
    command_textbox.insert(tk.END, cmd_results)
    command_textbox.insert(tk.END, cmd_errors)

def mSave():
    filename = asksaveasfilename(defaultextension='.txt',filetypes = (('Text files', '*.txt'),('Python files', '*.py *.pyw'),('All files', '*.*')))
    if filename is None:
        return
    file = open(filename, mode = 'w')
    text_to_save = command_textbox.get("1.0", tk.END)
    
    file.write(text_to_save)
    file.close()


root = tk.Tk()
root.geometry(newGeometry="550x400")
root.update_idletasks()
root.resizable(False, False)
root.title("")

frame_commands = tk.Frame(root)
frame_commands.grid(row=1, column=0, padx=10, pady=10)

frame = tk.Frame(root) # change frame color
frame.grid(row=0, column=0)

frame_URL = tk.Frame(frame, pady=10, padx=10, bg="black") # change frame color
frame_URL.grid(row=0, column=1, padx=10, pady=10)

corner_img = tk.PhotoImage(file="corner.png")
corner_label = tk.Label(frame, image=corner_img)
corner_label.grid(row=0, column=0)

url_label = tk.Label(frame_URL,
    text="enter your url",
    compound="center",
    font=("courier", 14),
    bd=0,
    relief=tk.FLAT,
    cursor="hand2")
yap = tk.Label(frame_URL,
    text="you must use your brain to understand \n what each button is",
    compound="center",
    font=("courier", 10),
    bd=0,
    relief=tk.FLAT,
    cursor="hand2")
url_label.grid(row=0, column=0, pady=5)
yap.grid(row=2, column=0, pady=5)

url_entry= tk.Entry(frame_URL,  font=("courier", 14)) # change font
url_entry.grid(row=1, column=0, pady=5)

command_textbox = tksc.ScrolledText(root, height=11, width=75, background="orange")
command_textbox.grid(row=2, column=0, padx=10)

ping_img = tk.PhotoImage(file="ping.png")
save_img = tk.PhotoImage(file="save.png")
traceroute_img = tk.PhotoImage(file="traceroute.png")
nslookup_img = tk.PhotoImage(file="nslookup.png")
dig_img = tk.PhotoImage(file="dig.png")

# set up button to run the do_command function
ping = tk.Button(
    frame_commands,
    command=lambda:do_command("ping"),
    compound="center",
    image=ping_img,
    font=("comic sans", 12),
    bd=0,
    relief="flat",
    cursor="hand2"
)
save = tk.Button(
    frame_commands,
    command=lambda:mSave(),
    compound="center",
    image=save_img,
    font=("comic sans", 12),
    bd=0,
    relief="flat",
    cursor="hand2"
)
traceroute = tk.Button(
    frame_commands,
    compound="center",
    image=traceroute_img,
    font=("comic sans", 12),
    bd=0,
    relief="flat",
    cursor="hand2",
    command=lambda: do_command("traceroute")
)
nslookup = tk.Button(
    frame_commands,
    compound="center",
    image=nslookup_img,
    font=("comic sans", 12),
    bd=0,
    relief="flat",
    cursor="hand2",
    command=lambda: do_command("nslookup")
)
dig = tk.Button(
    frame_commands,
    compound="center",
    image=dig_img,
    font=("comic sans", 12),
    bd=0,
    relief="flat",
    cursor="hand2",
    command=lambda: do_command("dig")
)

ping.grid(row=0, column=0)
traceroute.grid(row=0, column=1)
nslookup.grid(row=0, column=2)
dig.grid(row=0, column=3)
save.grid(row=0, column=4)


root.mainloop()

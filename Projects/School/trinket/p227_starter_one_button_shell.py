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
    p = subprocess.Popen(
        [command, "-c", "1", url_val],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )

    cmd_results, cmd_errors = p.communicate()
    command_textbox.insert(tk.END, cmd_results)
    command_textbox.insert(tk.END, cmd_errors)

root = tk.Tk()
root.wm_geometry("400x200")
root.title("Command Line GUI")

frame_commands = tk.Frame(root)
frame_commands.grid(row=1, column=0, padx=10, pady=10)

frame_URL = tk.Frame(root, pady=10,  bg="black") # change frame color
frame_URL.grid(row=0, column=0, padx=10, pady=10)

url_label = tk.Label(frame_URL, text="Enter a URL of interest: ",
    compound="center",
    font=("comic sans", 14),
    bd=0, 
    relief=tk.FLAT,
    cursor="heart",
    fg="mediumpurple3",
    bg="black")
url_label.grid(row=0, column=0, pady=5)

url_entry= tk.Entry(frame_URL,  font=("comic sans", 14)) # change font
url_entry.grid(row=1, column=0, pady=5)

command_textbox = tksc.ScrolledText(frame_commands, height=10, width=100)
command_textbox.grid(row=4, column=0, pady=5)


# set up button to run the do_command function
ping = tk.Button(
    frame_commands,
    text="Check to see if a URL is up and active",
    command=lambda: do_command("ping")
)
traceroute = tk.Button(
    frame_commands,
    text="Check to see if a URL is up and active",
    command=lambda: do_command("traceroute")
)
nslookup = tk.Button(
    frame_commands,
    text="Check to see if a URL is up and active",
    command=lambda: do_command("nslookup")
)
dig = tk.Button(
    frame_commands,
    text="Check to see if a URL is up and active",
    command=lambda: do_command("dig")
)
ping.grid(row=0, column=0, pady=5)
traceroute.grid(row=1, column=0, pady=5)
nslookup.grid(row=2, column=0, pady=5)
dig.grid(row=3, column=0, pady=5)

root.mainloop()

import tkinter as tk
#filedialog and messagebox are used for opening and saving files, and showing error messages
from tkinter import filedialog, messagebox
root= tk.Tk()
root.title("Simple Text Editor")
root.geometry("800x600")
#creating a text widget for the user to type in
text = tk.Text(root, wrap=tk.WORD, font=('Arial',12))
text.pack(expand=1, fill=tk.BOTH)
#main logic
#Function 1 to create new file:
def new_file():
    text.delete(1.0,tk.END)
#Function 2 to open an existing file:
def open_file():
    #open file dialoge
    file_path= filedialoge.askopenfilename(
        defaultextension=".txt",
        filetypes=[("Text Files","*.txt"),("All Files","*.*")]
    )
    if file_path:
        #open selected file:
        with open(file_path,"r") as file:
            text.delete(1.0,tk.END)
            text.insert(tk.END,file.read())
#Function 3 to save the current file:
def save_file():
    #open save file dialoge
    file_path= filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files","*.txt"),("All Files","*.*")]
    )
    if file_path:
        #save the current content to the selected file:
        with open(file_path,"w") as file:
            file.write(text.get(1.0,tk.END))
    messagebox.showinfo("info,","File saved successfully!") 

#creating a menu bar
menu= tk.Menu(root)
root.config(menu=menu)
file_menu= tk.Menu(menu)

menu.add_cascade(label="File", menu=file_menu)

file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)

#configuring the menu bar



    

#start of the code for the text editor
root.mainloop()



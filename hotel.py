from tkinter import *
from tkinter import ttk

# main window
root = Tk()
root.title("Hotel Management System")
root.geometry("800x500")

guests = []

# title
title = Label(root, text="HOTEL MANAGEMENT SYSTEM", bg="#3d5366", fg="white",
              font=("Arial",16,"bold"), pady=10)
title.pack(fill=X)

# form frame
frame = Frame(root)
frame.pack(pady=20)

Label(frame, text="Guest Name").grid(row=0,column=0,padx=10,pady=5)
name_entry = Entry(frame,width=25)
name_entry.grid(row=0,column=1)

Label(frame, text="Nights").grid(row=1,column=0,padx=10,pady=5)
nights_entry = Entry(frame,width=25)
nights_entry.grid(row=1,column=1)

Label(frame, text="Room Type").grid(row=2,column=0,padx=10,pady=5)

room_var = StringVar()
room_box = ttk.Combobox(frame,textvariable=room_var,
                        values=["Single","Double","Suite"],width=22)
room_box.grid(row=2,column=1)
room_box.current(0)

# table
table = ttk.Treeview(root,columns=("Name","Nights","Room"),show="headings")
table.heading("Name",text="Guest Name")
table.heading("Nights",text="Nights")
table.heading("Room",text="Room Type")
table.pack(pady=20)

# functions
def add_guest():
    name = name_entry.get()
    nights = nights_entry.get()
    room = room_var.get()

    table.insert("",END,values=(name,nights,room))

def update_guest():
    selected = table.selection()
    if selected:
        table.item(selected,values=(name_entry.get(),
                                    nights_entry.get(),
                                    room_var.get()))

def delete_guest():
    selected = table.selection()
    if selected:
        table.delete(selected)

def search_guest():
    search = search_entry.get().lower()
    for item in table.get_children():
        values = table.item(item,"values")
        if search in values[0].lower():
            table.selection_set(item)

# buttons
btn_frame = Frame(root)
btn_frame.pack()

Button(btn_frame,text="Add Guest",bg="green",fg="white",
       command=add_guest,width=12).grid(row=0,column=0,padx=10)

Button(btn_frame,text="Update Guest",bg="#2b78c5",fg="white",
       command=update_guest,width=12).grid(row=0,column=1,padx=10)

Button(btn_frame,text="Delete Guest",bg="red",fg="white",
       command=delete_guest,width=12).grid(row=0,column=2,padx=10)

# search
search_frame = Frame(root)
search_frame.pack(pady=10)

Label(search_frame,text="Search Guest").grid(row=0,column=0,padx=10)

search_entry = Entry(search_frame)
search_entry.grid(row=0,column=1)

Button(search_frame,text="Search",bg="purple",fg="white",
       command=search_guest).grid(row=0,column=2,padx=10)

root.mainloop()

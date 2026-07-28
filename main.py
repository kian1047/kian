import tkinter as tk
from tkinter import ttk , messagebox
from madules.contact import Contact
from madules.contact_book import Contact_Book

class ContactApp:
    def __init__(self,root):
        self.root = root
        self.root.title("contact book")
        self.root.geometry("500x600")

        self.book = Contact_Book()

        add_frame = ttk.LabelFrame(root, text="NEW CONTACT",labelanchor="n")
        add_frame.grid(row=0,column=0)

        
        self.name_label = ttk.Label(add_frame,text="Name=")
        self.name_label.grid(row=0,column=0)
        self.name_entry = ttk.Label(add_frame , width=20)
        self.name_entry.grid(row=0,column=1)
        

        self.phone_label = ttk.Label(add_frame,text="phone=")
        self.phone_label.grid(row=1,column=0)
        self.phone_entry = ttk.Label(add_frame , width=20)
        self.phone_entry.grid(row=1,column=1)


        self.email_label = ttk.Label(add_frame,text="email=")
        self.email_label.grid(row=2,column=0)
        self.email_entry = ttk.Label(add_frame , width=20)
        self.email_entry.grid(row=2,column=1)



        self.address_label = ttk.Label(add_frame,text="address=")
        self.address_label.grid(row=3,column=0)
        self.address_entry = ttk.Label(add_frame , width=20)
        self.address_entry.grid(row=3,column=1)


        self.add_button = ttk.Button(add_frame,text="+Add Contact+",command=self.add_contact)
        self.add_button.grid(row=4,column=1)


        list_frame = ttk.LabelFrame(root,text="Contact list", labelanchor="n")
        list_frame.grid(row=1,column=0)



        self.tree = ttk.Treeview(list_frame,columns=("Name","phone","email","address"))
        self.tree.grid(row=0,column=0)
        self.tree.heading("Name", text="Name")
        self.tree.heading("phone", text="phone")
        self.tree.heading("address", text="address")


        self.refresh()


    def add_contact(self):
        name= self.name_entry.get()
        phone= self.phone_entry.get()
        email= self.email_entry.get()
        address= self.address_entry.get()



        if not name or not phone:
            messagebox.showerror("Error","you most write phone and name")
        

        contact = Contact(name,phone,email,address)
        self.book.add_contact(contact)
        self.clear()

    def clear(self):
        self.name_entry.delete(0,tk.END)
        self.phone_entry.delete(0,tk.END)
        self.email_entry.delete(0,tk.END)
        self.address_entry.delete(0,tk.END)


    def refresh(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        for contact in self.book.get_all_contacts():
            self.tree.insert("",tk.END,values=(contact.name,contact.phone,contact.email,contact.address))
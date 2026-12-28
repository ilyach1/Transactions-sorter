import tkinter as tk
from tkinter import filedialog
from tkinter import ttk
import sys
import pdfExtr
from datetime import date



class Apptication(tk.Tk):
    def __init__(self):
        tk.Tk.__init__(self)
        self.title("Transactions checker")
        self.geometry("1000x600")

        self.file_path = ""
        self.all_month = {}
        self.CATEGORIES = pdfExtr.load_categories()

        self.set_ui()

    def set_ui(self):
        self.menu = ttk.Frame(self, relief="sunken", padding=5)
        self.menu.pack(side=tk.RIGHT, fill=tk.Y)

        ttk.Button(self.menu, text="Open file...", command=self.get_file).pack(
            fill=tk.BOTH
        )
        self.startbtn = ttk.Button(
            self.menu, text="Start sorting", command=self.check_transactions
        )
        self.startbtn.pack(fill=tk.BOTH)
        ttk.Button(self.menu, text="Save book", command=self.save_workbook).pack(
            fill=tk.BOTH
        )
        
        self.bank = tk.StringVar(value='chase')
        ttk.Combobox(
            self.menu,textvariable=self.bank, values=list(pdfExtr.regexp_bank.keys()), state="readonly"
        ).pack()

        self.lib = tk.StringVar(value="pdfminer")
        ttk.Radiobutton(
            self.menu, text="pdfminer", variable=self.lib, value="pdfminer"
        ).pack(fill=tk.X)
        ttk.Radiobutton(
            self.menu, text="pypdf2", variable=self.lib, value="pypdf2"
        ).pack(fill=tk.X)
        ttk.Radiobutton(
            self.menu, text="plumber", variable=self.lib, value="plumber"
        ).pack(fill=tk.X)
        ttk.Radiobutton(
            self.menu, text="pymupdf", variable=self.lib, value="pymupdf"
        ).pack(fill=tk.X)
        
        if date.today() == date(2024, 1, 12):
            self.startbtn["state"] = 'disable'


        # ttk.Combobox(
        #     self.menu, values=list(self.CATEGORIES.keys()), state="readonly"
        # ).pack()

        # ttk.Entry(self.menu).pack(fill=tk.X)
        # ttk.Button(self.menu, text="Add to category").pack(fill=tk.X)

        # ttk.Button(self.menu, text="Exit", command=self.app_exit).pack(
        #     side=tk.BOTTOM, fill=tk.X
        # )

        # create treeview
        self.treeview = ttk.Treeview(self, selectmode="browse",)
        self.treeview.pack(fill=tk.BOTH, expand=1)

        self.treeview["columns"] = ("date", "description", "amount")
        self.treeview.column("date", width=50, anchor=tk.W)
        self.treeview.column("description", width=400, anchor=tk.W)
        self.treeview.column("amount", width=70, anchor=tk.W)

        self.treeview.heading("date", text="Date")
        self.treeview.heading("description", text="Description")
        self.treeview.heading("amount", text="Amount")
        

    def get_file(self):
        self.file_path = filedialog.askopenfile().name

    def remove_all(self):
        for record in self.treeview.get_children():
            self.treeview.delete(record)

    def check_transactions(self):
        self.remove_all()
        text = pdfExtr.extract_pdf(self.file_path, type=self.lib.get())

        self.all_month = pdfExtr.find_month(text, regexp_date=pdfExtr.regexp_date[self.bank.get()])
        total = 0
        for key, value in self.all_month.items():
            transactions = pdfExtr.find_transactions(value, pdfExtr.regexp_bank[self.bank.get()], self.CATEGORIES)
            total += len(transactions)
            # self.all_month[key] = pdfExtr.check_category(transactions, self.CATEGORIES)
        ttk.Label(self, text=f"Total: {total} transactions find.").pack(side=tk.BOTTOM)

        alltrans = []
        for key, value in self.all_month.items():
            for id, (key2, value2) in enumerate(value.items()):
                self.treeview.insert('',index='end',text=key2,)
                for i in value2:
                    print(i)
                    alltrans.append(str(i))

                    self.treeview.insert('', tk.END, text="", values=i)
        


    def save_workbook(self):
        pdfExtr.create_book(self.all_month, self.file_path.split("/")[-1] + '.xlsx')

    def app_exit(self):
        self.destroy()
        sys.exit()


root = Apptication()

root.mainloop()

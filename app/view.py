#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun May  3 16:25:18 2026

@author: cameron
"""

import tkinter as tk 
from tkinter import ttk

class MainView(tk.Frame): 
    
    def __init__(self, parent):
        
        super().__init__(parent)
        self.pack(fill="both", expand= True, padx = 10, pady = 10)
        self.buildUI()
        
    def buildUI(self): #Creates The tabbed interfaces 
        
       title_bar = tk.Frame(self, bg = "#1e3d2f", pady = 10)
       title_bar.pack(fill = "x")
       tk.Label(title_bar,
                text = "Royal Reeds DataBase",
                pady = 10,
                fg = "#a8d5a2",
                font = ("Helvetica", 20, "bold"),
                bg = "#1e3d2f"
                ).pack()
       
       nav_bar = tk.Frame(self, bg = "#2a5240", pady = 5)
       nav_bar.pack(fill="x")
       self.home_btn = tk.Button(nav_bar,
                                  text = "HOME",
                                  bg = "#2a5240",
                                  fg = "#a8d5a2",
                                  font = ("Helvetica", 15),
                                  bd = 0,
                                  padx = 15,
                                  command = self.show_home)
       self.home_btn.pack(side = "left")
       
       self.container = tk.Frame(self)
       self.container.pack(fill="both", expand = True)
     
       #Creates all the different pages and stores them:
           
       self.pages = {}
       self.build_home()

       self.add_Category_page()
       self.delete_Category_page()
       self.books_by_Category_page()
       self.orders_by_Publisher_page()
       self.order_History_page()
       self.sales_Rep_Performance_page()
       self.calculate_Discount_page()
       self.add_OrderLine_page()
       self.dispatch_Order_page()

       #this displays Home Page First:
       self.show_home()
        
        
    def show_home(self):
        self.show_page("home")
        
    def show_TransactionOfInterest(self, toi_name):
        self.show_page(toi_name)
        
    def show_page(self, name):
        for page in self.pages.values():
            page.pack_forget()
        self.pages[name].pack(fill="both",
                              expand = True,
                              padx = 20,
                              pady = 20)
        self.container.update_idletasks()
        
    def add_BackBtn(self, frame):
        tk.Button(frame,
                  text = "← Back",
                  command = self.show_home,
                  font = ("Helvetica", 10)
                  ).grid(row=0, column = 0, sticky = "w", pady = 5)
        
    #builds home page:
        
    def build_home(self):
        frame = tk.Frame(self.container)
        self.pages["home"] = frame
        
        tk.Label(frame, text = "Select a Transaction", font = ("Helvetica", 14, "bold")).pack(pady=15)
        toi_buttons = [
            ("Add Category",           "toi_1"),
            ("Delete Category",         "toi_2"),
            ("Books by Category",       "toi_3"),
            ("Orders by Publisher",     "toi_4"),
            ("Order History",           "toi_5"),
            ("Sales Rep Performance",   "toi_6"),
            ("Calculate Discount",      "toi_7"),
            ("Add Order Line",          "toi_8"),
            ("Dispatch Order",       "toi_9"),
        ]
        for label, toi_name in toi_buttons: 
            btn = tk.Button(frame,
                            text = label,
                            width = 35,
                            font = ("Helvetica", 11),
                            pady = 6,
                            command = lambda
                            t = toi_name: self.show_TransactionOfInterest(t))
            btn.pack(pady=4)

    def add_Category_page(self): #needs fine tuning to look nicer // will complete once connector is complete
        frame = tk.Frame(self.container)
       
        self.pages["toi_1"] = frame
        
        frame.grid_columnconfigure(0, weight = 1 )
        frame.grid_columnconfigure(1, weight =0)
        frame.grid_columnconfigure(2, weight = 1)
        
        self.add_BackBtn(frame)
        tk.Label(frame,
                 text = "Add Category",
                 font = ("Helvetica", 13, "bold")).grid(row = 1, column = 0, columnspan = 3, pady = 10)
        
        form = tk.Frame(frame)
        form.grid(row = 2, column = 1, sticky = "n", padx = (0, 80))
        form.grid_columnconfigure(0, weight= 0 )
        form.grid_columnconfigure(1, weight = 1)
        
        tk.Label(form, text = "CategoryID: ").grid(row = 2, column = 0, columnspan = 1,sticky="e", padx = (0,6), pady = 5)
        self.toi_1_CategoryID = ttk.Entry(form, width = 20)
        self.toi_1_CategoryID.grid(row =2 , column = 1, columnspan = 2, pady=5)
        
        tk.Label(form, text= "Name: ").grid(row = 3 ,column = 0, columnspan = 1, sticky="e", padx=(0,6), pady = 5)
        self.toi_1_Name = ttk.Entry(form, width = 20)
        self.toi_1_Name.grid(row =3, column = 1, pady =5, columnspan =2)
        
        tk.Label(form, text ="CategoryType: ").grid(row = 4, column = 0, sticky="e", pady = 5)
        self.toi_1_CategoryType = ttk.Combobox(form,
                                               values=["Fiction", "Non-Fiction"],
                                               state = "readonly", 
                                               width = 18)
        self.toi_1_CategoryType.grid(row = 4, column = 1, sticky = "w", pady = 5)
        
        self.toi_1_btn = ttk.Button(form, text="Insert")
        self.toi_1_btn.grid(row= 5, column = 0, columnspan = 3, pady = 10)
        
        self.toi_1_Message = tk.Label(frame, text="", font = ("Helvetica", 10))
        self.toi_1_Message.grid(row = 6, column = 0, columnspan=3)
        
        
    def delete_Category_page(self):
        frame = tk.Frame(self.container)
        
        self.pages["toi_2"] = frame
        
        frame.grid_columnconfigure(0, weight = 1 )
        frame.grid_columnconfigure(1, weight =0)
        frame.grid_columnconfigure(2, weight = 1)
        
        self.add_BackBtn(frame)
        tk.Label(frame,
                 text="Delete Category",
                 font=("Helvetica", 13, "bold")).grid(row=1, column =0, columnspan =3, pady =10)
        
        form = tk.Frame(frame)
        form.grid(row = 2, column =1 , sticky = "n", padx=(0,80))
        form.grid_columnconfigure(0, weight= 0)
        form.grid_columnconfigure(1, weight= 1)
        
        tk.Label(form, text="CategoryID: ").grid(row = 2, column=0, columnspan = 1, sticky = "e", padx=(0,6), pady = 5)
        self.toi_2_CategoryID = ttk.Entry(form, width = 20)
        self.toi_2_CategoryID.grid(row = 2, column = 1, columnspan = 2, pady =5)
        
        self.toi_2_btn = ttk.Button(form, text="Delete Category")
        self.toi_2_btn.grid(row =3, column =0, columnspan = 2 , pady = 10)
        
        self.toi_2_Message = tk.Label(frame, text="", font=("Helvetica", 10))
        self.toi_2_Message.grid(row=4, column =0, columnspan = 3)
        
        

    def books_by_Category_page(self):
        frame = tk.Frame(self.container)
        self.pages["toi_3"] = frame
        
        frame.grid_columnconfigure(0, weight = 1 )
        frame.grid_columnconfigure(1, weight =0)
        frame.grid_columnconfigure(2, weight = 1)
        
        self.add_BackBtn(frame)
        tk.Label(frame,
                 text = "Books by Category",
                 font=("Helvetica", 13, "bold")).grid(row= 1, column =0, columnspan = 3, pady = 10)
        
        form = tk.Frame(frame)
        form.grid(row = 2, column = 1, sticky = "n", padx = (0, 80))
        form.grid_columnconfigure(0, weight = 0)
        form.grid_columnconfigure(1, weight = 1)
        form.rowconfigure(3, weight = 1)
        
        self.toi_3_Btn = ttk.Button(form, text = "Generate report")
        self.toi_3_Btn.grid(row = 2,  column =0, columnspan = 2, pady = 10)
        
        columns = ("Name", "CategoryType", "Total_books", "Average_Price")
        self.toi_3_tree= ttk.Treeview(form, columns= columns, show = "headings", height = 15)
        
        headings = {
            "Name" :    "Category",
            "CategoryType":     "Type",
            "Total_books":      "Total Books",
            "Average_Price":    "Average Price"
            }
        for col in columns:
            self.toi_3_tree.heading(col, text = headings[col])
            self.toi_3_tree.column(col, width = 180)
        self.toi_3_tree.grid(row=3, column =0, columnspan = 2, sticky="nsew", padx = 5)
        
       
    def orders_by_Publisher_page(self):
        frame = tk.Frame(self.container)
        self.pages["toi_4"] = frame
        
        frame.grid_columnconfigure(0, weight = 1 )
        frame.grid_columnconfigure(1, weight =0)
        frame.grid_columnconfigure(2, weight = 1)
        frame.rowconfigure(4, weight=1)
        
        self.add_BackBtn(frame)
        tk.Label(frame, 
                 text = "Orders By Publisher",
                 font=("Helvetica", 13, "bold")).grid(row =1, column = 0, columnspan = 3, pady =10)
        
        form = tk.Frame(frame)
        form.grid(row = 2, column = 1, sticky = "n", padx = (0, 80))
        form.grid_columnconfigure(0, weight = 0)
        form.grid_columnconfigure(1, weight = 1)
        form.rowconfigure(4, weight = 1)
        
        tk.Label(form, text="Publisher Name: ").grid(row = 2, column =0, columnspan = 1, sticky = "e",padx=(0,6), pady =5)
        self.toi_4_PublisherName = ttk.Entry(form, width = 30)
        self.toi_4_PublisherName.grid(row = 2, column =1, columnspan = 2, pady = 5)
        
        self.toi_4_btn = ttk.Button(form, text = "Generate Report")
        self.toi_4_btn.grid(row=3, column =0, columnspan = 2, pady = 10)
        
        columns = ("Name", "BookID", "Title", "Year", "Month",
                   "Total_Order_Value", "Total_Retail_Value",
                   "Total_Quantity", "Total_Orders")
        self.toi_4_tree = ttk.Treeview(form, columns = columns, show = "headings", height = 15)
        
        headings = {
            "Name":     "Publisher",
            "BookID":   "BookID",
            "Title":    "Title",
            "Year":     "Year",
            "Month":    "Month",
            "Total_Order_Value":    "Total Order Value",
            "Total_Retail_Value":   "Total Retail Value",
            "Total_Quantity":   "Total Quantity",
            "Total_Orders":     "Total Orders"
            }
        for col in columns:
            self.toi_4_tree.heading(col, text = headings[col])
            self.toi_4_tree.column(col, width = 120)
        self.toi_4_tree.grid(row = 4, column = 0, columnspan = 2, sticky ="nsew", padx=5)
            
    def order_History_page(self):
        frame = tk.Frame(self.container)
        self.pages["toi_5"] = frame
        
        frame.grid_columnconfigure(0, weight = 1 )
        frame.grid_columnconfigure(1, weight =0)
        frame.grid_columnconfigure(2, weight = 1)
        
        self.add_BackBtn(frame)
        tk.Label(frame,
                 text="Order History",
                 font=("Helvetica", 13, "bold")).grid(row=1, column =0, columnspan = 3, pady = 10)
        
        form = tk.Frame(frame)
        form.grid(row = 2, column = 1, sticky = "n", padx = (0, 80))
        form.grid_columnconfigure(0, weight = 0)
        form.grid_columnconfigure(1, weight = 1)
        form.rowconfigure(4, weight = 1)
        
        tk.Label(form, text="BookID: ").grid(row=2, column =0, columnspan = 1, sticky="e", padx=(0,6), pady=5)
        self.toi_5_bookID = ttk.Entry(form, width = 30)
        self.toi_5_bookID.grid(row=2, column = 1, columnspan = 2, pady = 5)
        
        self.toi_5_btn = ttk.Button(form, text="Get Order History")
        self.toi_5_btn.grid(row=3, column =0, columnspan =2, pady =5)
        
        columns = ("BookID", "OrderDate", "Title", "Price",
                   "UnitSellingPrice", 'Order_Value', "ShopName", "Quantity")
        self.toi_5_tree = ttk.Treeview(form, columns=columns, show="headings", height = 15)
        
        headings={
            "BookID":   "BookID",
            "OrderDate":    "Date",
            "Title":    "Title",
            "Price":    "Price",
            "UnitSellingPrice":     "Unit Selling Price",
            "Order_Value":      "Order Value",
            "ShopName":     "Shop Name",
            "Quantity":     "Quantity"
            }
        for col in columns:
            self.toi_5_tree.heading(col, text=headings[col])
            self.toi_5_tree.column(col, width = 130)
        self.toi_5_tree.grid(row=4, column = 0, columnspan=2, sticky ="nsew", padx=5)
            
    def sales_Rep_Performance_page(self):
        frame = tk.Frame(self.container)
        self.pages["toi_6"] = frame
        
        frame.grid_columnconfigure(0, weight = 1 )
        frame.grid_columnconfigure(1, weight =0)
        frame.grid_columnconfigure(2, weight = 1)
        
        self.add_BackBtn(frame)
        tk.Label(frame,
                 text="Sales Rep Performance",
                 font=("Helvetica", 13, "bold")).grid(row = 1, column =0, columnspan = 3, pady = 10)
        
        
        form = tk.Frame(frame)
        form.grid(row = 2, column = 1, sticky = "n", padx = (0, 80))
        form.grid_columnconfigure(0, weight = 0)
        form.grid_columnconfigure(1, weight = 1)
        form.rowconfigure(5, weight = 1)
        
        tk.Label(form, text="Start Date (YYYY-MM-DD): ").grid(row= 2, column =0, columnspan = 1, sticky ="e", padx=(0,6), pady=5)
        self.toi_6_startdate = ttk.Entry(form, width = 30)
        self.toi_6_startdate.grid(row = 2, column = 1 , columnspan = 2, pady =5)
        
        tk.Label(form, text="End Date (YYYY-MM-DD): ").grid(row = 3, column = 0, columnspan = 1, sticky = "e", padx=(0,6), pady = 5)
        self.toi_6_enddate = ttk.Entry(form, width =30)
        self.toi_6_enddate.grid(row = 3, column = 1, columnspan = 2, pady = 5)
        
        self.toi_6_Btn = ttk.Button(form, text="Generate Report")
        self.toi_6_Btn.grid(row= 4, column = 0, columnspan = 2, pady = 5)
        
        columns =("Name", "Total_Order_Value", "Quantity")
        self.toi_6_tree = ttk.Treeview(form, columns= columns, show="headings", height = 15)
        
        headings={
            "Name":     "Sales Rep",
            "Total_Order_Value":    "Total Order Value",
            "Quantity":     "Quantity"
            }
        for col in columns:
            self.toi_6_tree.heading(col, text = headings[col])
            self.toi_6_tree.column(col, width =220)
        self.toi_6_tree.grid(row = 5, column = 0, columnspan = 2, sticky="nsew", pady =10)
        
    def calculate_Discount_page(self):
        frame = tk.Frame(self.container)
        self.pages["toi_7"] = frame
        
        frame.grid_columnconfigure(0, weight = 1 )
        frame.grid_columnconfigure(1, weight =0)
        frame.grid_columnconfigure(2, weight = 1)
        
        self.add_BackBtn(frame)
        tk.Label(frame, 
                 text="Calculate Discount",
                 font=("Helvetica", 13, "bold")).grid(row = 1, column =0, columnspan = 3, pady = 10)
        
        form = tk.Frame(frame)
        form.grid(row = 2, column = 1, sticky = "n", padx = (0, 80))
        form.grid_columnconfigure(0, weight = 0)
        form.grid_columnconfigure(1, weight = 1)
        form.rowconfigure(5, weight = 1)
        
        tk.Label(form, text="CategoryID: ").grid(row = 2, column = 0, columnspan = 1, sticky = "e", padx=(0,6), pady = 5)
        self.toi_7_CategoryID = ttk.Entry(form, width=30)
        self.toi_7_CategoryID.grid(row = 2, column =1 , columnspan = 2, pady = 5)
        
        tk.Label(form, text="Discount (%): ").grid(row = 3, column =0, columnspan = 1, sticky ="e", padx=(0,6), pady=5)
        self.toi_7_discount = ttk.Entry(form, width = 30)
        self.toi_7_discount.grid(row = 3, column = 1, columnspan = 2, pady =5)
        
        self.toi_7_Btn = ttk.Button(form, text = "Generate Report")
        self.toi_7_Btn.grid(row = 4, column = 0, columnspan = 2, pady = 5)
        
        columns = ("BookID", "Title", "Original_Price", "Discounted_Price")
        self.toi_7_tree= ttk.Treeview(form, columns = columns, show = "headings", height = 15)
        
        headings = {
            "BookID":   "BookID",
            "Title":    "Title",
            "Original_Price":   "Original Price",
            "Discounted_Price":     "Discounted Price"
            }
        for col in columns:
            self.toi_7_tree.heading(col, text = headings[col])
            self.toi_7_tree.column(col, width = 150)
        self.toi_7_tree.grid(row = 5, column =0, columnspan = 2, sticky="nsew", pady =10)
        
    def add_OrderLine_page(self):
        frame = tk.Frame(self.container)
        self.pages["toi_8"] = frame
        
        
        frame.grid_columnconfigure(0, weight = 1 )
        frame.grid_columnconfigure(1, weight =0)
        frame.grid_columnconfigure(2, weight = 1)
        
        self.add_BackBtn(frame)
        tk.Label(frame,
                 text = "Add Order Line",
                 font=("Helvetica", 13, "bold")).grid(row = 1, column =0, columnspan = 3, pady = 10)
        
        form = tk.Frame(frame)
        form.grid(row = 2, column = 1, sticky = "n", padx = (0, 80))
        form.grid_columnconfigure(0, weight = 0)
        form.grid_columnconfigure(1, weight = 1)
      
        
        fields = [
            ("OrderID: ", "toi_8_ShopOrderID"),
            ("BookID", "toi_8_BookID"),
            ("Quantity", "toi_8_quantity"),
            ("Unit Selling Price", "toi_8_unitsellingprice")
            ]
        for i , (label, attr) in enumerate(fields):
            tk.Label(form, text= label).grid(row = i+2, column = 0, columnspan = 1, sticky = "e", padx=(0,6), pady=5)
            entry = ttk.Entry(form, width =30)
            entry.grid(row = i+2, column = 1, columnspan = 2, pady = 5)
            setattr(self, attr, entry)
            
        self.toi_8_Btn = ttk.Button(form, text="Add Order Line")
        self.toi_8_Btn.grid(row =6, column = 0, columnspan = 2, pady=10)
        
        self.toi_8_Message = tk.Label(frame, text=" ",font=("Helvetica", 10))
        self.toi_8_Message.grid(row = 7, column =0, columnspan = 3, pady=5)
        
    def dispatch_Order_page(self):
        frame = tk.Frame(self.container)
        self.pages["toi_9"] = frame
        
        frame.grid_columnconfigure(0, weight = 1 )
        frame.grid_columnconfigure(1, weight =0)
        frame.grid_columnconfigure(2, weight = 1)
        
        self.add_BackBtn(frame)
        tk.Label(frame,
                 text="Dispatch Order",
                 font=("Helvetica", 13, "bold")).grid(row = 1, column =0, columnspan = 3, pady = 10)
        
        form = tk.Frame(frame)
        form.grid(row = 2, column = 1, sticky = "n", padx = (0, 80))
        form.grid_columnconfigure(0, weight = 0)
        form.grid_columnconfigure(1, weight = 1)
        
        tk.Label(form, text="Shop Order ID: ").grid(row = 2, column = 0, columnspan=1, sticky="e", padx=(0,6), pady=5)
        self.toi_9_ShopOrderId =ttk.Entry(form, width =30)
        self.toi_9_ShopOrderId.grid(row=2, column = 1, columnspan =2, pady = 5)
        
        self.toi_9_Btn = ttk.Button(form, text="Dispatch Order")
        self.toi_9_Btn.grid(row =6, column = 0, columnspan = 2, pady=10)
        
        self.toi_9_Message = tk.Label(frame, text=" ",font=("Helvetica", 10))
        self.toi_9_Message.grid(row = 7, column =0, columnspan = 3, pady=5)
    

#for testing purposes 
"""
if __name__ == "__main__":
    root= tk.Tk()
    root.title("RoyalReeds-Test")
    root.geometry("1400x600")
    app = MainView(root)
    root.mainloop()
        
 """       
        
        
    
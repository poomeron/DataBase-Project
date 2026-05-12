#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue May  5 19:18:44 2026

@author: cameron
"""

import psycopg2
from tkinter import messagebox
from view import MainView
from database import db_TransactionOfInterest

class AppController:
    
    def __init__(self, root):
        self.db = db_TransactionOfInterest()
        self.view = MainView(root)
        self.wire_buttons()
        
        
        
    def wire_buttons(self):
        #this method wires all the buttons to the database
        
        self.view.toi_1_btn.config(command= self.addCategory)
        self.view.toi_2_btn.config(command= self.deleteCategory)
        self.view.toi_3_Btn.config(command = self.booksByCategory)
        self.view.toi_4_btn.config(command = self.ordersByPublisher)
        self.view.toi_5_btn.config(command = self.orderHistory)
        self.view.toi_6_Btn.config(command = self.salesRepPerformance)
        self.view.toi_7_Btn.config(command = self.discount)
        self.view.toi_8_Btn.config(command = self.addOrderLine)
        self.view.toi_9_Btn.config(command = self.dispatchOrder)

        
    def populate_tree(self, tree, rows):
        tree.delete(*tree.get_children())
        for row in rows:
            tree.insert("", "end", values = row)
            
    def addCategory(self):
        categoryID = self.view.toi_1_CategoryID.get().strip()
        name = self.view.toi_1_Name.get().strip()
        categoryType = self.view.toi_1_CategoryType.get().strip()
        
        if not categoryID or not name or not categoryType:
            self.view.toi_1_Message.config(text="Please Fill in all fields", fg = "orange")
            return
        
        try: 
            self.db.insert_category(categoryID, name, categoryType)
            self.view.toi_1_Message.config(text=f"Category '{name}' inserted succesfully!", fg = "green")
        
        except psycopg2.Error as e:
            self.view.toi_1_Message.config(text=f"Error {e}", fg = "red")
            
    def deleteCategory(self):
        categoryID = self.view.toi_2_CategoryID.get().strip()
        
        if not categoryID:
            self.view.toi_2_Message.config(text="Please enter a CategoryID", fg ="Orange")
            
            return
        
        confirm = messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete Category ID {categoryID}?")
        if not confirm:
            return
        
        try:
            self.db.delete_category(categoryID)
            self.view.toi_2_Message.config(text=f"Category ID {categoryID} deleted succesfully.", fg="green")
        except psycopg2.Error as e:
            self.view.toi_2_Message.config(text=f"Error: {e}", fg="red")
            
            
    def booksByCategory(self):
        try:
            rows = self.db.get_books_per_category()
            self.populate_tree(self.view.toi_3_tree, rows)
        except psycopg2.Error as e:
            messagebox.showerror("Error", str(e))
            
            
    def ordersByPublisher(self):
        publisherName = self.view.toi_4_PublisherName.get().strip()
        if not publisherName:
            messagebox.showwarning("Input Required", "Please enter a publisher name.")
            
            return
        try:
            rows = self.db.get_orders_by_Publisher(publisherName)
            self.populate_tree(self.view.toi_4_tree, rows)
        except psycopg2.Error as e:
            messagebox.showerror("Errro", str(e))
            
    def orderHistory(self):
        bookID = self.view.toi_5_bookID.get().strip()
        if not bookID:
            messagebox.showwarning("Input Required", "Please enter a Book ID.")
            
            return
        try:
            rows = self.db.get_Order_History(bookID)
            self.populate_tree(self.view.toi_5_tree, rows)
        except psycopg2.Error as e:
            messagebox.showerror("Error", str(e))
            
            
    
    def salesRepPerformance(self):
        start= self.view.toi_6_startdate.get().strip()
        end = self.view.toi_6_enddate.get().strip()
        
        if not start or not end:
            messagebox.showwarning("Input Required", "Please fill in both dates")
            return
        
        try:
            rows = self.db.get_Sales_Reps_Performance(start, end)
            self.populate_tree(self.view.toi_6_tree, rows)
        except psycopg2.Error as e:
            messagebox.showerror("Error", str(e))
            
    def discount(self):
        categoryID = self.view.toi_7_CategoryID.get().strip()
        priceDiscount = self.view.toi_7_discount.get().strip()
        if not categoryID or not priceDiscount:
            messagebox.showwarning("Input Required", "Please fill in both fields")
            return
        try:
            rows = self.db.get_discounted_prices(categoryID, priceDiscount)
            self.populate_tree(self.view.toi_7_tree, rows)
        except psycopg2.Error as e:
            messagebox.showerror("Error", str(e))
            
    def addOrderLine(self):
        shoporderID = self.view.toi_8_ShopOrderID.get().strip()
        bookID = self.view.toi_8_BookID.get().strip()
        quantity = self.view.toi_8_quantity.get().strip()
        unitsellingprice = self.view.toi_8_unitsellingprice.get().strip()
        
        if not shoporderID or not bookID or not quantity or not unitsellingprice:
            self.view.toi_8_Message.config(text="Please fill in all fields", fg = 'orange')
            return
        
        try:
            self.db.add_OrderLine(shoporderID, bookID, quantity, unitsellingprice)
            self.view.toi_8_Message.config(text=f"Orderline added to Order: {shoporderID}.", fg = "green")
        except psycopg2.Error as e:
           self.view.toi_8_Message.config(text=f"Error: {e}", fg= "red")
        
    def dispatchOrder(self):
        shopOrderID = self.view.toi_9_ShopOrderId.get().strip()
        if not shopOrderID:
            self.view.toi_9_Message.config(text = "Please Enter a Shop Order ID", fg = "orange")
            return
        confirm = messagebox.askyesno("Confirm Dispatch", f"Dispatch Order: {shopOrderID}, This cannot be undone")
        if not confirm:
            return
        try:
            self.db.update_order(shopOrderID)
            self.view.toi_9_Message.config(text = f"Order {shopOrderID}, dispatched succesfully", fg = "green")
        except psycopg2.Error as e:
            self.view.toi_9_Message.config(text=f"Error: {e}", fg="red")
            
                
    
    
        
        
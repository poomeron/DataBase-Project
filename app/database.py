#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat May  2 19:09:04 2026

@author: cameron
"""

import psycopg2

class db_TransactionOfInterest:
    
    def __init__(self):
        self.db_config = {
            "user" : "USERNAME",
            "password" : "Password",
            "host" : "SERVER",
            "port" : "5432",
            "database" : "DataBase"
            }
    
    
    
    def get_connection(self):
        return psycopg2.connect(**self.db_config) # ** unpacks the dictionary

    
    #TOI 1:
        
    def insert_category(self, categoryID, name, categoryType):
        conn = self.get_connection()
        cur = conn.cursor()
        
        cur.execute(
            """
            SET search_path TO CW2026_nam25ryu, Public;
            INSERT INTO Category(CategoryID, Name, CategoryType)
            VALUES(%s, %s, %s)
            """, 
            (categoryID, name, categoryType)
            
            )
        conn.commit()
        cur.close()
        conn.close()
    
    #TOI 2:
    
    def delete_category(self, categoryID):
        conn = self.get_connection()
        cur = conn.cursor()
        cur.execute(
            """
            SET search_path TO CW2026_nam25ryu, Public;
            DELETE FROM Category WHERE CategoryID = %s
            """, 
            (categoryID,)
            )
        conn.commit()
        cur.close()
        conn.close()
        
        
    #TOI 3 
    def get_books_per_category(self): 
        conn = self.get_connection()
        cur = conn.cursor()
        cur.execute(
            """
            SET search_path TO CW2026_nam25ryu, Public;
            SELECT Name,
                   CategoryType,
                   COUNT(BookID) AS "Total_books",
                   '£' || TO_CHAR(AVG(Price), 'fm999999.99') AS "Average_Price"
            FROM Category
                JOIN Book ON Book.CategoryID = Category.CategoryID
                GROUP BY Category.Name, CategoryType
            
            UNION ALL 
            
            SELECT 'Total' AS Category,
                   '' AS CategoryType,
                   COUNT(Title) AS "Number_of_Titles",
                   '£' || TO_CHAR(AVG(Price), 'fm999999.99') AS "Average_Price"
            FROM Category JOIN Book ON Book.CategoryID = Category.CategoryID
            ORDER BY Name
            """
            )
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return rows
    
    #TOI 4:
    
    def get_orders_by_Publisher(self, publisherName):
        conn = self.get_connection()
        cur = conn.cursor()
        cur.execute(
            """
            SET search_path TO CW2026_nam25ryu, Public;
            SELECT Publisher.Name,
                   Book.BookID,
                   Book.Title,
                   EXTRACT(Year FROM OrderDate) AS "Year",
                   EXTRACT(Month FROM OrderDate) AS "Month",
                   '£' || TO_CHAR(SUM(OrderValue), 'fm999999.99') AS "Total_Order_Value",
                   '£' || TO_CHAR(SUM(RetailValue), 'fm999999.99') AS "Total_Retail_Value",
                   SUM(Quantity) AS "Total_Quantity",
                   COUNT(ShopOrderID) AS "Total_Orders"
                   
            FROM OrderDetails
                JOIN Book ON Book.BookID = OrderDetails.BookID
                JOIN Publisher ON Publisher.PublisherID = Book.PublisherID
            
            WHERE Publisher.Name = %s
            GROUP BY EXTRACT(Year FROM OrderDate),
                     EXTRACT(Month FROM OrderDate),
                     Book.BookID,
                     Book.Title,
                     Publisher.Name
            ORDER BY EXTRACT(Year FROM OrderDate),
                     EXTRACT(Month FROM OrderDate)
            """,
            (publisherName,)
            )
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return rows
    
    #TOI 5
    def get_Order_History(self, bookID):
        conn = self.get_connection()
        cur = conn.cursor()
        cur.execute(
            """
            SET search_path TO CW2026_nam25ryu, Public;
            SELECT BookID,
                   OrderDate,
                   Title,
                   Price,
                   UnitSellingPrice,
                   '£' || TO_CHAR(SUM(OrderValue), 'fm999999.99') AS "Order_Value",
                   ShopName,
                   SUM(Quantity) AS "Quantity"
            FROM OrderDetails
            WHERE OrderDetails.BookID = %s
            GROUP BY BookID,
                     OrderDate,
                     Title,
                     Price,
                     UnitSellingPrice,
                     ShopName
            
            UNION ALL
            
            SELECT NULL,
                   NULL,
                   NULL,
                   NULL,
                   NULL,
                   '£' || TO_CHAR(SUM(OrderValue), 'fm999999.99') AS "Total_SellingValue",
                   NULL, 
                   SUM(Quantity) AS "Total_Quantity"
            FROM OrderDetails
            WHERE OrderDetails.BookID = %s
            
            ORDER BY OrderDate NULLS LAST
                
            """,
            (bookID, bookID)
            )
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return rows
    
    #TOI 6
    def get_Sales_Reps_Performance(self, start_date, end_date):
        conn = self.get_connection()
        cur = conn.cursor()
        cur.execute(
            """
            SET search_path TO CW2026_nam25ryu, Public;
            Select SalesRep.Name,
                   '£' || TO_CHAR(COALESCE(SUM(OrderValue), 0), 'fm999999.99') AS "Total_Order_Value",
                   COALESCE(SUM(Quantity), 0) AS "Quantity"
            FROM SalesRep
            LEFT JOIN OrderDetails ON SalesRep.Name = OrderDetails.SalesRepName AND OrderDate BETWEEN %s AND %s
            GROUP BY SalesRep.Name
            ORDER BY COALESCE(SUM(OrderValue),0) DESC
                   
            """,
            (start_date, end_date)
            )
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return rows
    
    # TOI 7
    
    def get_discounted_prices(self, categoryID, discount):
        conn= self.get_connection()
        cur = conn.cursor()
        cur.execute(
            """
            SET search_path TO CW2026_nam25ryu, Public;
            SELECT BookID,
                   Title,
                   '£' || TO_CHAR(Price, 'fm999999.99') AS "Original_Price",
                   '£' || TO_CHAR(Price - (Price * %s /100 ), 'fm999999.99') AS "Discounted_Price",
                   CategoryID,
                   PublisherID
            FROM Book WHERE CategoryID = %s
                   
            """,
            (discount, categoryID)
            )
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return rows
    
    #TOI 8
    def add_OrderLine(self, shopOrderID, bookID, quantity, unitsellingprice):
        conn = self.get_connection()
        cur = conn.cursor()
        cur.execute(
            """
            SET search_path TO CW2026_nam25ryu, Public;
            INSERT INTO OrderLine(ShopOrderID, BookID, Quantity, UnitSellingPrice)
            VALUES (%s, %s, %s, %s)
            """,
            (shopOrderID, bookID, quantity, unitsellingprice)
            )
        conn.commit()
        cur.close()
        conn.close()
        
    #TOI 9 
    
    def update_order(self, shopOrderID):
        conn = self.get_connection()
        cur = conn.cursor()
        cur.execute(
            """
            SET search_path TO CW2026_nam25ryu, Public;
            UPDATE ShopOrder
            SET Status = 'Dispatched'
            WHERE ShopOrderID = %s
            """,
            (shopOrderID,)
            )
        conn.commit()
        cur.close()
        conn.close()
    
# TOI 10 is the same as TOI 8 - it checks to see if the trigger works properly as it tries to add to an already
#dispatched order. 
        
        
        



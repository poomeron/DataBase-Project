#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue May  5 19:18:41 2026

@author: cameron
"""

import tkinter as tk
from controller import AppController

if __name__=="__main__":
    root= tk.Tk()
    root.title("RoyalReeds")
    root.geometry("1400x600")
    app = AppController(root)
    root.mainloop()
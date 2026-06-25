# File: main.py
import customtkinter as ctk
import tkinter as tk
from tkinter import filedialog
import numpy as np

# Try importing data libraries for advanced modules
try:
    import pandas as pd
    import matplotlib.pyplot as plt
    from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
except ImportError:
    print("Please install pandas and matplotlib to use Statistics and CSV views.")

from modules.dashboard import DashboardView
from modules.simple_calc import SimpleCalcView
from modules.scientific_calc import ScientificCalcView 
from modules.matrix_mod import MatrixSolverView
from modules.statistics_mod import StatisticsView
from modules.csv_analyzer import CSVAnalyzerView
from modules.currency_mod import CurrencyView
from modules.finance import FinanceView
from modules.converters import ConvertersView

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class AdvancedCalculatorApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("SmartCalc Pro - Modular Edition")
        self.geometry("1100x700")

        # Layout configuration
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        # Sidebar Navigation Frame
        self.sidebar_frame = ctk.CTkFrame(self, width=220, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
        self.sidebar_frame.grid_propagate(False)

        self.logo_label = ctk.CTkLabel(self.sidebar_frame, text="SmartCalc Pro", font=ctk.CTkFont(size=20, weight="bold"))
        self.logo_label.pack(pady=20, padx=10)

        # Dictionary to store navigation configuration
        self.modules = {
            "Dashboard": DashboardView,
            "Simple Calc": SimpleCalcView,
            "Scientific Calc": ScientificCalcView,
            "Matrix Solver": MatrixSolverView,
            "Statistics": StatisticsView,
            "CSV Analyzer": CSVAnalyzerView,
            "Currency": CurrencyView,
            "Finance": FinanceView,
            "Converters": ConvertersView
        }

        self.buttons = {}
        for name, view_class in self.modules.items():
            btn = ctk.CTkButton( self.sidebar_frame, text=name, anchor="w",corner_radius=8, command=lambda vc=view_class: self.switch_view(vc) )
            btn.pack(pady=5, padx=15, fill="x")
            self.buttons[name] = btn

        # ------------------ THEME CONTROLLER WIDGET ------------------
        self.theme_label = ctk.CTkLabel(self.sidebar_frame, text="Appearance Mode:", font=ctk.CTkFont(size=12, weight="bold"))
        self.theme_label.pack(padx=15, pady=(60, 2), anchor="w")

        self.theme_menu = ctk.CTkOptionMenu(
            self.sidebar_frame,
            values=["Dark", "Light", "System"],
            command=self.change_appearance_mode,
            corner_radius=8,
            fg_color="#34495e",
            button_color="#2c3e50"
        )
        self.theme_menu.pack(padx=15, pady=(0, 20), fill="x")
        self.theme_menu.set("Dark")
       
        self.current_view = None
        self.switch_view(DashboardView) # Default landing page

    def switch_view(self, view_class):
        """Cleans up the active layout frame and swaps in the selected view module."""
        if self.current_view is not None:
            self.current_view.destroy()
        
        self.current_view = view_class(self)
        self.current_view.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")

    def change_appearance_mode(self, new_mode):
        """Dispatches active theme string properties down to CustomTkinter engine wrapper."""
        ctk.set_appearance_mode(new_mode)

if __name__ == "__main__":
    app = AdvancedCalculatorApp()
    app.mainloop()
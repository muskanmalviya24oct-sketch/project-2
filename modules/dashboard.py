# File: modules/dashboard.py
import customtkinter as ctk
import datetime

class DashboardView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        
        # Configure layout weights for responsive window expanding
        self.grid_columnconfigure((0, 1, 2), weight=1)
        self.grid_rowconfigure((1, 2), weight=1)

        # ----------------------------------------------------
        # 1. TOP WELCOME PANEL BANNER
        # ----------------------------------------------------
        self.welcome_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.welcome_frame.grid(row=0, column=0, columnspan=3, padx=20, pady=20, sticky="nsew")
        
        self.title_lbl = ctk.CTkLabel(
            self.welcome_frame, 
            text="Welcome to SmartCalc Pro", 
            font=ctk.CTkFont(size=26, weight="bold")
        )
        self.title_lbl.pack(anchor="w", padx=10)
        
        current_time = datetime.datetime.now().strftime("%A, %B %d, %Y")
        self.date_lbl = ctk.CTkLabel(
            self.welcome_frame, 
            text=f"System Workspace Active • {current_time}", 
            font=ctk.CTkFont(size=13),
            text_color="gray"
        )
        self.date_lbl.pack(anchor="w", padx=10, pady=(2, 10))

        # ----------------------------------------------------
        # 2. MIDDLE METRIC METRIC CARDS (Columns 0, 1, 2)
        # ----------------------------------------------------
        # Card 1: Engine Status
        self.card_1 = ctk.CTkFrame(self, corner_radius=10)
        self.card_1.grid(row=1, column=0, padx=15, pady=15, sticky="nsew")
        self.create_card_contents(self.card_1, "⚙️ Core Engine", "v2.4.0", "Status: Operational", "#1f77b4")

        # Card 2: Network Live API Sync
        self.card_2 = ctk.CTkFrame(self, corner_radius=10)
        self.card_2.grid(row=1, column=1, padx=15, pady=15, sticky="nsew")
        self.create_card_contents(self.card_2, "🌍 Live Currency API", "Frankfurter", "Latency: Connected", "#2b719e")

        # Card 3: Data Library Status
        self.card_3 = ctk.CTkFrame(self, corner_radius=10)
        self.card_3.grid(row=1, column=2, padx=15, pady=15, sticky="nsew")
        self.create_card_contents(self.card_3, "📊 Data Analytics", "Pandas & NumPy", "Ready for CSV Data", "#2ca02c")

        # ----------------------------------------------------
        # 3. BOTTOM QUICK ACTION DESK / USER TIPS
        # ----------------------------------------------------
        self.tips_frame = ctk.CTkFrame(self, border_width=1, border_color="gray30")
        self.tips_frame.grid(row=2, column=0, columnspan=3, padx=20, pady=20, sticky="nsew")
        
        tips_title = ctk.CTkLabel(self.tips_frame, text="💡 Quick Tips for Beginners", font=ctk.CTkFont(size=16, weight="bold"))
        tips_title.pack(anchor="w", padx=20, pady=(15, 5))
        
        tips_text = (
            "• Statistics Module: Enter numbers separated by commas to see a visual chart matrix.\n"
            "• Currency Converter: Ensure your internet is connected to fetch real-time exchange rates.\n"
            "• CSV Analyzer: Upload standard comma-separated tabular sheets to generate automatic metrics.\n"
            "• Modular Framework: Easily expand this calculator layout by adding new layout files into the modules/ directory."
        )
        tips_lbl = ctk.CTkLabel(self.tips_frame, text=tips_text, justify="left", font=ctk.CTkFont(size=13))
        tips_lbl.pack(anchor="w", padx=25, pady=(5, 15))

    def create_card_contents(self, frame, title, value, status, accent_color):
        """Helper tool function to stamp out identical aesthetic design blocks safely."""
        accent_bar = ctk.CTkFrame(frame, height=4, fg_color=accent_color, corner_radius=0)
        accent_bar.pack(side="top", fill="x")
        
        t_lbl = ctk.CTkLabel(frame, text=title, font=ctk.CTkFont(size=14, weight="bold"), text_color="gray70")
        t_lbl.pack(pady=(15, 5), padx=15, anchor="w")
        
        v_lbl = ctk.CTkLabel(frame, text=value, font=ctk.CTkFont(size=22, weight="bold"))
        v_lbl.pack(pady=5, padx=15, anchor="w")
        
        s_lbl = ctk.CTkLabel(frame, text=status, font=ctk.CTkFont(size=12), text_color="gray50")
        s_lbl.pack(pady=(5, 15), padx=15, anchor="w")
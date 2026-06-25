# File: modules/finance.py
import customtkinter as ctk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np

class FinanceView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        
        # Heading Layout
        header_frame = ctk.CTkFrame(self, fg_color="transparent")
        header_frame.pack(pady=15, padx=20, fill="x")
        
        self.label = ctk.CTkLabel(header_frame, text="💰 Advanced Finance Calculator", font=ctk.CTkFont(size=22, weight="bold"))
        self.label.pack(side="left")

        # Global Currency Selector Dropdown
        self.lbl_curr = ctk.CTkLabel(header_frame, text="Currency Symbol:", font=ctk.CTkFont(weight="bold"))
        self.lbl_curr.pack(side="right", padx=(10, 0))
        
        # Supported currency representations
        self.currency_symbols = {"INR (₹)": "₹", "USD ($)": "$", "EUR (€)": "€", "GBP (£)": "£", "JPY (¥)": "¥"}
        self.currency_dropdown = ctk.CTkOptionMenu(
            header_frame, 
            values=list(self.currency_symbols.keys()), 
            command=self.update_currency_labels,
            width=100
        )
        self.currency_dropdown.pack(side="right", padx=10)
        self.currency_dropdown.set("INR (₹)")
        self.current_symbol = "₹"

        # Tabview to split EMI and Compound Interest tools
        self.tabview = ctk.CTkTabview(self)
        self.tabview.pack(fill="both", expand=True, padx=20, pady=10)
        
        self.tab_emi = self.tabview.add("Loan EMI Calculator")
        self.tab_ci = self.tabview.add("Compound Interest")

        # Visual Widget Holders
        self.emi_canvas_widget = None
        self.ci_canvas_widget = None

        # Initialize both interfaces
        self.setup_emi_ui()
        self.setup_ci_ui()
        
        # Render baseline calculations on startup
        self.calculate_emi()
        self.calculate_compound_interest()

    def update_currency_labels(self, selected_item):
        """Updates the active internal symbol tracking based on user choice."""
        self.current_symbol = self.currency_symbols[selected_item]
        self.calculate_emi()
        self.calculate_compound_interest()

    # ==================== LOAN EMI CALCULATOR ====================
    def setup_emi_ui(self):
        self.tab_emi.grid_columnconfigure(0, weight=1)
        self.tab_emi.grid_columnconfigure(1, weight=1)

        # Form Controls Panel
        form_frame = ctk.CTkFrame(self.tab_emi)
        form_frame.grid(row=0, column=0, padx=15, pady=15, sticky="nsew")

        ctk.CTkLabel(form_frame, text="Principal Amount:", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=15, pady=(15,2))
        self.emi_principal = ctk.CTkEntry(form_frame, placeholder_text="e.g. 50000")
        self.emi_principal.pack(fill="x", padx=15, pady=5)
        self.emi_principal.insert(0, "50000")

        ctk.CTkLabel(form_frame, text="Annual Interest Rate (%):", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=15, pady=(10,2))
        self.emi_rate = ctk.CTkEntry(form_frame, placeholder_text="e.g. 8.5")
        self.emi_rate.pack(fill="x", padx=15, pady=5)
        self.emi_rate.insert(0, "8.5")

        ctk.CTkLabel(form_frame, text="Loan Tenure (Years):", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=15, pady=(10,2))
        self.emi_tenure = ctk.CTkEntry(form_frame, placeholder_text="e.g. 5")
        self.emi_tenure.pack(fill="x", padx=15, pady=5)
        self.emi_tenure.insert(0, "5")

        # Action Trigger
        emi_btn = ctk.CTkButton(form_frame, text="Calculate Loan EMI", fg_color="#2b719e", command=self.calculate_emi)
        emi_btn.pack(fill="x", padx=15, pady=25)

        # Output Results Summary Box Panel
        self.emi_results_frame = ctk.CTkFrame(self.tab_emi)
        self.emi_results_frame.grid(row=0, column=1, padx=15, pady=15, sticky="nsew")
        
        self.lbl_emi_header = ctk.CTkLabel(self.emi_results_frame, text="Calculation Summary", font=ctk.CTkFont(size=16, weight="bold"))
        self.lbl_emi_header.pack(pady=15)

        self.lbl_monthly_emi = ctk.CTkLabel(self.emi_results_frame, text="Monthly EMI: --", font=ctk.CTkFont(size=14))
        self.lbl_monthly_emi.pack(anchor="w", padx=20, pady=5)

        self.lbl_total_interest = ctk.CTkLabel(self.emi_results_frame, text="Total Interest Payable: --", font=ctk.CTkFont(size=14))
        self.lbl_total_interest.pack(anchor="w", padx=20, pady=5)

        self.lbl_total_payment = ctk.CTkLabel(self.emi_results_frame, text="Total Amount Paid: --", font=ctk.CTkFont(size=14))
        self.lbl_total_payment.pack(anchor="w", padx=20, pady=5)

        # Plot frame underneath readings inside result panel
        self.emi_plot_frame = ctk.CTkFrame(self.emi_results_frame, fg_color="transparent")
        self.emi_plot_frame.pack(fill="both", expand=True, padx=10, pady=10)

    def calculate_emi(self):
        try:
            P = float(self.emi_principal.get().strip())
            annual_R = float(self.emi_rate.get().strip())
            years = float(self.emi_tenure.get().strip())
            if P <= 0 or years <= 0: return
        except ValueError:
            return

        r = (annual_R / 12) / 100
        n = years * 12

        if r == 0:
            emi = P / n
        else:
            emi = (P * r * ((1 + r) ** n)) / (((1 + r) ** n) - 1)

        total_payment = emi * n
        total_interest = max(0.0, total_payment - P)

        self.lbl_monthly_emi.configure(text=f"Monthly EMI: {self.current_symbol}{emi:,.2f}")
        self.lbl_total_interest.configure(text=f"Total Interest Payable: {self.current_symbol}{total_interest:,.2f}")
        self.lbl_total_payment.configure(text=f"Total Amount Paid: {self.current_symbol}{total_payment:,.2f}")

        if self.emi_canvas_widget is not None:
            self.emi_canvas_widget.destroy()

        fig, ax = plt.subplots(figsize=(4, 2.5), facecolor='#2b2b2b')
        ax.set_facecolor('#2b2b2b')
        
        slices = [P, total_interest]
        labels = ['Principal', 'Interest']
        colors = ['#2b719e', '#e67e22']
        
        wedges, texts, autotexts = ax.pie(
            slices, labels=labels, autopct='%1.1f%%', startangle=90,
            colors=colors, wedgeprops=dict(width=0.4, edgecolor='#2b2b2b'),
            textprops={'color': 'white', 'fontsize': 9}
        )

        emi_canvas = FigureCanvasTkAgg(fig, master=self.emi_plot_frame)
        self.emi_canvas_widget = emi_canvas.get_tk_widget()
        self.emi_canvas_widget.pack(fill="both", expand=True)
        emi_canvas.draw()
        plt.close(fig)

    # ==================== COMPOUND INTEREST ====================
    def setup_ci_ui(self):
        self.tab_ci.grid_columnconfigure(0, weight=1)
        self.tab_ci.grid_columnconfigure(1, weight=1)

        form_frame = ctk.CTkFrame(self.tab_ci)
        form_frame.grid(row=0, column=0, padx=15, pady=15, sticky="nsew")

        ctk.CTkLabel(form_frame, text="Principal Investment:", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=15, pady=(15,2))
        self.ci_principal = ctk.CTkEntry(form_frame, placeholder_text="e.g. 10000")
        self.ci_principal.pack(fill="x", padx=15, pady=5)
        self.ci_principal.insert(0, "10000")

        ctk.CTkLabel(form_frame, text="Annual Interest Rate (%):", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=15, pady=(10,2))
        self.ci_rate = ctk.CTkEntry(form_frame, placeholder_text="e.g. 6.0")
        self.ci_rate.pack(fill="x", padx=15, pady=5)
        self.ci_rate.insert(0, "6.0")

        ctk.CTkLabel(form_frame, text="Time Horizon (Years):", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=15, pady=(10,2))
        self.ci_years = ctk.CTkEntry(form_frame, placeholder_text="e.g. 10")
        self.ci_years.pack(fill="x", padx=15, pady=5)
        self.ci_years.insert(0, "10")

        ctk.CTkLabel(form_frame, text="Compounding Frequency:", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=15, pady=(10,2))
        self.ci_frequency = ctk.CTkOptionMenu(
            form_frame, 
            values=["Annually", "Semi-Annually", "Quarterly", "Monthly"],
            command=lambda _: self.calculate_compound_interest()
        )
        self.ci_frequency.pack(fill="x", padx=15, pady=5)
        self.ci_frequency.set("Monthly")

        # Action button trigger
        ci_btn = ctk.CTkButton(form_frame, text="Calculate Returns", fg_color="#2b719e", command=self.calculate_compound_interest)
        ci_btn.pack(fill="x", padx=15, pady=20)

        # Output Results Panel
        self.ci_results_frame = ctk.CTkFrame(self.tab_ci)
        self.ci_results_frame.grid(row=0, column=1, padx=15, pady=15, sticky="nsew")

        ctk.CTkLabel(self.ci_results_frame, text="Investment Breakdown", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=15)

        self.lbl_ci_future = ctk.CTkLabel(self.ci_results_frame, text="Future Value: --", font=ctk.CTkFont(size=14))
        self.lbl_ci_future.pack(anchor="w", padx=20, pady=5)

        self.lbl_ci_interest = ctk.CTkLabel(self.ci_results_frame, text="Total Interest Earned: --", font=ctk.CTkFont(size=14))
        self.lbl_ci_interest.pack(anchor="w", padx=20, pady=5)

        # Plot frame container for the growth trend line
        self.ci_plot_frame = ctk.CTkFrame(self.ci_results_frame, fg_color="transparent")
        self.ci_plot_frame.pack(fill="both", expand=True, padx=10, pady=10)

    def calculate_compound_interest(self):
        try:
            # Force layout reads clean and check for empty data entries safely
            p_str = self.ci_principal.get().strip()
            r_str = self.ci_rate.get().strip()
            t_str = self.ci_years.get().strip()
            
            if not p_str or not r_str or not t_str:
                return

            P = float(p_str)
            annual_R = float(r_str)
            t = float(t_str)
            
            if P <= 0 or t <= 0: 
                return
                
        except ValueError:
            return

        # Map dropdown frequencies to numeric periodic values (n)
        freq_map = {"Annually": 1, "Semi-Annually": 2, "Quarterly": 4, "Monthly": 12}
        n = freq_map.get(self.ci_frequency.get(), 12)
        
        # Calculate final results using standard compound interest formula: A = P * (1 + r/n)**(n*t)
        r_decimal = (annual_R / 100)
        future_value = P * ((1 + (r_decimal / n)) ** (n * t))
        interest_earned = max(0.0, future_value - P)

        # Update text metrics on display labels
        self.lbl_ci_future.configure(text=f"Future Value: {self.current_symbol}{future_value:,.2f}")
        self.lbl_ci_interest.configure(text=f"Total Interest Earned: {self.current_symbol}{interest_earned:,.2f}")

        # Clear out prior canvas plots safely before drawing a fresh one
        if self.ci_canvas_widget is not None:
            self.ci_canvas_widget.destroy()

        # Build year-by-year coordinates array for the matplotlib line graph trend
        years_range = np.linspace(0, t, num=max(2, int(t) + 1))
        balances = P * ((1 + (r_decimal / n)) ** (n * years_range))

        # Setup custom dark canvas stylesheet to blend with CustomTkinter frame layout
        fig, ax = plt.subplots(figsize=(4, 2.5), facecolor='#2b2b2b')
        ax.set_facecolor('#2b2b2b')
        
        # Render trend curve elements
        ax.plot(years_range, balances, color='#2b719e', linewidth=2.5, label='Total Value')
        ax.axhline(y=P, color='#e67e22', linestyle='--', linewidth=1.5, label='Principal')
        
        # Format axes styles cleanly
        ax.set_title("Wealth Growth Profile", color="white", fontsize=10, pad=10)
        ax.set_xlabel("Years Horizon", color="white", fontsize=8)
        ax.set_ylabel(f"Balance ({self.current_symbol})", color="white", fontsize=8)
        
        ax.tick_params(colors='white', labelsize=8)
        ax.grid(True, color='#444444', linestyle=':', alpha=0.6)
        ax.legend(facecolor='#2b2b2b', edgecolor='none', labelcolor='white', fontsize=7, loc='upper left')
        
        # Tight padding configuration adjustments
        fig.tight_layout()

        # Mount active plot canvas into the CustomTkinter UI holder frame panel
        ci_canvas = FigureCanvasTkAgg(fig, master=self.ci_plot_frame)
        self.ci_canvas_widget = ci_canvas.get_tk_widget()
        self.ci_canvas_widget.pack(fill="both", expand=True)
        ci_canvas.draw()
        plt.close(fig)
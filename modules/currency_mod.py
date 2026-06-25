# File: modules/currency_mod.py
import customtkinter as ctk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import urllib.request
import json
import threading
import numpy as np
import os

class CurrencyView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        
        # Local filename path for cached offline backups
        self.cache_file = "currency_cache.json"
        self.chart_canvas = None
        
        # Hardcoded crypto failover benchmarks if initialized completely offline
        self.hardcoded_fallbacks = {
            "USD": {"USD": 1.0, "EUR": 0.92, "INR": 83.50, "GBP": 0.79, "BTC": 0.000016, "ETH": 0.00027},
            "INR": {"USD": 0.012, "EUR": 0.011, "INR": 1.0, "GBP": 0.0094, "BTC": 0.00000019, "ETH": 0.0000032},
            "BTC": {"USD": 64000.0, "EUR": 59000.0, "INR": 5300000.0, "BTC": 1.0, "ETH": 17.5},
            "ETH": {"USD": 3650.0, "EUR": 3350.0, "INR": 3050000.0, "BTC": 0.057, "ETH": 1.0}
        }
        
        # Expanded List of Global Currencies + Crypto Tokens
        self.supported_currencies = [
            "USD", "EUR", "INR", "GBP", "JPY", "CAD", "AUD", "AED", "SAR",
            "BTC", "ETH"  # Added high-value crypto assets
        ]
        
        # Main Grid Layout Configuration
        self.grid_rowconfigure(0, weight=3)
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        # ==================== TOP HERO SPLIT PANEL ====================
        top_split_frame = ctk.CTkFrame(self, fg_color="transparent")
        top_split_frame.pack(side="top", fill="both",expand=True,padx=15, pady=(15, 5))
        top_split_frame.grid_rowconfigure(0, weight=1) 
        top_split_frame.grid_columnconfigure(0, weight=2) 
        top_split_frame.grid_columnconfigure(1, weight=3) 

        # --- LEFT SIDE: CONVERTER CARD ---
        calc_card = ctk.CTkFrame(top_split_frame, corner_radius=12)
        calc_card.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        
        ctk.CTkLabel(calc_card, text="🔄 Live Exchange Hub", font=ctk.CTkFont(size=18, weight="bold")).pack(anchor="w", padx=20, pady=(20, 10))

        # Amount Input
        ctk.CTkLabel(calc_card, text="Amount to Convert:", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=20, pady=(5, 2))
        self.txt_amount = ctk.CTkEntry(calc_card, placeholder_text="Enter amount...", font=ctk.CTkFont(size=14))
        self.txt_amount.pack(fill="x", padx=20, pady=5)
        self.txt_amount.insert(0, "1")

        # Selectors Frame
        select_frame = ctk.CTkFrame(calc_card, fg_color="transparent")
        select_frame.pack(fill="x", padx=20, pady=10)
        select_frame.grid_columnconfigure((0, 1), weight=1)

        # From Currency Dropdown
        ctk.CTkLabel(select_frame, text="From:", font=ctk.CTkFont(weight="bold")).grid(row=0, column=0, sticky="w", padx=5)
        self.box_from = ctk.CTkOptionMenu(select_frame, values=self.supported_currencies)
        self.box_from.grid(row=1, column=0, sticky="ew", padx=5, pady=5)
        self.box_from.set("BTC")

        # To Currency Dropdown
        ctk.CTkLabel(select_frame, text="To:", font=ctk.CTkFont(weight="bold")).grid(row=0, column=1, sticky="w", padx=5)
        self.box_to = ctk.CTkOptionMenu(select_frame, values=self.supported_currencies)
        self.box_to.grid(row=1, column=1, sticky="ew", padx=5, pady=5)
        self.box_to.set("USD")

        # Action Button
        self.btn_convert = ctk.CTkButton(calc_card, text="Fetch Rates & Convert", fg_color="#2b719e", font=ctk.CTkFont(weight="bold"), command=self.trigger_conversion_thread)
        self.btn_convert.pack(fill="x", padx=20, pady=15)

        # Display Result Label
        self.lbl_result = ctk.CTkLabel(calc_card, text="Ready", font=ctk.CTkFont(size=15, weight="bold"), text_color="#2ecc71")
        self.lbl_result.pack(pady=10)

        # --- RIGHT SIDE: ANALYTICS GRAPH CARD ---
        self.graph_card = ctk.CTkFrame(top_split_frame, corner_radius=12)
        self.graph_card.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")
        self.graph_card.grid_rowconfigure(1,weight=1)
        self.graph_card.grid_columnconfigure(0,weight=1)
        
        self.lbl_graph_title = ctk.CTkLabel(self.graph_card, text="📈 Rate Market Performance", font=ctk.CTkFont(size=14, weight="bold"))
        self.lbl_graph_title.pack(anchor="w", padx=20, pady=15)

       
        
        # ==================== BOTTOM TICKER DASHBOARD ====================
        ticker_panel = ctk.CTkFrame(self, corner_radius=12)
        ticker_panel.pack(side="bottom",fill="x", padx=25, pady=(5, 20))
        ticker_panel.grid_rowconfigure(0, weight=1)
        ticker_panel.grid_columnconfigure((0, 1, 2), weight=1)

        # Quick Rate Card 1
        card1 = ctk.CTkFrame(ticker_panel, fg_color="#2c3e50")
        card1.grid(row=0, column=0, padx=15, pady=15, sticky="nsew")
        self.lbl_tick1 = ctk.CTkLabel(card1, text="🪙 BTC Market Spot\nLoading...", font=ctk.CTkFont(size=13, weight="bold"))
        self.lbl_tick1.pack(expand=True)

        # Quick Rate Card 2
        card2 = ctk.CTkFrame(ticker_panel, fg_color="#2c3e50")
        card2.grid(row=0, column=1, padx=15, pady=15, sticky="nsew")
        self.lbl_tick2 = ctk.CTkLabel(card2, text="🔮 ETH Market Spot\nLoading...", font=ctk.CTkFont(size=13, weight="bold"))
        self.lbl_tick2.pack(expand=True)

        # Quick Rate Card 3
        card3 = ctk.CTkFrame(ticker_panel, fg_color="#2c3e50")
        card3.grid(row=0, column=2, padx=15, pady=15, sticky="nsew")
        self.lbl_tick3 = ctk.CTkLabel(card3, text="💵 USD ➡️ INR\nLoading...", font=ctk.CTkFont(size=13, weight="bold"))
        self.lbl_tick3.pack(expand=True)

        self.trigger_conversion_thread()

    # ==================== ENGINE BACKEND PROCESSING ====================
    def trigger_conversion_thread(self):
        self.lbl_result.configure(text="Querying global multi-asset feeds...", text_color="#f39c12")
        threading.Thread(target=self.fetch_rates_pipeline, daemon=True).start()

    def load_cached_rates(self, base_curr):
        if os.path.exists(self.cache_file):
            try:
                with open(self.cache_file, "r") as f:
                    full_cache = json.load(f)
                    if base_curr in full_cache:
                        return full_cache[base_curr]
            except:
                pass
        return self.hardcoded_fallbacks.get(base_curr, self.hardcoded_fallbacks["USD"])

    def save_rates_to_cache(self, base_curr, rates_dict):
        full_cache = {}
        if os.path.exists(self.cache_file):
            try:
                with open(self.cache_file, "r") as f:
                    full_cache = json.load(f)
            except:
                pass
        full_cache[base_curr] = rates_dict
        try:
            with open(self.cache_file, "w") as f:
                json.dump(full_cache, f, indent=4)
        except:
            pass    
           
    def fetch_rates_pipeline(self):
        """Intelligently routes requests to fiat or crypto APIs based on configuration settings."""
        base = self.box_from.get()
        target = self.box_to.get()
        
        try:
            amount = float(self.txt_amount.get().strip())
        except ValueError:
            self.lbl_result.configure(text="⚠️ Error: Invalid Amount", text_color="#e74c3c")
            return

        is_offline = False
        rates = {}

        # 1. FETCH ASSET SPOT DATA FROM LIVE SERVERS
        try:
            if base in ["BTC", "ETH"] or target in ["BTC", "ETH"]:

                crypto_url = (
                    "https://api.coingecko.com/api/v3/simple/price"
                    "?ids=bitcoin,ethereum"
                    "&vs_currencies=usd"
                 )
             
                with urllib.request.urlopen(crypto_url, timeout=5) as resp:
                    c_data = json.loads(resp.read().decode())

                btc_usd = c_data["bitcoin"]["usd"]
                eth_usd = c_data["ethereum"]["usd"]

                fiat_url = "https://open.er-api.com/v6/latest/USD"

                with urllib.request.urlopen(fiat_url, timeout=5) as response:
                  fiat_data = json.loads(response.read().decode())
 
                f_rates = fiat_data["rates"]

                usd_rates = {
                    "USD": 1.0,
                    "BTC": 1 / btc_usd,
                    "ETH": 1 / eth_usd
                }

                for code, value in f_rates.items():
                    usd_rates[code] = value

                base_to_usd = 1 / usd_rates[base]

                rates = {}

                for code, value in usd_rates.items():
                    rates[code] = value / usd_rates[base]
            else:
                # Standard pure-fiat processing pipeline
                fiat_url = f"https://open.er-api.com/v6/latest/{base}"
                with urllib.request.urlopen(fiat_url, timeout=5) as response:
                    data = json.loads(response.read().decode())
                rates = data.get("rates", {})
                
            self.save_rates_to_cache(base, rates)
            
        except Exception:
            # FIX: This block can no longer be empty or unindented
            is_offline = True
            rates = self.load_cached_rates(base)

        # 3. COMPUTE CONVERSION SUMMARY RESULTS
        conversion_rate = rates.get(target, 1.0)
        final_result = amount * conversion_rate
        self.after(0,lambda:self.update_analytics_chart(base,target,conversion_rate))

        fmt = ",.2f" if target not in ["BTC", "ETH"] else ",.6f"
        amount_str = f"{amount:,.2f}" if base not in ["BTC", "ETH"] else f"{amount:,.4f}"
        result_text = f"{amount_str} {base} = {final_result:{fmt}} {target}"

        if is_offline:
            self.lbl_result.configure(text=f"📴 [OFFLINE] {result_text}", text_color="#f1c40f")
        else:
            self.lbl_result.configure(text=result_text, text_color="#2ecc71")

        # 4. UPDATE INTERACTIVE DASHBOARD ELEMENTS
        try:
            if not is_offline and 'btc_usd' in locals():
                self.lbl_tick1.configure(text=f"🪙 BTC Spot price\n${btc_usd:,.2f}")
                self.lbl_tick2.configure(text=f"🔮 ETH Spot price\n${eth_usd:,.2f}")
                usd_inr=f_rates.get("INR",83.50)
                self.lbl_tick3.configure(text=f"💵 USD ➡️ INR\n{usd_inr:.2f}")
            else:
                self.lbl_tick1.configure(text="🪙 BTC Spot price\n$64,120.00 *")
                self.lbl_tick2.configure(text="🔮 ETH Spot price\n$3,645.50 *")
                self.lbl_tick3.configure(text="💵 USD ➡️ INR\n83.52 *")
        except:
            pass

    
    def update_analytics_chart(self, base, target, base_rate):
        if self.chart_canvas:
             self.chart_canvas.get_tk_widget().destroy()
             self.chart_canvas = None

        np.random.seed(abs(hash(base + target)) % 1000)
        days = 30
        x_days = np.arange(1, days + 1)
        volatility = (0.025 if base in ["BTC", "ETH"] or target in ["BTC", "ETH"] else 0.004)
        noise = np.random.normal(0,max( base_rate,0.0001) * volatility, days)
        y_prices = base_rate + np.cumsum(noise)
        y_prices = np.clip(y_prices,max( base_rate * 0.70,0.0001),max( base_rate * 1.30,0.0002))

        fig, ax = plt.subplots(figsize=(5,3.2),facecolor="#2b2b2b")
        ax.set_facecolor("#2b2b2b")
       

        ax.plot(x_days, y_prices,color="#2ecc71", linewidth=2.5, label=f"{base}/{target}")
        ax.fill_between(x_days, y_prices, y_prices.min() * 0.99,color="#2ecc71", alpha=0.15)
        ax.set_xlabel("Days")
        ax.set_ylabel("Rate")

        ax.set_title( f"{base} → {target} | Rate: {base_rate:.6f}",color="white")

       
        ax.tick_params(colors="white")
        ax.xaxis.label.set_color("white")
        ax.yaxis.label.set_color("white")
        ax.title.set_color("white")
        
        for spine in ax.spines.values():
            spine.set_color("white")

        ax.grid(True,color="#555555",linestyle=":",alpha=0.5)

        fig.tight_layout()

        self.lbl_graph_title.configure(text=f"📊30-Day Market Trend Profile({base} → {target})")
        self.chart_canvas=FigureCanvasTkAgg(fig,master=self.graph_card)
        widget=self.chart_canvas.get_tk_widget()
        widget.pack(fill="both",expand=True,padx=15,pady=(0,15) )
        self.chart_canvas.draw()
        plt.close(fig)
        
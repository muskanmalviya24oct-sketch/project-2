# File: modules/statistics_mod.py
import customtkinter as ctk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np

class StatisticsView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        
        # Split workspace: Inputs (Left), Graph (Right)
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=3)
        self.grid_rowconfigure(0, weight=1)

        # LEFT SIDE: Control Inputs Frame
        controls_frame = ctk.CTkFrame(self)
        controls_frame.grid(row=0, column=0, padx=15, pady=15, sticky="nsew")

        ctk.CTkLabel(controls_frame, text="🔢 Statistics Analyzer", font=ctk.CTkFont(size=18, weight="bold")).pack(pady=15)

        ctk.CTkLabel(controls_frame, text="Enter Data (commas):", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=15, pady=(10, 2))
        self.data_entry = ctk.CTkEntry(controls_frame, placeholder_text="e.g. 10,20,30,40")
        self.data_entry.pack(fill="x", padx=15, pady=5)
        self.data_entry.insert(0, "10,20,30,40")

        # Dynamic Chart Type Selector Dropdown Menu
        ctk.CTkLabel(controls_frame, text="Select Chart Type:", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=15, pady=(10, 2))
        self.chart_type_dropdown = ctk.CTkOptionMenu(
            controls_frame, 
            values=["Histogram Distribution", "Line Chart Progression", "Bar Chart Comparison"],
            command=lambda _: self.process_and_plot()
        )
        self.chart_type_dropdown.pack(fill="x", padx=15, pady=5)
        self.chart_type_dropdown.set("Histogram Distribution")

        plot_btn = ctk.CTkButton(controls_frame, text="Analyze & Plot", fg_color="#2b719e", command=self.process_and_plot)
        plot_btn.pack(fill="x", padx=15, pady=20)

        # Mathematical Metrics Display Board (Scrollable frame container)
        self.metrics_frame = ctk.CTkScrollableFrame(controls_frame, fg_color="transparent", height=220)
        self.metrics_frame.pack(fill="both", expand=True, padx=15, pady=10)

        self.lbl_count = ctk.CTkLabel(self.metrics_frame, text="Count: --", font=ctk.CTkFont(size=13))
        self.lbl_count.pack(anchor="w", pady=2)

        self.lbl_sum = ctk.CTkLabel(self.metrics_frame, text="Sum: --", font=ctk.CTkFont(size=13))
        self.lbl_sum.pack(anchor="w", pady=2)

        self.lbl_mean = ctk.CTkLabel(self.metrics_frame, text="Mean: --", font=ctk.CTkFont(size=13))
        self.lbl_mean.pack(anchor="w", pady=2)

        self.lbl_median = ctk.CTkLabel(self.metrics_frame, text="Median: --", font=ctk.CTkFont(size=13))
        self.lbl_median.pack(anchor="w", pady=2)

        self.lbl_mode = ctk.CTkLabel(self.metrics_frame, text="Mode: --", font=ctk.CTkFont(size=13))
        self.lbl_mode.pack(anchor="w", pady=2)

        self.lbl_min = ctk.CTkLabel(self.metrics_frame, text="Min: --", font=ctk.CTkFont(size=13))
        self.lbl_min.pack(anchor="w", pady=2)

        self.lbl_max = ctk.CTkLabel(self.metrics_frame, text="Max: --", font=ctk.CTkFont(size=13))
        self.lbl_max.pack(anchor="w", pady=2)

        self.lbl_range = ctk.CTkLabel(self.metrics_frame, text="Range: --", font=ctk.CTkFont(size=13))
        self.lbl_range.pack(anchor="w", pady=2)

        self.lbl_variance = ctk.CTkLabel(self.metrics_frame, text="Variance: --", font=ctk.CTkFont(size=13))
        self.lbl_variance.pack(anchor="w", pady=2)

        self.lbl_std = ctk.CTkLabel(self.metrics_frame, text="Std Dev: --", font=ctk.CTkFont(size=13))
        self.lbl_std.pack(anchor="w", pady=2)

        # RIGHT SIDE: Graph Visualizer Canvas Container
        self.graph_frame = ctk.CTkFrame(self)
        self.graph_frame.grid(row=0, column=1, padx=15, pady=15, sticky="nsew")
        
        self.canvas_widget = None
        self.process_and_plot() # Render default initialization distribution graph

    def process_and_plot(self):
        """Calculates statistics and draws the selected chart style inside dark mode."""
        raw_string = self.data_entry.get().strip()
        if not raw_string:
            return

        try:
            # Parse numeric sequences
            data = [float(x.strip()) for x in raw_string.split(",") if x.strip()]
            if len(data) == 0:
                return
        except ValueError:
            self.lbl_mean.configure(text="⚠️ Error: Invalid characters entered.")
            return

        # Core Mathematical Computations
        count_val = len(data)
        sum_val = np.sum(data)
        mean_val = np.mean(data)
        median_val = np.median(data)
        min_val = np.min(data)
        max_val = np.max(data)
        range_val = max_val - min_val
        variance_val = np.var(data)
        std_val = np.std(data)

        # Calculate Mode safely using a frequency map fallback
        try:
            vals, counts = np.unique(data, return_counts=True)
            mode_index = np.argmax(counts)
            if counts[mode_index] == 1 and len(data) > 1:
                mode_str = "No Mode"
            else:
                mode_str = f"{vals[mode_index]:,.2f}"
        except Exception:
            mode_str = "Error"

        # Update visible data readout displays on the interface panel
        self.lbl_count.configure(text=f"Count: {count_val}")
        self.lbl_sum.configure(text=f"Sum: {sum_val:,.2f}")
        self.lbl_mean.configure(text=f"Mean: {mean_val:,.2f}")
        self.lbl_median.configure(text=f"Median: {median_val:,.2f}")
        self.lbl_mode.configure(text=f"Mode: {mode_str}")
        self.lbl_min.configure(text=f"Min: {min_val:,.2f}")
        self.lbl_max.configure(text=f"Max: {max_val:,.2f}")
        self.lbl_range.configure(text=f"Range: {range_val:,.2f}")
        self.lbl_variance.configure(text=f"Variance: {variance_val:,.2f}")
        self.lbl_std.configure(text=f"Std Dev: {std_val:,.2f}")

        # Clear existing active canvas plots to avoid runtime memory leaks
        if self.canvas_widget is not None:
            self.canvas_widget.destroy()

        # Build Matplotlib Figure with Custom Dark UI Properties matching CustomTkinter
        fig, ax = plt.subplots(figsize=(6, 4.5), facecolor='#2b2b2b')
        ax.set_facecolor('#2b2b2b')

        # Read active target style matrix flag selection
        selected_chart = self.chart_type_dropdown.get()

        # Execute dedicated plotting structural generation loops
        if selected_chart == "Histogram Distribution":
            ax.hist(data, bins=min(5, len(set(data))), color='#2b719e', edgecolor='#1a4d6d', alpha=0.85)
            ax.set_title("Data Distribution Histogram", color='white', fontsize=12, fontweight='bold', pad=12)
        
        elif selected_chart == "Line Chart Progression":
            ax.plot(data, marker='o', color='#2b719e', linewidth=2.5, markersize=6, markerfacecolor='#e67e22')
            ax.set_title("Data Index Step Trend Line", color='white', fontsize=12, fontweight='bold', pad=12)
            ax.set_xlabel("Data Points Index", color='white')
        
        elif selected_chart == "Bar Chart Comparison":
            indices = np.arange(len(data))
            ax.bar(indices, data, color='#2b719e', edgecolor='#1a4d6d', width=0.6)
            ax.set_title("Data Value Frequency Comparison", color='white', fontsize=12, fontweight='bold', pad=12)
            ax.set_xticks(indices)
            ax.set_xticklabels([f"Item {i+1}" for i in indices])

        # Color Layout Design Configurations
        ax.tick_params(colors='white', labelsize=9)
        
        # Style Border Spines
        for spine in ax.spines.values():
            spine.set_color('#4a4a4a')
            
        ax.grid(True, linestyle='--', alpha=0.15, color='white')

        # Render Figure inside Tkinter Application Workspace Layout
        canvas = FigureCanvasTkAgg(fig, master=self.graph_frame)
        
        # FIXED LINE: Changed self.canvas_widget = canvas.get_tkwidget() to get_tk_widget()
        self.canvas_widget = canvas.get_tk_widget() 
        
        self.canvas_widget.pack(fill="both", expand=True, padx=10, pady=10)
        canvas.draw()
        plt.close(fig) # Prevent standalone backend window generation loops

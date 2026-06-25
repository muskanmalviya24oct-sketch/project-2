# File: modules/csv_analyzer.py
import customtkinter as ctk
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from tkinter import filedialog
from tkinter import ttk


class CSVAnalyzerView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        
        # Split page structure: Controls/Metrics (Left Panel), Spreadsheets (Right Panel)
        self.grid_columnconfigure(0, weight=2)
        self.grid_columnconfigure(1, weight=3)
        self.grid_rowconfigure(0, weight=1)

        self.df = None  # Storage track pointer for loaded pandas dataframes

        # ==================== LEFT PANEL: MANAGEMENT CONTROLS ====================
        left_panel = ctk.CTkScrollableFrame(self)
        left_panel.grid(row=0, column=0, padx=15, pady=15, sticky="nsew")

        ctk.CTkLabel(left_panel, text="📊 Advanced CSV Analyzer", font=ctk.CTkFont(size=20, weight="bold")).pack(pady=15)

        # File selection trigger button
        self.upload_btn = ctk.CTkButton(left_panel, text="📁 Upload CSV File", fg_color="#2b719e", command=self.load_csv_file)
        self.upload_btn.pack(pady=10, padx=20, fill="x")

        self.lbl_filename = ctk.CTkLabel(left_panel, text="No file selected", text_color="gray", font=ctk.CTkFont(slant="italic"))
        self.lbl_filename.pack(pady=2)

        # Dataset Information Box
        self.info_frame = ctk.CTkFrame(left_panel)
        self.info_frame.pack(fill="x", padx=20, pady=10)

        # Card Grid
        self.info_frame.grid_columnconfigure((0,1), weight=1)

        # Rows Card
        self.rows_card = ctk.CTkFrame(self.info_frame)
        self.rows_card.grid(row=0, column=0, padx=5, pady=5, sticky="ew")

        ctk.CTkLabel(self.rows_card,text="Rows",font=ctk.CTkFont(weight="bold")).pack(pady=(8,0))

        self.rows_value = ctk.CTkLabel(self.rows_card,text="0",font=ctk.CTkFont(size=20, weight="bold"))
        self.rows_value.pack(pady=(0,8))

        self.cols_card = ctk.CTkFrame(self.info_frame)
        self.cols_card.grid(row=0, column=1, padx=5, pady=5, sticky="ew")

        ctk.CTkLabel(self.cols_card,text="Columns",font=ctk.CTkFont(weight="bold")).pack(pady=(8,0))

        self.cols_value = ctk.CTkLabel(self.cols_card,text="0",font=ctk.CTkFont(size=20, weight="bold"))
        self.cols_value.pack(pady=(0,8))

        self.missing_card = ctk.CTkFrame(self.info_frame)
        self.missing_card.grid(row=1, column=0, padx=5, pady=5, sticky="ew")

        ctk.CTkLabel(self.missing_card,text="Missing",font=ctk.CTkFont(weight="bold")).pack(pady=(8,0))

        self.missing_value = ctk.CTkLabel(self.missing_card,text="0",font=ctk.CTkFont(size=20, weight="bold"))
        self.missing_value.pack(pady=(0,8))

        self.duplicate_card = ctk.CTkFrame(self.info_frame)
        self.duplicate_card.grid(row=1, column=1, padx=5, pady=5, sticky="ew")

        ctk.CTkLabel(self.duplicate_card,text="Duplicates",font=ctk.CTkFont(weight="bold")).pack(pady=(8,0))

        self.duplicate_value = ctk.CTkLabel(self.duplicate_card,text="0",font=ctk.CTkFont(size=20, weight="bold"))
        self.duplicate_value.pack(pady=(0,8))
        
        


        # Target column dropdown picker layout block
        ctk.CTkLabel(left_panel, text="Target Columns Filter:", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=20, pady=(15, 2))
        self.column_dropdown = ctk.CTkOptionMenu(left_panel, values=["Upload data first"], command=self.display_column_metrics)
        self.column_dropdown.pack(pady=5, padx=20, fill="x")

        ctk.CTkLabel(left_panel, text="Analysis Type:",font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=20, pady=(15,2))

        self.analysis_dropdown = ctk.CTkOptionMenu(left_panel,
            values=[
                "Statistics",
                "Missing Values",
                "Data Types",
                "Outliers",
                 "Correlation"
            ],
            command=self.run_analysis)

        self.analysis_dropdown.pack(padx=20,pady=5,fill="x")
        self.export_btn = ctk.CTkButton(left_panel,text="📄 Export Report",command=self.export_report)
        self.export_btn.pack(padx=20,pady=10, fill="x")

        # Descriptive metrics container window box text view
        ctk.CTkLabel(left_panel, text="Descriptive Statistics:", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=20, pady=(15, 2))
        self.stats_textbox = ctk.CTkTextbox(left_panel, height=450,font=ctk.CTkFont(family="Courier", size=12))
        self.stats_textbox.pack(pady=5, padx=20, fill="both", expand=True)
        self.stats_textbox.insert("0.0", "Upload a CSV file to view mathematical summary statistics properties matrix information items.")

        # ==================== RIGHT PANEL: GRID VIEW SPREADSHEETS ====================
        right_panel = ctk.CTkFrame(self)
        right_panel.grid(row=0, column=1, padx=15, pady=15, sticky="nsew")

        ctk.CTkLabel(right_panel, text="📋 Dataset Preview Rows (Spreadsheet Grid View)", font=ctk.CTkFont(size=15, weight="bold")).pack(pady=12)

        self.tabview = ctk.CTkTabview(right_panel)
        self.tabview.pack(fill="both", expand=True)

        self.tabview.add("Preview")
        self.tabview.add("Insights")
        self.tabview.add("Charts")
        

        self.preview_tab = self.tabview.tab("Preview")
        self.insight_tab = self.tabview.tab("Insights")
        self.chart_tab = self.tabview.tab("Charts")

        self.preview_info = ctk.CTkLabel(self.preview_tab,text="No data loaded",text_color="gray")

        self.preview_info.pack(pady=(5,0))

        # Treeview Frame
        self.tree_frame = ctk.CTkFrame(self.preview_tab)
        self.tree_frame.pack(fill="both",expand=True,padx=10,pady=10)

        # Treeview
        self.tree = ttk.Treeview( self.tree_frame,show="headings")

        # Treeview Style
        style = ttk.Style()
        style.configure("Treeview",rowheight=25)
        style.configure("Treeview.Heading", font=("Arial", 10, "bold"))

        # Vertical Scrollbar
        self.v_scroll = ttk.Scrollbar( self.tree_frame,orient="vertical",command=self.tree.yview)

        # Horizontal Scrollbar
        self. h_scroll = ttk.Scrollbar( self.tree_frame,orient="horizontal",command=self.tree.xview)

        self.tree.configure(yscrollcommand=self.v_scroll.set,xscrollcommand=self.h_scroll.set)

        
        self.h_scroll.pack(side="bottom",   fill="x")
        self.v_scroll.pack(side="right",fill="y")
        self.tree.pack(side="left",fill="both",expand=True)

        self.tree.pack_forget()
        self.v_scroll.pack_forget()
        self.h_scroll.pack_forget()

        self.insight_box = ctk.CTkTextbox(self.insight_tab)

        self.insight_box.pack(fill="both",expand=True,padx=10,pady=10)

        self.chart_frame = ctk.CTkFrame(self.chart_tab)
        self.chart_frame.pack(fill="both",expand=True,padx=10, pady=10)
   
   
    def load_csv_file(self):
        """Triggers local file system pickers to target and read active CSV files cleanly into memory."""
        file_path = filedialog.askopenfilename(filetypes=[("CSV Files", "*.csv")])
        if not file_path:
            return

        try:
            # Read dataframe baseline elements via pandas layout parser engines
            self.df = pd.read_csv(file_path)

            rows = self.df.shape[0]
            cols = self.df.shape[1]

            missing = self.df.isnull().sum().sum()
            duplicates = self.df.duplicated().sum()
            missing_percent = (missing /(rows * cols)) * 100

            duplicate_percent = ( duplicates / rows) * 100

            

            self.rows_value.configure(text=f"{rows:,}")
            self.cols_value.configure(text= str(cols))

            self.missing_value.configure(text=str(missing))
            self.duplicate_value.configure( text= str(duplicates))
            
            filename = file_path.split("/")[-1]
            self.lbl_filename.configure(text=f"Active: {filename}", text_color="#1e8449")

            # Extract numeric headers track streams to populate dynamic filtering choices
            numeric_cols = self.df.select_dtypes(include=['number']).columns.tolist()
            if numeric_cols:
                self.column_dropdown.configure(values=numeric_cols)
                self.column_dropdown.set(numeric_cols[0])
                self.display_column_metrics(numeric_cols[0])
            else:
                self.column_dropdown.configure(values=["No numeric data columns found"])
                self.column_dropdown.set("No numeric data columns found")

            # Draw the live spreadsheet data grid interface
            self.preview_info.configure(text=f"Showing first 100 rows and {len(self.df.columns)} columns")
           
            self.h_scroll.pack(side="bottom", fill="x")
            self.v_scroll.pack(side="right", fill="y")
            self.tree.pack(side="left", fill="both",expand=True)

            self.render_spreadsheet_grid()
            self.generate_insights()
            self.generate_chart(numeric_cols[0])

        except Exception as e:
            self.stats_textbox.delete("0.0", "end")
            self.stats_textbox.insert("0.0", f"⚠️ Critical Parse Error: Unable to read file content metrics. Detail track lines:\n\n{str(e)}")

    def display_column_metrics(self, selected_column):
        """Computes statistical variables based on targeted filtering changes mapping actions."""
        if self.df is None or selected_column not in self.df.columns:
            return

        # Fetch series data matrices and run descriptive calculations
        summary = self.df[selected_column].describe()
        
        # Format the series summary out into beautiful text parameters
        formatted_output = f"📊 Summary Statistics for: {selected_column}\n" + "="*45 + "\n\n"
        for index, value in summary.items():
            formatted_output += f" • {index.capitalize():<12} : {value:,.4f}\n"

        self.stats_textbox.delete("0.0", "end")
        self.stats_textbox.insert("0.0", formatted_output)

        self.generate_chart(selected_column)

    def run_analysis(self, analysis_type):

         if self.df is None:
              return

         if analysis_type == "Missing Values":

             result = self.df.isnull().sum()

             output = "Missing Values Report\n\n"

             for col, val in result.items():
                 output += f"{col} : {val}\n"

             self.stats_textbox.delete("0.0","end")
             self.stats_textbox.insert("0.0", output)

         elif analysis_type == "Data Types":

             output = "Column Data Types\n\n"

             for col in self.df.columns:
                output += f"{col} : {self.df[col].dtype}\n"

             self.stats_textbox.delete("0.0","end")
             self.stats_textbox.insert("0.0", output) 
         elif analysis_type == "Statistics":

              selected_column = self.column_dropdown.get()

              if selected_column in self.df.columns:
                  self.display_column_metrics(selected_column) 
         elif analysis_type == "Outliers":

             selected_column = self.column_dropdown.get()

             if selected_column not in self.df.columns:
              return

             data = self.df[selected_column].dropna()

             Q1 = data.quantile(0.25)
             Q3 = data.quantile(0.75)

             IQR = Q3 - Q1

             lower_bound = Q1 - 1.5 * IQR
             upper_bound = Q3 + 1.5 * IQR

             outliers = data[
                (data < lower_bound) |
                (data > upper_bound)
            ]

             output = (
                  f"📊 Outlier Analysis : {selected_column}\n"
                  + "=" * 40 + "\n\n"
                  + f"Q1 : {Q1:.2f}\n"
                  + f"Q3 : {Q3:.2f}\n"
                  + f"IQR : {IQR:.2f}\n\n"
                  + f"Lower Bound : {lower_bound:.2f}\n"
                  + f"Upper Bound : {upper_bound:.2f}\n\n"
                  + f"Outliers Found : {len(outliers)}\n"
             )
             output += "\nFirst 10 Outliers:\n\n"

             for value in outliers.head(10):
                 output += f"{value}\n"

             self.stats_textbox.delete("0.0", "end")
             self.stats_textbox.insert("0.0", output)  

         elif analysis_type == "Correlation":

            numeric_df = self.df.select_dtypes(include=["number"])

            if len(numeric_df.columns) < 2:

                self.stats_textbox.delete("0.0","end")
                self.stats_textbox.insert("0.0","Need at least 2 numeric columns")
                return

            self.generate_heatmap()  
  
  
    def generate_insights(self):

        rows, cols = self.df.shape

        missing = self.df.isnull().sum().sum()

        insights = f"""
        Dataset Insights

        • Total Rows : {rows}

        • Total Columns : {cols}

        • Missing Values : {missing}

        • Duplicate Rows : {self.df.duplicated().sum()}

        RECOMMENDATIONS

        • Review missing values before modelling

        • Remove duplicate rows if required

        • Verify data quality

        • Check correlations between features
        """       

        self.insight_box.delete("0.0","end")
        self.insight_box.insert("0.0", insights)

    def generate_chart(self,column_name):

        if self.df is None:
           return

        # old charts remove
        for widget in self.chart_frame.winfo_children():
            widget.destroy()

        column = column_name
        fig, ax = plt.subplots(figsize=(6,4))

        if self.df[column].nunique() <= 10:

            counts = self.df[column].value_counts()

            ax.bar(counts.index.astype(str),counts.values )

            ax.set_title(f"{column.replace('_',' ')} Frequency" )

        else:

           self.df[column].hist(bins=20, ax=ax)

           ax.set_title(f"{column.replace('_',' ')} Distribution")

        canvas = FigureCanvasTkAgg(fig,master=self.chart_frame)

        canvas.draw()

        canvas.get_tk_widget().pack(fill="both",expand=True)    
    
    def generate_heatmap(self):

        for widget in self.chart_frame.winfo_children():
            widget.destroy()



        corr = self.df.select_dtypes(include=["number"]).corr()

        # Limit very large heatmaps
        if len(corr.columns) > 15:
            corr = corr.iloc[:15, :15]

        fig, ax = plt.subplots(figsize=(12,8))

        sns.heatmap(corr,annot=False,cmap="coolwarm", linewidths=0.5,ax=ax)

        ax.set_title( "Correlation Heatmap")

        plt.xticks(rotation=90,fontsize=8)
        plt.yticks(rotation=0,fontsize=8)

        plt.tight_layout()

        canvas = FigureCanvasTkAgg(fig,master=self.chart_frame)

        canvas.draw()

        canvas.get_tk_widget().pack(fill="both",expand=True)

    def export_report(self):

        if self.df is None:
          return

        file_path = filedialog.asksaveasfilename(defaultextension=".txt",filetypes=[("Text Files", "*.txt")])

        if not file_path:
           return

        report = f"""
    Dataset Report
    Rows : {self.df.shape[0]}
    Columns : {self.df.shape[1]}

    Missing Values :
    {self.df.isnull().sum()}

    Duplicates :
    {self.df.duplicated().sum()}
    """

        with open(file_path,"w",encoding="utf-8") as file:
         file.write(report)
    

    def render_spreadsheet_grid(self):

         if self.df is None:
            return

         # Clear old data
         self.tree.delete(*self.tree.get_children())

         # Columns
         columns = list(self.df.columns[:10])

         self.tree["columns"] = columns

         for col in columns:

              self.tree.heading(col,text=col)

              self.tree.column( col,width=220,minwidth=180,anchor="center")

         # First 100 rows only
         preview_df = self.df[columns].head(100)

         for _, row in preview_df.iterrows():

             self.tree.insert("","end",values=list(row))
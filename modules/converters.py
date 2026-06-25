# File: modules/converters_mod.py
import customtkinter as ctk

class ConvertersView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        
        # Heading
        self.label = ctk.CTkLabel(self, text="📏 Advanced Multi-Unit Converter", font=ctk.CTkFont(size=22, weight="bold"))
        self.label.pack(pady=20)

        # Dictionary containing conversion data rules relative to a baseline unit
        self.conversion_matrix = {
            "Length (Base: Meter)": {
                "Meter": 1.0,
                "Kilometer": 1000.0,
                "Centimeter": 0.01,
                "Millimeter": 0.001,
                "Mile": 1609.34,
                "Yard": 0.9144,
                "Foot": 0.3048,
                "Inch": 0.0254
            },
            "Weight (Base: Kilogram)": {
                "Kilogram": 1.0,
                "Gram": 0.001,
                "Milligram": 0.000001,
                "Pound (lb)": 0.45359237,
                "Ounce (oz)": 0.028349523
            },
            "Digital Data (Base: Byte)": {
                "Byte (B)": 1.0,
                "Kilobyte (KB)": 1024.0,
                "Megabyte (MB)": 1024.0 ** 2,
                "Gigabyte (GB)": 1024.0 ** 3,
                "Terabyte (TB)": 1024.0 ** 4
            },
            "Temperature": {
                "Celsius": "C",
                "Fahrenheit": "F",
                "Kelvin": "K"
            }
        }

        # 1. Category Selector Selector Layout Frame
        cat_frame = ctk.CTkFrame(self)
        cat_frame.pack(pady=10, padx=40, fill="x")
        
        self.lbl_cat = ctk.CTkLabel(cat_frame, text="Select Category:", font=ctk.CTkFont(weight="bold"))
        self.lbl_cat.grid(row=0, column=0, padx=10, pady=10, sticky="w")
        
        categories = list(self.conversion_matrix.keys())
        self.cat_dropdown = ctk.CTkOptionMenu(cat_frame, values=categories, command=self.update_unit_dropdowns)
        self.cat_dropdown.grid(row=0, column=1, padx=10, pady=10, sticky="ew")

        # 2. Input Value Layout Frame
        input_frame = ctk.CTkFrame(self)
        input_frame.pack(pady=10, padx=40, fill="x")

        self.lbl_amount = ctk.CTkLabel(input_frame, text="Value to Convert:")
        self.lbl_amount.pack(side="left", padx=10, pady=10)
        
        self.value_entry = ctk.CTkEntry(input_frame, placeholder_text="e.g. 100")
        self.value_entry.pack(side="left", padx=10, pady=10, fill="x", expand=True)
        self.value_entry.insert(0, "1")

        # 3. Unit Selectors Layout Frame
        select_frame = ctk.CTkFrame(self)
        select_frame.pack(pady=10, padx=40, fill="x")

        self.lbl_from = ctk.CTkLabel(select_frame, text="From Unit:")
        self.lbl_from.grid(row=0, column=0, padx=10, pady=10, sticky="w")
        
        self.from_dropdown = ctk.CTkOptionMenu(select_frame, values=[])
        self.from_dropdown.grid(row=0, column=1, padx=10, pady=10, sticky="ew")

        self.lbl_to = ctk.CTkLabel(select_frame, text="To Unit:")
        self.lbl_to.grid(row=0, column=2, padx=10, pady=10, sticky="w")
        
        self.to_dropdown = ctk.CTkOptionMenu(select_frame, values=[])
        self.to_dropdown.grid(row=0, column=3, padx=10, pady=10, sticky="ew")

        # 4. Action Trigger Button
        self.convert_btn = ctk.CTkButton(self, text="Run Conversion Math", fg_color="#2b719e", command=self.execute_conversion)
        self.convert_btn.pack(pady=20)

        # 5. Output Panel Label View Window
        self.result_label = ctk.CTkLabel(self, text="Result will appear here.", font=ctk.CTkFont(size=18, weight="bold"))
        self.result_label.pack(pady=20)

        # Populate baseline options on initialization startup
        self.cat_dropdown.set(categories[0])
        self.update_unit_dropdowns(categories[0])

    def update_unit_dropdowns(self, selected_category):
        """Dynamically re-populates drop options when user targets a new conversion scope."""
        units = list(self.conversion_matrix[selected_category].keys())
        
        self.from_dropdown.configure(values=units)
        self.to_dropdown.configure(values=units)
        
        self.from_dropdown.set(units[0])
        self.to_dropdown.set(units[1] if len(units) > 1 else units[0])

    def execute_conversion(self):
        """Processes conversion logic based on selected units and input value."""
        raw_val = self.value_entry.get().strip()
        category = self.cat_dropdown.get()
        from_unit = self.from_dropdown.get()
        to_unit = self.to_dropdown.get()

        if not raw_val:
            self.result_label.configure(text="⚠️ Error: Input line is empty.")
            return

        try:
            val = float(raw_val)
        except ValueError:
            self.result_label.configure(text="⚠️ Error: Please enter valid numeric characters.")
            return

        # Special Case Exception: Complex Non-Linear Scalar Equations (Temperature)
        if category == "Temperature":
            result = self.convert_temperature(val, from_unit, to_unit)
        else:
            # Linear System Math via Scalar Baseline Multipliers 
            units_dict = self.conversion_matrix[category]
            value_in_base = val * units_dict[from_unit]
            result = value_in_base / units_dict[to_unit]

        self.result_label.configure(text=f"✨ {val:,} {from_unit} = {result:,} {to_unit}")

    def convert_temperature(self, value, from_unit, to_unit):
        """Transforms temperature metrics across isolated scientific linear scales."""
        if from_unit == to_unit:
            return value
            
        # Convert incoming metric standard scale directly to baseline platform Celsius
        if from_unit == "Fahrenheit":
            celsius = (value - 32) * 5/9
        elif from_unit == "Kelvin":
            celsius = value - 273.15
        else:
            celsius = value

        # Convert Celsius baseline element scale structure directly up into destination target metrics
        if to_unit == "Fahrenheit":
            return (celsius * 9/5) + 32
        elif to_unit == "Kelvin":
            return celsius + 273.15
        return celsius
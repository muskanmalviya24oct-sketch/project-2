import customtkinter as ctk

class SimpleCalcView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        
        # 1. Heading Component
        self.label = ctk.CTkLabel(
            self, 
            text="🔢 Standard Simple Calculator", 
            font=ctk.CTkFont(size=22, weight="bold")
        )
        self.label.pack(pady=(15, 5))

        # 2. Display Window Screen Box
        self.entry = ctk.CTkEntry(
            self, 
            font=ctk.CTkFont(size=26, weight="bold"), 
            justify="right", 
            height=55,
            corner_radius=12,
            border_color="#34495e"
        )
        self.entry.pack(pady=15, padx=30, fill="x")

        # 3. Layout Button Pad Grid Frame
        grid_frame = ctk.CTkFrame(self, fg_color="transparent")
        grid_frame.pack(pady=5, padx=30, fill="both", expand=True)

        # Configure columns and rows equally to keep alignment sharp
        for i in range(4):
            grid_frame.grid_columnconfigure(i, weight=1)
        for i in range(4):
            grid_frame.grid_rowconfigure(i, weight=1)

        # Professional Matrix Layout Grid Configuration
        buttons = [
            ('7', 0, 0), ('8', 0, 1), ('9', 0, 2), ('/', 0, 3),
            ('4', 1, 0), ('5', 1, 1), ('6', 1, 2), ('*', 1, 3),
            ('1', 2, 0), ('2', 2, 1), ('3', 2, 2), ('-', 2, 3),
            ('C', 3, 0), ('0', 3, 1), ('=', 3, 2), ('+', 3, 3)
        ]

        # Draw UI Button Elements Dynamically
        for text, row, col in buttons:
            # Theme Colors: Amber for clear, Blue for equals, Dark Slates for operators and keys
            if text == 'C':
                bg_color = "#d35400"
                hover_color = "#b04500"
            elif text == '=':
                bg_color = "#2b719e"
                hover_color = "#1f5375"
            elif text in ['+', '-', '*', '/']:
                bg_color = "#34495e"
                hover_color = "#2c3e50"
            else:
                bg_color = "#1c2833"
                hover_color = "#283747"

            btn = ctk.CTkButton(
                grid_frame, 
                text=text, 
                font=ctk.CTkFont(size=18, weight="bold"),
                fg_color=bg_color,
                hover_color=hover_color,
                corner_radius=15, # Makes the edges sleek and rounded
                command=lambda t=text: self.handle_press(t)
            )
            btn.grid(row=row, column=col, padx=6, pady=6, sticky="nsew")

    def handle_press(self, char):
        """Processes calculations and input validation rules cleanly."""
        current_text = self.entry.get()

        if char == 'C':
            self.entry.delete(0, 'end')
        elif char == '=':
            if not current_text:
                return
            try:
                # Direct safe mathematical processing
                result = eval(current_text, {"__builtins__": None}, {})
                
                # Strip trailing machine zeros for whole float results
                if isinstance(result, float) and result.is_integer():
                    result = int(result)
                    
                self.entry.delete(0, 'end')
                self.entry.insert(0, str(result))
            except Exception:
                self.entry.delete(0, 'end')
                self.entry.insert(0, "Error")
        else:
            self.entry.insert('end', char)
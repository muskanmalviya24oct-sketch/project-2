# File: modules/scientific_calc.py
import customtkinter as ctk
import math

class ScientificCalcView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        
        # Split main frame into Calc area (left) and History area (right)
        self.grid_columnconfigure(0, weight=3)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # LEFT SIDE: Calculator Layout
        calc_container = ctk.CTkFrame(self)
        calc_container.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")

        self.label = ctk.CTkLabel(calc_container, text="🧮 Advanced Scientific Calculator", font=ctk.CTkFont(size=22, weight="bold"))
        self.label.pack(pady=10)

        self.entry = ctk.CTkEntry(calc_container, font=ctk.CTkFont(size=24), justify="right", height=50)
        self.entry.pack(pady=15, padx=20, fill="x")

        grid_frame = ctk.CTkFrame(calc_container)
        grid_frame.pack(pady=5, padx=20, fill="both", expand=True)

        for i in range(5):
            grid_frame.grid_columnconfigure(i, weight=1)
        for i in range(7):
            grid_frame.grid_rowconfigure(i, weight=1)

        # Strict grid matrix alignment (Rows 0 to 6 with no gaps)
        buttons = [
            ('sin', 0, 0, 1, 1), ('cos', 0, 1, 1, 1), ('tan', 0, 2, 1, 1), ('log', 0, 3, 1, 1), ('ln', 0, 4, 1, 1),
            ('π', 1, 0, 1, 1), ('e', 1, 1, 1, 1), ('x²', 1, 2, 1, 1), ('√', 1, 3, 1, 1), ('^', 1, 4, 1, 1),
            ('(', 2, 0, 1, 1), (')', 2, 1, 1, 1), ('C', 2, 2, 1, 1), ('⌫', 2, 3, 1, 1), ('/', 2, 4, 1, 1),
            ('7', 3, 0, 1, 1), ('8', 3, 1, 1, 1), ('9', 3, 2, 1, 1), ('%',3, 3, 1, 1), ('*', 3, 4, 1, 1),
            ('4', 4, 0, 1, 1), ('5', 4, 1, 1, 1), ('6', 4, 2, 1, 1), ('!', 4, 3, 1, 1), ('-', 4, 4, 1, 1),
            ('1', 5, 0, 1, 1), ('2', 5, 1, 1, 1), ('3', 5, 2, 1, 1), ('00', 5, 3, 1, 1), ('+', 5, 4, 1, 1),
            ('0', 6, 0, 1, 1), ('.', 6, 1, 1, 1), ('=', 6, 2, 1, 3)
        ]

        for btn_data in buttons:
            if btn_data[0] is None:
                continue
            text, row, col, rowspan, colspan = btn_data

            if text in ['=', 'C', '⌫']:
                bg_color = "#d35400" if text == 'C' else ("#2b719e" if text == '=' else "#7f8c8d")
            elif text.isalpha() or text in ['√', 'π', 'e', 'x²', '^']:
                bg_color = "#2e4053"
            elif text in ['+', '-', '*', '/','%','!']:
                bg_color = "#34495e"
            else:
                bg_color = "#1c2833"

            btn = ctk.CTkButton(
                grid_frame, text=text, font=ctk.CTkFont(size=16, weight="bold"),
                fg_color=bg_color, command=lambda t=text: self.handle_press(t)
            )
            btn.grid(row=row, column=col, rowspan=rowspan, columnspan=colspan, padx=4, pady=4, sticky="nsew")

        # RIGHT SIDE: History Tracker Panel
        history_container = ctk.CTkFrame(self, width=250)
        history_container.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")
        history_container.grid_propagate(False)

        hist_label = ctk.CTkLabel(history_container, text="📜 History Log", font=ctk.CTkFont(size=16, weight="bold"))
        hist_label.pack(pady=10)

        # Scrollable panel for logs
        self.history_box = ctk.CTkScrollableFrame(history_container)
        self.history_box.pack(fill="both", expand=True, padx=10, pady=5)

        clear_btn = ctk.CTkButton(history_container, text="Clear Logs", fg_color="#c0392b", command=self.clear_history)
        clear_btn.pack(pady=10, padx=10, fill="x")

    def handle_press(self, char):
        current_text = self.entry.get()

        if char == 'C':
            self.entry.delete(0, 'end')
        elif char == '⌫':
            self.entry.delete(len(current_text) - 1, 'end')
        elif char == '%':
            self.entry.insert('end', '/100')  
        elif char == '!':
            self.entry.insert('end', '!')     
        elif char == '=':
            if not current_text:
                return
            try:
                expr = current_text.replace('^', '**').replace('π', str(math.pi)).replace('e', str(math.e)).replace('√', 'sqrt')
               
                if expr.endswith('!'):
                    number = int(expr[:-1])
                    result = math.factorial(number)

                    self.add_to_history(f"{current_text} = {result}")

                    self.entry.delete(0, 'end')
                    self.entry.insert(0, str(result))
                    return
                
                allowed_locals = {
                    'sin': lambda x: math.sin(math.radians(x)),
                    'cos': lambda x: math.cos(math.radians(x)),
                    'tan': lambda x: math.tan(math.radians(x)),
                    'log': math.log10, 'ln': math.log, 'sqrt': math.sqrt
                }
                
                result = eval(expr, {"__builtins__": None}, allowed_locals)
                if isinstance(result, float) and result.is_integer():
                    result = int(result)
                
                # Append to sidebar history tracker
                self.add_to_history(f"{current_text} = {result}")
                
                self.entry.delete(0, 'end')
                self.entry.insert(0, str(result))
            except Exception:
                self.entry.delete(0, 'end')
                self.entry.insert(0, "Error")
        elif char == 'x²':
            self.entry.insert('end', '^2')
        elif char in ['sin', 'cos', 'tan', 'log', 'ln', '√']:
            self.entry.insert('end', f"{char}(")
        else:
            self.entry.insert('end', char)

    def add_to_history(self, log_text):
        """Appends log text item blocks dynamically to scroll tracking interface."""
        log_btn = ctk.CTkButton(
            self.history_box, text=log_text, font=ctk.CTkFont(size=12),
            anchor="w", fg_color="transparent", text_color="#ecf0f1",
            hover_color="#34495e", command=lambda: self.restore_expression(log_text)
        )
        log_btn.pack(fill="x", pady=2)

    def restore_expression(self, log_text):
        """Clicking an old item inside history automatically reloads it onto input screen."""
        expression = log_text.split("=")[0].strip()
        self.entry.delete(0, 'end')
        self.entry.insert(0, expression)

    def clear_history(self):
        """Wipes active session log elements completely."""
        for widget in self.history_box.winfo_children():
            widget.destroy()
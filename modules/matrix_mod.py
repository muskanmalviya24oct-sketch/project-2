# File: modules/matrix_mod.py
import customtkinter as ctk
import numpy as np

class MatrixSolverView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        
        # Heading Layout
        header_frame = ctk.CTkFrame(self, fg_color="transparent")
        header_frame.pack(pady=15, padx=20, fill="x")
        
        self.label = ctk.CTkLabel(header_frame, text="🔢 Matrix & Linear Algebra Solver", font=ctk.CTkFont(size=22, weight="bold"))
        self.label.pack(side="left")

        # Tabview for organizing operations
        self.tabview = ctk.CTkTabview(self)
        self.tabview.pack(fill="both", expand=True, padx=20, pady=10)
        
        self.tab_arithmetic = self.tabview.add("Matrix Arithmetic")
        self.tab_solvers = self.tabview.add("Advanced Solvers")

        # Initialize UI Sub-sections
        self.setup_arithmetic_ui()
        self.setup_solvers_ui()

    # ==================== HELPER PARSER TOOLS ====================
    def parse_matrix_string(self, text_area):
        """Converts a user multi-line text input string safely into a NumPy float array."""
        raw_text = text_area.get("1.0", "end").strip()
        if not raw_text:
            raise ValueError("Input string matrix area is completely empty.")
        
        rows = []
        for line in raw_text.split("\n"):
            if not line.strip(): 
                continue
            # Handle comma separators or standard blank spacing tokens dynamically
            clean_line = line.replace(",", " ")
            row_numbers = [float(val) for val in clean_line.split()]
            rows.append(row_numbers)
            
        # Standardize matrix structures validation checks
        matrix = np.array(rows, dtype=float)
        if len(matrix.shape) != 2:
            raise ValueError("Inconsistent row sizing dimensions. Ensure perfect matrix alignments.")
        return matrix

    def format_matrix_output(self, matrix):
        """Formats numpy matrices back to clean multi-line display text strings."""
        if matrix.ndim == 1:
            return "[" + ", ".join(f"{val:,.4f}" for val in matrix) + "]"
        return "\n".join("   ".join(f"{val:,.4f}" for val in row) for row in matrix)

    # ==================== INTERFACE 1: MATRIX ARITHMETIC ====================
    def setup_arithmetic_ui(self):
        self.tab_arithmetic.grid_columnconfigure(0, weight=1)
        self.tab_arithmetic.grid_columnconfigure(1, weight=1)

        # Left Column Inputs Panel Frame
        inputs_frame = ctk.CTkFrame(self.tab_arithmetic)
        inputs_frame.grid(row=0, column=0, padx=15, pady=15, sticky="nsew")

        ctk.CTkLabel(inputs_frame, text="Matrix A (Space/Comma separated, Newline for rows):", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=15, pady=(10,2))
        self.txt_matrix_a = ctk.CTkTextbox(inputs_frame, height=120)
        self.txt_matrix_a.pack(fill="x", padx=15, pady=5)
        self.txt_matrix_a.insert("1.0", "1 2 3\n4 5 6\n7 8 9")

        ctk.CTkLabel(inputs_frame, text="Matrix B:", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=15, pady=(10,2))
        self.txt_matrix_b = ctk.CTkTextbox(inputs_frame, height=120)
        self.txt_matrix_b.pack(fill="x", padx=15, pady=5)
        self.txt_matrix_b.insert("1.0", "9 8 7\n6 5 4\n3 2 1")

        # Action Buttons Layout Frame Grid Control
        btn_frame = ctk.CTkFrame(inputs_frame, fg_color="transparent")
        btn_frame.pack(fill="x", padx=15, pady=15)
        btn_frame.grid_columnconfigure((0,1,2), weight=1)

        ctk.CTkButton(btn_frame, text="A + B", fg_color="#2b719e", command=lambda: self.run_arithmetic("+")).grid(row=0, column=0, padx=5, pady=5, sticky="ew")
        ctk.CTkButton(btn_frame, text="A - B", fg_color="#2b719e", command=lambda: self.run_arithmetic("-")).grid(row=0, column=1, padx=5, pady=5, sticky="ew")
        ctk.CTkButton(btn_frame, text="A × B (Dot)", fg_color="#2b719e", command=lambda: self.run_arithmetic("x")).grid(row=0, column=2, padx=5, pady=5, sticky="ew")
        

        # Right Column Outputs Output Logger
        self.out_arithmetic_frame = ctk.CTkFrame(self.tab_arithmetic)
        self.out_arithmetic_frame.grid(row=0, column=1, padx=15, pady=15, sticky="nsew")

        ctk.CTkLabel(self.out_arithmetic_frame, text="Arithmetic Log Output Results", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=15)
        self.txt_arithmetic_res = ctk.CTkTextbox(self.out_arithmetic_frame, state="disabled")
        self.txt_arithmetic_res.pack(fill="both", expand=True, padx=15, pady=15)

        ctk.CTkButton( self.out_arithmetic_frame,text="🗑 Clear Results", fg_color="#c0392b", hover_color="#a93226",command=self.clear_arithmetic_result).pack( fill="x", padx=15, pady=(0, 15))

    def clear_arithmetic_result(self):
        self.txt_arithmetic_res.configure(state="normal")
        self.txt_arithmetic_res.delete("1.0", "end")
        self.txt_arithmetic_res.configure(state="disabled")

    def run_arithmetic(self, operator):
        self.txt_arithmetic_res.configure(state="normal")
        self.txt_arithmetic_res.delete("1.0", "end")
        
        try:
            A = self.parse_matrix_string(self.txt_matrix_a)
            B = self.parse_matrix_string(self.txt_matrix_b)
            
            if operator == "+":
                result = A + B
            elif operator == "-":
                result = A - B
            elif operator == "x":
                result = np.dot(A, B)
                
            self.txt_arithmetic_res.insert("1.0", f"Resulting Matrix Block Target:\n\n{self.format_matrix_output(result)}")
        except Exception as e:
            self.txt_arithmetic_res.insert("1.0", f"❌ Input Validation Matrix Error:\n\n{str(e)}")
            
        self.txt_arithmetic_res.configure(state="disabled")

    
    # ==================== INTERFACE 2: ADVANCED SOLVERS ====================
    def setup_solvers_ui(self):
        self.tab_solvers.grid_columnconfigure(0, weight=1)
        self.tab_solvers.grid_columnconfigure(1, weight=1)

        # Advanced Inputs Panel 
        inputs_frame = ctk.CTkFrame(self.tab_solvers)
        inputs_frame.grid(row=0, column=0, padx=15, pady=15, sticky="nsew")

        ctk.CTkLabel(inputs_frame, text="Coefficient Matrix A (or Primary Target):", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=15, pady=(10,2))
        self.txt_solver_a = ctk.CTkTextbox(inputs_frame, height=120)
        self.txt_solver_a.pack(fill="x", padx=15, pady=5)
        self.txt_solver_a.insert("1.0", "2 1 -1\n-3 -1 2\n-2 1 2")

        ctk.CTkLabel(inputs_frame, text="Constants Vector B (Optional for solving Ax = B):", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=15, pady=(10,2))
        self.txt_solver_b = ctk.CTkTextbox(inputs_frame, height=60)
        self.txt_solver_b.pack(fill="x", padx=15, pady=5)
        self.txt_solver_b.insert("1.0", "8\n-11\n-3")

        # Action Buttons Layout Frame Configuration Grid Properties
        btn_frame = ctk.CTkFrame(inputs_frame, fg_color="transparent")
        btn_frame.pack(fill="x", padx=15, pady=15)
        btn_frame.grid_columnconfigure((0,1), weight=1)

        ctk.CTkButton(btn_frame, text="Det / Inverse / Rank", fg_color="#e67e22", command=self.run_matrix_properties).grid(row=0, column=0, padx=5, pady=5, sticky="ew")
        ctk.CTkButton(btn_frame, text="Solve System (Ax = B)", fg_color="#2b719e", command=self.run_system_solver).grid(row=0, column=1, padx=5, pady=5, sticky="ew")
        

        # Right Column Outputs Output Logger
        self.out_solvers_frame = ctk.CTkFrame(self.tab_solvers)
        self.out_solvers_frame.grid(row=0, column=1, padx=15, pady=15, sticky="nsew")

        ctk.CTkLabel(self.out_solvers_frame, text="Solver Processing Pipeline Metrics", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=15)
        self.txt_solvers_res = ctk.CTkTextbox(self.out_solvers_frame, state="disabled")
        self.txt_solvers_res.pack(fill="both", expand=True, padx=15, pady=15)

        ctk.CTkButton(self.out_solvers_frame, text="🗑 Clear Results", fg_color="#c0392b", hover_color="#a93226", command=self.clear_solver_result).pack( fill="x", padx=15, pady=(0, 15))

    def clear_solver_result(self):
        self.txt_solvers_res.configure(state="normal")
        self.txt_solvers_res.delete("1.0", "end")
        self.txt_solvers_res.configure(state="disabled")
    
    def run_matrix_properties(self):
        self.txt_solvers_res.configure(state="normal")
        self.txt_solvers_res.delete("1.0", "end")
        
        try:
            A = self.parse_matrix_string(self.txt_solver_a)
            rows, cols = A.shape
            
            summary_info = []
            summary_info.append(f"Dimensions Grid Size Structural Count: {rows}x{cols}")
            
            # Compute properties if square matrix configurations balance
            if rows == cols:
                det_val = np.linalg.det(A)
                summary_info.append(f"Determinant value metrics det(A): {det_val:,.4f}")
                
                if abs(det_val) > 1e-9:
                    inv_matrix = np.linalg.inv(A)
                    summary_info.append(f"\nInverted Inverse Multiplier Grid Matrix (A⁻¹):\n{self.format_matrix_output(inv_matrix)}")
                else:
                    summary_info.append("\nInverse Matrix: ❌ Singular Matrix Configuration (Determinant is 0).")
            else:
                summary_info.append("Determinant / Inverse metrics bypassed: Requires a square matrix structure.")

            rank_val = np.linalg.matrix_rank(A)
            summary_info.append(f"Matrix Dimension Fundamental Rank Profile: {rank_val}")
            
            self.txt_solvers_res.insert("1.0", "\n".join(summary_info))
        except Exception as e:
            self.txt_solvers_res.insert("1.0", f"❌ Execution Mathematical Pipeline Halt:\n\n{str(e)}")
            
        self.txt_solvers_res.configure(state="disabled")

        

    def run_system_solver(self):
        self.txt_solvers_res.configure(state="normal")
        self.txt_solvers_res.delete("1.0", "end")
        
        try:
            A = self.parse_matrix_string(self.txt_solver_a)
            B = self.parse_matrix_string(self.txt_solver_b)
            
            # FIX: Properly check the column width dimension using shape[1]
            if B.ndim == 2 and B.shape[1] == 1:
                B = B.flatten()

            x = np.linalg.solve(A, B)
            
            output_string = f"System Roots Solution Vector Array (x):\n\n{self.format_matrix_output(x)}\n\n"
            output_string += "Verification Mapping Metric:\n"
            
            # FIX: Added .flatten() here to ensure each 'root' is parsed as a single float number
            for index, root in enumerate(x.flatten()):
                output_string += f" Variable Element x[{index}] = {root:,.4f}\n"
                
            self.txt_solvers_res.insert("1.0", output_string)
        except Exception as e:
            self.txt_solvers_res.insert("1.0", f"❌ System Linear Calculation Error Block:\n\n{str(e)}\n\n💡 Tip: Verify Matrix A is square and matches Vector B's vertical element height count.")
            
        self.txt_solvers_res.configure(state="disabled")
import tkinter as tk
import re

class runCalculator():
    def __init__(self, master):
        self.master = master
        self.root = tk.Toplevel()
        self.root.config(
            bg='black',
            padx=10,
            pady=10
        )
        self.root_icon_path = "C:\\Users\\Lance\\Documents\\Programming Projects\\Python Project\\pyCalculator\\assets\\pyCalcIcon.png"
        
        self.history_expression = []
        self.history_result = []

        self.expression = ''
        self.userInput = ''
        self.keys = [
            ('C', 2, 0), ('√', 2, 1), ('%', 2, 2), ('<<', 2, 3),
            ('7', 3, 0), ('8', 3, 1), ('9', 3, 2), ('÷', 3, 3),
            ('4', 4, 0), ('5', 4, 1), ('6', 4, 2), ('x', 4, 3),
            ('1', 5, 0), ('2', 5, 1), ('3', 5, 2), ('-', 5, 3),
            ('.', 6, 0), ('0', 6, 1), ('=', 6, 2), ('+', 6, 3), 
        ]
        
        self.root_icon = tk.PhotoImage(file=self.root_icon_path)
        self.root.iconphoto(True, self.root_icon)
        self.root.title("pyCalculator")
        self.root.geometry("320x510")
        self.root.resizable(False, False)

        self.mainWindow_Widgets()

        # Override X button behavior
        self.root.protocol("WM_DELETE_WINDOW", lambda: self.sys_returnPage(self.master))

    def mainWindow_Widgets(self):
        self.create_returnButton(self.master)
        tk.Label(
            self.root,
            text = 'Standard PyCalculator',
            font = ('Sans Serif', 16, 'bold'),
            bg ='black',
            foreground='#6b6b6b',
            anchor='e'
        ).grid(row=0, column=1, columnspan=4, sticky='e')
        self.displayExpression_var = tk.StringVar(value='')
        self.displayExpression = tk.Label(
            self.root,
            textvariable=self.displayExpression_var,
            font=('Sans Serif', 12),
            anchor='e',
            bd=1,
            relief='solid',
            pady=5,
            foreground='#4b4b4b',
            bg='black',
        )
        self.displayExpression.grid(row=1, column=0, columnspan=4, sticky='we')
        
        self.getExpression_var = tk.StringVar(value='0')
        self.getExpression = tk.Label(
            self.root,
            textvariable= self.getExpression_var,
            font=('Sans Serif', 24),
            anchor='e',   
            bd=1,
            relief='solid',
            pady=10,
            foreground='#6b6b6b',
            bg='black',         
        )
        self.getExpression.grid(row=2, column=0, columnspan=4, sticky='we')

        for val, valRow, valCol in self.keys:
            self.btn = tk.Button(
                self.root,
                text=val,
                command= lambda x=val: self.addExpression(x),
                font=("Sans Serif", 16, 'bold'),
                foreground='#6b6b6b',
                bd=0,
                bg='#0f0f0f',
                activebackground='#1f1f1f',
                activeforeground='#3b3b3b',
                relief='raised',
                padx=5,
                pady=5,
            )
            self.btn.grid(
                row=valRow+1, 
                column=valCol, 
                sticky='nsew',
                padx=1,
                pady=1,
                )
        
        for winRow in range(8):
            self.root.grid_rowconfigure(winRow, weight=1)
        for winColumn in range(4):
            self.root.grid_columnconfigure(winColumn, weight=1)

    def addExpression(self, char):
        if char in ('+', '-', 'x', '÷', '%', '√', '0'):
            if not self.expression:  # Nothing entered yet
                return 
            # Prevent consecutive operators (e.g., "5++")
            if self.expression[-1] in ('+', '-', 'x', '÷', '%'):
                return
            
        # Handle decimal points
        if char == '.':
            # Find the most recent operator
            last_op_index = max(self.expression.rfind(op) for op in ('+','-','x','÷'))
            current_number = self.expression[last_op_index + 1:]

            # Prevent multiple decimals in the current number
            if '.' in current_number:
                return

            # If the current number is empty (start of expression or after operator), prepend 0
            if current_number == '':
                char = '0.'

        if char == 'C':
            self.clearExpression()
        elif char == '<<':
            self.backSpaceInput()
        elif char == '=':
            self.evaluateExpression()
        else:
            self.userInput += char
            self.expression += char
            self.getExpression_var.set(self.userInput)
            self.displayExpression_var.set(self.expression)
            if char in ('+', '-', 'x', '÷'):
                self.userInput = ''
                self.getExpression_var.set(self.userInput)

    def evaluateExpression(self):
        try:
            result = self.expression.replace('x','*').replace('÷','/')
            if '%' in result:
                result = result.replace("%", "/100")
            if '√' in result:
                result = re.sub(r'√(\d+(\.\d+)?)', r'\1**0.5', result)
            result = eval(result)
            self.history_expression.append(self.expression)
            self.userInput = f"{result:.4f}"
            self.getExpression_var.set(f"{result}")
            self.history_result.append(result)
            self.expression = self.userInput
            self.displayExpression_var.set(self.userInput)
        except Exception as e:
            self.expression = ""
            self.displayExpression_var.set("")
            self.getExpression_var.set("Error")
            self.userInput = ""

            print(e)

    def clearExpression(self):
        self.expression = ""
        self.displayExpression_var.set("")
        self.userInput = "0"
        self.getExpression_var.set("0")

    def backSpaceInput(self):
        self.userInput = self.userInput[:-1]
        self.expression = self.expression[:-1]
        self.getExpression_var.set(self.userInput)
        self.displayExpression_var.set(self.expression)

    def calcHistory(self):
        pass

    def create_returnButton(self, master):
        self.return_Button = tk.Button(
            self.root, 
            text='<',
            font=("Sans Serif", 16, 'bold'),
            anchor='w',
            foreground='#6b6b6b',
            bd=0,
            bg="#000000",
            activebackground="#1f1f1f",
            activeforeground='#3b3b3b',
            relief='raised',
            command= lambda: self.sys_returnPage(master),
            padx=20,
            pady=15,
        )
        self.return_Button.grid(row=0, column=0, sticky='w', pady=5)
    
    def sys_returnPage(self, master):
            master.deiconify()
            self.root.destroy()
    

        





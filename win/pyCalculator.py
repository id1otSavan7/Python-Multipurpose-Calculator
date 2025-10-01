import tkinter as tk
import re

DEFAULT_BACKGROUND = '#000000'
OPTIONMENU_BACKGROUND = '#333333'
ENTRY_BACKGROUND = '#050505'
FONT_COLOR = '#6b6b6b'
BUTTON_COLOR = '#0f0f0f'
ACTIVE_BUTTON_COLOR = '#1f1f1f'
ACTIVE_FONT_COLOR = '#3b3b3b'

DEFAULT_FONT = ('Arial', 10)
HEADER_FONT = ('Arial', 16, 'bold')
SUBCONTENT_FONT = ('Arial', 9)
BUTTON_FONT = ('Arial', 12, 'bold')
NAVIGATION_BUTTON_FONT = ('Arial', 12, 'bold')
EXPRESSION_FONT = ('Arial', 12)
USER_INPUT_FONT = ('Arial', 21)

class runCalculator():
    def __init__(self, parent, controller):
        self.page = tk.Frame(parent)
        self.page_controller = controller
        self.page.config(
            bg=DEFAULT_BACKGROUND,
        )

        self.expression = ''
        self.userInput = ''

        self.create_titleHeader()
        self.create_displayExpression()
        self.create_navigationButtons()
        self.create_interactableKeys()

        self.page.grid_rowconfigure(1, weight=1)
        self.page.grid_rowconfigure(3, weight=1)
        for j in range(4):
            self.page.grid_columnconfigure(j, weight=1)

    def create_titleHeader(self):
        self.page_headerFrame = tk.Frame(
            self.page,
            bg=DEFAULT_BACKGROUND,
        ) 
        self.page_headerFrame.grid(row = 0, column=0, columnspan=4, sticky='nsew')
        
        tk.Label(
            self.page_headerFrame,
            text = 'Standard PyCalculator',
            font = ('Sans Serif', 14, 'bold'),
            bg ='black',
            foreground='#6b6b6b',
            #anchor='e'
        ).grid(row=0, column=0, sticky='nsew', padx=1, pady=1)

    def create_displayExpression(self):
        self.page_displayFrame = tk.Frame(
            self.page,
            bg=DEFAULT_BACKGROUND,
            padx=5,
            pady=5
        )
        self.page_displayFrame.grid(row=1, column=0, columnspan=4, sticky='nsew')

        self.displayExpression_var = tk.StringVar(value='')
        self.displayExpression = tk.Label(
            self.page_displayFrame,
            textvariable=self.displayExpression_var,
            font= EXPRESSION_FONT,
            anchor='e',
            bd=1,
            relief='solid',
            pady=2,
            foreground= FONT_COLOR,
            bg=DEFAULT_BACKGROUND,
            highlightcolor="#D0D0D0",
            highlightthickness=1,
        )
        self.displayExpression.grid(row=0, column=0, columnspan=4, sticky='nsew', padx=1, pady=1)
        
        self.getExpression_var = tk.StringVar(value='0')
        self.getExpression = tk.Label(
            self.page_displayFrame,
            textvariable= self.getExpression_var,
            font=USER_INPUT_FONT,
            anchor='e',   
            bd=1,
            relief='solid',
            pady=5,
            foreground='#6b6b6b',
            bg=DEFAULT_BACKGROUND,
            highlightcolor="#D0D0D0",
            highlightthickness=1,         
        )
        self.getExpression.grid(row=1, column=0, columnspan=4, sticky='nsew', padx=1,pady=1)

        for i in range(2):
            self.page_displayFrame.grid_rowconfigure(i, weight=1)
        for j in range(4):
            self.page_displayFrame.grid_columnconfigure(j, weight=1)
    
    def create_navigationButtons(self):
        self.navigation_target = [
            ('Unit', 'run_Length_pyConverter'),
            ('BMI', 'runPy_BMI_Calculator')
            ]
        
        self.page_navigationFrame = tk.Frame(
            self.page,
            bg=DEFAULT_BACKGROUND
        )
        self.page_navigationFrame.grid(row=2, column=0, columnspan=4, sticky='nsew')
        
        for icon, target in self.navigation_target:
            self.nav_Button = tk.Button(
                self.page_navigationFrame,
                text=icon,
                bd=0,
                font=NAVIGATION_BUTTON_FONT,
                bg=BUTTON_COLOR,
                foreground=FONT_COLOR,
                activebackground=ACTIVE_BUTTON_COLOR,
                activeforeground=ACTIVE_FONT_COLOR,
                command= lambda page = target: self.page_controller.view_page(page),
                padx=20,
                pady=1
            )
            self.nav_Button.pack(side='left', padx=4, pady=5)

    def create_interactableKeys(self):
        self.keys = [
            ('C', 0, 0), ('√', 0, 1), ('%', 0, 2), ('<<', 0, 3),
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('÷', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('x', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('.', 4, 0), ('0', 4, 1), ('=', 4, 2), ('+', 4, 3), 
        ]

        self.page_interactablesFrame = tk.Frame(
            self.page,
            bg=DEFAULT_BACKGROUND,
        )
        self.page_interactablesFrame.grid(row=3, column=0, columnspan=4, sticky='nsew')

        for val, valRow, valCol in self.keys:
            self.btn = tk.Button(
                self.page_interactablesFrame,
                text=val,
                command= lambda x=val: self.addExpression(x),
                font=BUTTON_FONT,
                foreground=FONT_COLOR,
                bd=0,
                bg=BUTTON_COLOR,
                activebackground=ACTIVE_BUTTON_COLOR,
                activeforeground=ACTIVE_FONT_COLOR,
                relief='raised',
                padx=5,
                pady=5,
            )
            self.btn.grid(
                row=valRow, 
                column=valCol, 
                sticky='nsew',
                padx=1,
                pady=1,
                )
        
        for winRow in range(5):
            self.page_interactablesFrame.grid_rowconfigure(winRow, weight=1)
        for winColumn in range(4):
            self.page_interactablesFrame.grid_columnconfigure(winColumn, weight=1)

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
            self.userInput = f"{result:.4f}".rstrip('0').rstrip('.')
            self.getExpression_var.set(f"{result}")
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

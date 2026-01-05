import tkinter as tk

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
ENTRY_FONT = ('Arial', 12)

class run_Length_pyConverter():
    def __init__(self, parent, controller):
        self.page = tk.Frame(parent)
        self.page_controller = controller
        
        self.active_entry = None
        self.val_unit_from = ''
        self.val_unit_to = ''
        self.list_of_units = {
            "Length" : {
                "Meters": 1,
                "Kilometers": 1000,
                "Centimeters": 0.01,
                "Millimeters": 0.001,
                "Inches": 0.0254,
                "Feet": 0.3048,
                "Yards": 0.9144,
                "Miles": 1609.34,
            }, "Mass" : {
                "Kilograms": 1,
                "Grams": 0.001,
                "Milligrams": 0.000001,
                "Pounds": 0.453592,
                "Ounces": 0.0283495
            }, "Volume" : {
                "Liters": 1,
                "Milliliters": 0.001,
                "Cubic Meters": 1000,
                "Cubic Centimeters": 0.001,
                "Gallons": 3.78541,
                "Quarts": 0.946353,
                "Pints": 0.473176,
                "Cups": 0.24
            }, "Temperature" : {
                "Celsius": {
                    "to_Fahrenheit": lambda c: (c * 9/5) + 32,
                    "to_Kelvin": lambda c: c + 273.15
                },
                "Fahrenheit": {
                    "to_Celsius": lambda f: (f - 32) * 5/9,
                    "to_Kelvin": lambda f: (f - 32) * 5/9 + 273.15
                },
                "Kelvin": {
                    "to_Celsius": lambda k: k - 273.15,
                    "to_Fahrenheit": lambda k: (k - 273.15) * 9/5 + 32
                }
            }, "Time" : {
                "Seconds": 1,
                "Minutes": 60,
                "Hours": 3600,
                "Days": 86400,
                "Weeks": 604800,
                "Months (30d)": 2592000,   # approx, 30 days
                "Years (365d)": 31536000
            }, "Data" : {
                "Bytes": 1,
                "Kilobytes": 1024,
                "Megabytes": 1024**2,
                "Gigabytes": 1024**3,
                "Terabytes": 1024**4,
                "Petabytes": 1024**5
            }
        }
        #self.options = list(self.list_of_units.keys())
        self.val_unit_from_var = tk.StringVar(value='0')
        self.val_unit_to_var = tk.StringVar(value='0')
        self.unit_from = tk.StringVar()
        self.unit_to = tk.StringVar()

        self.current_category = 'Length' #Default Category
        self.current_units = self.list_of_units[self.current_category]

        ###################################################################################################################

        """self.page = tk.Toplevel()

        self.page.title('Length PyConverter')
        self.page.geometry('320x510')
        self.page.resizable(False, False)"""
        self.page.config(
            bg=DEFAULT_BACKGROUND,
            padx=8,
            pady=10,
        )

        #self.page_icon_path = ''
        #self.page_icon = PhotoImage(file = self.page_icon_path)
        #self.page.iconphoto(True, self.page_icon)

        self.page_mainFrame = tk.Frame(
            self.page,
            bg=DEFAULT_BACKGROUND
        )
        self.page_mainFrame.grid(row=0, column=0, sticky='nsew')

        self.create_titleHeader()
        self.create_unitNavigation()
        self.create_userEntry()
        self.create_interactableKeys()

        self.set_activeCategory('Length')
        #self.page.protocol('WM_DELETE_WINDOW', lambda master=self.master: self.sys_returnPage(master))

    """def sys_returnPage(self, master):
        master.deiconify()
        self.page.destroy()"""

    def sys_activeEntryVar(self, var):
        self.active_entry = var

    def create_titleHeader(self):
        self.page_headerFrame = tk.Frame(
            self.page_mainFrame,
            bg = DEFAULT_BACKGROUND,
        )

        self.page_headerFrame.grid(row=0, column=0, sticky='nsew')
        self.returnButton = tk.Button(
            self.page_headerFrame,
            text='<',
            font=BUTTON_FONT,
            bg=BUTTON_COLOR,
            foreground=FONT_COLOR,
            activebackground=ACTIVE_BUTTON_COLOR,
            activeforeground=ACTIVE_FONT_COLOR,
            bd=0,
            command= lambda : self.page_controller.view_page('runCalculator')
        )
        self.returnButton.grid(row=0, column=0, sticky='nsew')
        tk.Label(
            self.page_headerFrame,
            text='Length PyConverter',
            font=HEADER_FONT,
            bg=DEFAULT_BACKGROUND,
            foreground=FONT_COLOR,
        ).grid(row=0, column=1, sticky='w')
    
    def create_unitNavigation(self):
        self.page_navigationFrame = tk.Frame(
            self.page_mainFrame,
            bg=DEFAULT_BACKGROUND,
        )
        self.page_navigationFrame.grid(row=1, column=0, sticky='nsew', padx=5, pady=5)
        
        for unitCat in self.list_of_units.keys():
            self.navButton = tk.Button(
                self.page_navigationFrame,
                text=unitCat,
                command= lambda category= unitCat : self.set_activeCategory(category),
                font=('Arial', 9, 'bold'),
                bg=BUTTON_COLOR,
                foreground=FONT_COLOR,
                bd=0,
                activebackground=ACTIVE_BUTTON_COLOR,
                activeforeground=ACTIVE_FONT_COLOR,
                highlightthickness=1,
                highlightbackground=DEFAULT_BACKGROUND,
                highlightcolor=FONT_COLOR
            )
            self.navButton.pack(side='left', padx= 1, pady=5)

    def create_userEntry(self):
        self.page_entryFrame = tk.Frame(
            self.page_mainFrame,
            bg=DEFAULT_BACKGROUND,
            pady=20,
            padx=5,
        )
        self.page_entryFrame.grid(row=2, column=0, sticky='nsew')

        ### [ USER ENTRY ] ###
        ### USER INPUT VALUE - UNIT FROM ###
        self.user_inputFrom = tk.Entry(
            self.page_entryFrame,
            textvariable=self.val_unit_from_var,
        )
        self.user_inputFrom.config(
            state='normal',
            justify='right',
            bd=0,
            font=ENTRY_FONT,
            bg=ENTRY_BACKGROUND,
            foreground=FONT_COLOR,
            insertbackground=FONT_COLOR,
            highlightthickness=1,
            highlightbackground=DEFAULT_BACKGROUND,
            highlightcolor=FONT_COLOR,
        )
        self.user_inputFrom.grid(row=0, column=0, columnspan=2, sticky='nsew', padx= 2, pady=2)
        self.user_inputFrom.bind('<FocusIn>', lambda e, var = self.val_unit_from_var : self.sys_activeEntryVar(var))

        self.unitMenu_From = tk.OptionMenu(
            self.page_entryFrame,
            self.unit_from,
            ""
        )
        self.unitMenu_From.config(
            bg=DEFAULT_BACKGROUND,
            font=DEFAULT_FONT,
            bd=0,
            relief='flat',
            background=BUTTON_COLOR,
            foreground=FONT_COLOR,
            highlightthickness=0,
            activebackground=ACTIVE_BUTTON_COLOR,
            activeforeground=ACTIVE_FONT_COLOR, 
            width=10,
            height=2,
        )
        self.unitMenu_From['menu'].config(
            bg=DEFAULT_BACKGROUND,
            fg=FONT_COLOR,
            bd=0,
            relief='flat',
            activebackground=ACTIVE_BUTTON_COLOR,
            activeforeground=ACTIVE_FONT_COLOR,
            font=DEFAULT_FONT,
        )
        self.unitMenu_From.grid(row=0, column=3, sticky='nsew', padx= 2, pady=2)
        
        ### SYSTEM OUTPUT VALUE - UNIT TO ###
        self.sys_outputTo = tk.Entry(
            self.page_entryFrame,
            textvariable=self.val_unit_to_var,
        )
        self.sys_outputTo.config(
            state='readonly',
            justify='right',
            bd=0,
            font=ENTRY_FONT,
            readonlybackground=ENTRY_BACKGROUND,
            foreground=FONT_COLOR,
        )
        self.sys_outputTo.grid(row=1, column=0, columnspan=2, sticky='nsew', padx= 2, pady=2)

        self.unitMenu_To = tk.OptionMenu(
            self.page_entryFrame,
            self.unit_to,
            ""
        ) 
        self.unitMenu_To.config(
            bg=DEFAULT_BACKGROUND,
            font=DEFAULT_FONT,
            bd=0,
            relief='flat',
            background=BUTTON_COLOR,
            foreground=FONT_COLOR,
            highlightthickness=0,
            activebackground=ACTIVE_BUTTON_COLOR,
            activeforeground=ACTIVE_FONT_COLOR, 
            width=10,
            height=2,
        )
        self.unitMenu_To['menu'].config(
            bg=DEFAULT_BACKGROUND,
            fg=FONT_COLOR,
            bd=0,
            relief='flat',
            activebackground=ACTIVE_BUTTON_COLOR,
            activeforeground=ACTIVE_FONT_COLOR,
            font=DEFAULT_FONT,
        )
        self.unitMenu_To.grid(row=1, column=3, sticky='nsew', padx= 2, pady=2)

        

        for i in range(2):
            self.page_entryFrame.grid_rowconfigure(i, weight=1)
        for j in range(4):
            self.page_entryFrame.grid_columnconfigure(i, weight=1)

    def create_interactableKeys(self):
        self.page_interactableKeysFrame = tk.Frame(
            self.page_mainFrame,
            bg =DEFAULT_BACKGROUND,
            pady=50,
            padx=5,
        )
        self.page_interactableKeysFrame.grid(row=3, column=0, sticky='nsew')

        self.interactable_keys = [
            ('7', 0, 0), ('8', 0, 1), ('9', 0 ,2), ('<', 0, 3),
            ('4', 1, 0), ('5', 1, 1), ('6', 1, 2), ('' , 1, 3),
            ('1', 2, 0), ('2', 2, 1), ('3', 2, 2), ('', 2, 3),
            ('.', 3, 0), ('0', 3, 1), ('>>', 3, 2, 2)
        ]

        for key, rowVal, colVal, colSpan in map(lambda b: b if len(b) == 4 else (*b, 1), self.interactable_keys):
            self.key_Buttons = tk.Button(
                self.page_interactableKeysFrame,
                text=key,
                font=('Arial', 16, 'bold'),
                padx=5,
                pady=10,
                bg=BUTTON_COLOR,
                foreground=FONT_COLOR,
                activebackground=ACTIVE_BUTTON_COLOR,
                activeforeground=ACTIVE_FONT_COLOR,
                bd=0,
                relief='raised',
                command= lambda char=key: self.get_userInput(char)
            )
            self.key_Buttons.grid(
                row=rowVal, column=colVal, columnspan=colSpan, sticky='nsew', padx=2, pady=2
            )

        for i in range(4):
            self.page_interactableKeysFrame.grid_rowconfigure(i, weight=1)
        for j in range(4):
            self.page_interactableKeysFrame.grid_columnconfigure(j, weight=1)

    def set_activeCategory(self, category): 
            self.current_category = category
            self.current_units = self.list_of_units[self.current_category]

            # Clear old options
            self.unitMenu_From['menu'].delete(0, 'end')
            self.unitMenu_To['menu'].delete(0, 'end')

            # Add new options
            for unit in self.current_units.keys():
                self.unitMenu_From['menu'].add_command(
                    label=unit, command=tk._setit(self.unit_from, unit))
                self.unitMenu_To['menu'].add_command(
                    label=unit, command=tk._setit(self.unit_to, unit))

            keys = list(self.current_units.keys())
            self.unit_from.set(keys[0])
            self.unit_to.set(keys[1])
            
            self.val_unit_from = str(self.val_unit_from)
            self.val_unit_from = ''
            self.val_unit_from_var.set('0')

            self.val_unit_to = str(self.val_unit_to)
            self.val_unit_to = ''
            self.val_unit_to_var.set('0')

    def get_userInput(self, char):
        print(f'{char} has been clicked!')
        print(self.active_entry)
        if self.active_entry is None:
                print("[SYS] No Entry is Selected")

        if char == '<':
            print("Backspace was clicked!")
            if self.active_entry == self.val_unit_from_var:
                    self.val_unit_from = self.val_unit_from[:-1]
                    self.val_unit_from_var.set(self.val_unit_from)
        elif char == '>>':
            print("Submit was clicked!")
            self.get_conversionResult()
        else:
            print("Certain keys were clicked!") 
            if self.active_entry == self.val_unit_from_var:
                print("Char was put to the Entry!")
                self.val_unit_from += char
                print(self.val_unit_from)
                self.val_unit_from_var.set(self.val_unit_from)
            else:
                print("Something went wrong!")

    def get_conversionResult(self):
        self.value = float(self.val_unit_from_var.get())
        self.from_unit = self.unit_from.get()
        self.to_unit = self.unit_to.get()

        self.convertedValue = self.value * self.current_units[self.from_unit]
        self.conversionResult = self.convertedValue / self.current_units[self.to_unit]
        self.val_unit_to_var.set(f"{self.conversionResult:.2f}")

        self.val_unit_from = str(self.val_unit_from)
        self.val_unit_from = ''
        self.val_unit_from_var.set('0')

    
        
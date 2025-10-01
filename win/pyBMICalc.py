import tkinter as tk

DEFAULT_BACKGROUND = '#000000'
FONT_COLOR = '#6b6b6b'
BUTTON__COLOR = '#0f0f0f'
ACTIVE_BUTTON_COLOR = '#1f1f1f'
ACTIVE_FONT_COLOR = '#3b3b3b'

class runPy_BMI_Calculator():
    def __init__(self, parent, controller):
        self.page = tk.Frame(parent)
        self.page_controller = controller

        self.user_Height = ''
        self.user_Weight = ''
        self.bmiResult = 0
        self.active_var = None
        

        """self.page.title('BMI PyCalculator')
        self.page.geometry('320x510')
        self.page.resizable(False, False)
        
        self.page_icon_path = 'C:\\Users\\Lance\\Documents\\Programming Projects\\Python Project\\pyCalculator\\assets\\pyCalcIcon.png'
        self.page_icon = tk.PhotoImage(file=self.page_icon_path)
        self.page.iconphoto(True, self.page_icon)"""

        self.page.config(
            bg=DEFAULT_BACKGROUND,
            padx=10,
            pady=10,
        )
        self.page_mainFrame = tk.Frame(
            self.page,
            bg=DEFAULT_BACKGROUND,
        )
        self.page_mainFrame.grid(row=0, column=0, columnspan=3, sticky='nsew')

        self.create_TitleHeader()
        self.create_UserEntry()
        self.create_DisplayResult()
        self.create_UserKeyInteractables()

        #self.page.protocol("WM_DELETE_WINDOW", lambda: self.sys_returnPage(self.master))

    def create_TitleHeader(self):
        self.page_titleHeader = tk.Frame(
            self.page_mainFrame,
            bg=DEFAULT_BACKGROUND
        )
        self.page_titleHeader.grid(row=0, column=0 ,columnspan=3, sticky='nsew')

        self.create_returnButton()

        tk.Label(
            self.page_titleHeader,
            text='BMI PyCalculator',
            font=('Arial', 16, 'bold'),
            justify='left',
            anchor='w',
            bg=DEFAULT_BACKGROUND,
            foreground=FONT_COLOR,
        ).grid(row=0, column=1, columnspan=3, sticky='w')

    def create_returnButton(self):
        self.returnButton = tk.Button(
            self.page_titleHeader,
            text='<',
            font=('Arial', 16, 'bold'),
            bd=0,
            relief='raised',
            bg=DEFAULT_BACKGROUND,
            foreground=FONT_COLOR,
            activebackground= ACTIVE_BUTTON_COLOR,
            activeforeground= ACTIVE_FONT_COLOR,
            command = lambda: self.page_controller.view_page('runCalculator')
        )
        self.returnButton.grid(row=0, column=0, sticky='nsew')

    def create_UserEntry(self):
        self.page_userEntryFrame = tk.Frame(
            self.page_mainFrame,
            bg=DEFAULT_BACKGROUND,
            pady=5,
            padx=5,
        )
        self.page_userEntryFrame.grid(row=1, rowspan=2, column=0, columnspan=3, sticky='nsew')

        self.displayHeight = tk.StringVar(value='0')
        self.displayWeight = tk.StringVar(value='0')

        self.user_Entries = [
            ('HEIGHT', 0, 0, self.displayHeight, 0, 1, 2, '(cm)', 0, 3),
            ('WEIGHT', 1, 0, self.displayWeight, 1, 1, 2, '(kg)', 1, 3),
        ]

        for title, titleRow, titleCol, entry_var, entryRow, entryCol, entryColSpan, unit, unitRow, unitCol in self.user_Entries:
            tk.Label(
                self.page_userEntryFrame,
                text=title,
                font=('Arial', 11, 'bold'),
                bg=DEFAULT_BACKGROUND,
                foreground=FONT_COLOR,
            ).grid(row=titleRow, column=titleCol, sticky='nsew', padx=1,pady=2)
            self.user_Entry = tk.Entry(
                self.page_userEntryFrame,
                textvariable=entry_var,
                font=('Arial', 13, 'bold'),
                bd=0,
                bg="#050505",
                foreground=FONT_COLOR,
                insertbackground=FONT_COLOR
            )
            self.user_Entry.config(justify='right')
            self.user_Entry.grid(row=entryRow,column=entryCol,columnspan= entryColSpan,sticky='nsew',padx=1,pady=2,)
            self.user_Entry.bind("<FocusIn>", lambda e, v=entry_var: self.set_active(v))
            tk.Label(
                self.page_userEntryFrame,
                text=unit,
                font=('Arial', 9, 'italic'),
                bg=DEFAULT_BACKGROUND,
                foreground=FONT_COLOR,
            ).grid(row=unitRow, column=unitCol, sticky='nsew', padx=1, pady=2)

        for i in range(2):
            self.page_userEntryFrame.grid_rowconfigure(i, weight=1)
        for j in range(3):
            self.page_userEntryFrame.grid_columnconfigure(j, weight=1)

    def create_DisplayResult(self):
        self.page_displayFrame = tk.Frame(
            self.page_mainFrame,
            bg=DEFAULT_BACKGROUND,
            padx=25,
            pady=5,
            bd=1,
            relief='solid',
            highlightthickness=2,
            highlightcolor='white',
        )
        self.page_displayFrame.grid(row=3, column=0, columnspan=2, sticky='nsew', padx=40)
        
        self.remarks_Height_var = tk.StringVar(value = '0')
        self.remarks_Weight_var = tk.StringVar(value = '0')
        self.remarks_Result_var = tk.StringVar(value = 'None')

        self.display_remarks = [
            ('Height:', 0, 0, self.remarks_Height_var, 0, 1, '(cm)', 0, 2),
            ('Weight:', 1, 0, self.remarks_Weight_var, 1, 1, '(kg)', 1, 2),
            ('Remarks:', 2, 0, self.remarks_Result_var, 2, 1, '', 2, 2),
        ]
        for title, titleRow, titleCol, var, varRow, varCol, unit, unitRow, unitCol in self.display_remarks:
            tk.Label(
                self.page_displayFrame,
                text=title,
                font=('Arial', 10),
                bg=DEFAULT_BACKGROUND,
                foreground=FONT_COLOR,
            ).grid(row=titleRow, column=titleCol, sticky='w', padx=5, pady=5)
            tk.Label(
                self.page_displayFrame,
                textvariable=var,
                font=('Arial', 10),
                bg=DEFAULT_BACKGROUND,
                foreground=FONT_COLOR,
            ).grid(row=varRow, column=varCol, sticky='w', padx=5, pady=5)
            tk.Label(
                self.page_displayFrame,
                text=unit,
                font=('Arial', 10),
                bg=DEFAULT_BACKGROUND,
                foreground=FONT_COLOR,
            ).grid(row=unitRow, column=unitCol, sticky='w', padx=5, pady=5)

        for i in range(3):
            self.page_displayFrame.grid_rowconfigure(i, weight=1)
        for j in range(3):
            self.page_displayFrame.grid_columnconfigure(j, weight=1)

    def create_UserKeyInteractables(self):
        self.page_interactablesFrame = tk.Frame(
            self.page_mainFrame,
            bg=DEFAULT_BACKGROUND,
            padx=5,
            pady=25,
        )
        self.page_interactablesFrame.grid(
            row=4, column=0, columnspan=3, sticky='nsew'
        )

        self.interactable_keys = [
            ('7', 0, 0,), ('8', 0, 1,), ('9', 0, 2,),('<', 0, 3),
            ('4', 1, 0,), ('5', 1, 1,), ('6', 1, 2,),('', 1, 3),
            ('1', 2, 0,), ('2', 2, 1,), ('3', 2, 2,),('', 2, 3),
            ('.', 3, 0,), ('0', 3, 1,), ('>>', 3, 2, 3),
        ]
        
        for key, rowVal, colVal, colSpan in map(lambda b: b if len(b) == 4 else (*b, 1), self.interactable_keys):
            self.key_Buttons = tk.Button(
                self.page_interactablesFrame,
                text=key,
                font=('Arial', 16, 'bold'),
                padx=5,
                pady=10,
                bg=BUTTON__COLOR,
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
            self.page_interactablesFrame.grid_rowconfigure(i, weight=1)
        for j in range(4):
            self.page_interactablesFrame.grid_columnconfigure(j, weight=1)

    def sys_returnPage(self, master):
        master.deiconify()
        self.page.destroy()

    def set_active(self, var):
        self.active_var = var

    def get_userInput(self, char):
        if self.active_var is None:
            print("[SYS] No Entry is Selected")
            pass

        if char == "<":
            if self.active_var == self.displayHeight:
                self.user_Height = self.user_Height[:-1]
                self.displayHeight.set(self.user_Height)
            elif self.active_var == self.displayWeight:
                self.user_Weight = self.user_Weight[:-1]
                self.displayWeight.set(self.user_Weight)
        elif char == ">>":
            #Passes the data, and then get the results.
            self.get_result(self.user_Height, self.user_Weight)
        else:
            if self.active_var == self.displayHeight:
                self.user_Height += char
                self.displayHeight.set(self.user_Height)
            elif self.active_var == self.displayWeight:
                self.user_Weight += char
                self.displayWeight.set(self.user_Weight)

    def get_result(self, height, weight):
        try: 
            self.height_val = int(height) if height else 0
            self.weight_val = int(weight) if weight else 0

            if self.height_val > 300:
                print("[SYS] What are you, a giant? Even the tallest man is below 300cm")
                raise ValueError
            elif self.weight_val > 300:
                print("[SYS] You should do something about your weight...")
                raise ValueError

            self.result = (self.weight_val/(self.height_val/100)**2)
            
            if self.result < 18.5:
                self.get_remarks('Underweight')
            elif self.result < 25:
                self.get_remarks('Normal Weight')
            elif self.result < 30:
                self.get_remarks('Overweight')
            else:
                self.get_remarks('Obese')
        except ValueError:
            print("[Sys] Something went wrong...")

        self.user_Height = str(self.user_Height)
        self.user_Weight = str(self.user_Weight)
        self.user_Height = ''
        self.user_Weight = ''
        self.displayHeight.set("0")
        self.displayWeight.set("0")
    
    def get_remarks(self, remarks):
        self.remarks = remarks

        self.remarks_Height_var.set(self.height_val)
        self.remarks_Weight_var.set(self.weight_val)
        self.remarks_Result_var.set(self.remarks)
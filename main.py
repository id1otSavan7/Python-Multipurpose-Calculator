import tkinter as tk
from tkinter import messagebox as sys_msg
from win.pyCalculator import runCalculator
from win.pyBMICalc import runPy_BMI_Calculator as runBMICalc
from win.pyLengthConv import run_Length_pyConverter as runLengthConv

class mainWindow():
    def __init__(self):
        self.root = tk.Tk()

        self.root.title("Multipurpose PyCalculator")
        self.root.geometry("320x510")
        self.root.resizable(False,False)
        
        self.root_icon_path = 'C:\\Users\\Lance\\Documents\\Programming Projects\\Python Project\\pyCalculator\\assets\\pyControlPanel.png'
        self.root_icon = tk.PhotoImage(file=self.root_icon_path)
        self.root.iconphoto(False, self.root_icon)

        
        self.root.config(
            bg='black',
            padx=10,
            pady=10,
        )

        self.root_mainFrame = tk.Frame(
            self.root,
            bg='black',
        )
        self.root_mainFrame.grid(row=0, rowspan= 7, column=0, sticky='nsew')
        
        self.root_titleFrame = tk.Frame(
            self.root_mainFrame,
            bg='black',
            pady=10,
            padx=10,
        )
        self.root_titleFrame.grid(row=0, column=0, sticky='nsew')
        tk.Label(
            self.root_titleFrame,
            text="Multipurpose PyCalculator ",
            font=("Arial", 16, 'bold'),
            anchor='w',
            bg='black',
            foreground='#6b6b6b'
        ).grid(row=0, column=0, sticky='nsew')

        self.create_menuButtons()

    def create_menuButtons(self):
        self.menuBars = [
            ('Standard PyCalculator', 2, 0),
            ('BMI PyCalculator', 3, 0),
            ('Unit PyConverter', 4, 0),
            ('...', 5, 0),
            ('...', 6, 0),
            ('...', 7, 0),
        ]

        self.root_menuFrame = tk.Frame(
            self.root_mainFrame,
            bg='#000000',
            pady=25,
            padx=25,
        )
        self.root_menuFrame.grid(row=1, rowspan=7,column=0, sticky='nsew', padx=5, pady=5)
        tk.Label(
            self.root_menuFrame,
            text='Select a desired app to be executed:',
            font=('Helvetica', 10),
            bg='#000000',
            foreground='#6b6b6b',
            anchor='w',
        ).grid(row=1, column=0, sticky='w', padx=5, pady=5)
        for title, valRow, valCol in self.menuBars:
            btn = tk.Button(
                self.root_menuFrame,
                text = title,
                font=('Helvetica', 12, 'bold'),
                bg="#080808",
                foreground='#6b6b6b',
                activebackground="#1b1b1b",
                activeforeground='#3b3b3b',
                anchor='center',
                bd=0,
                relief='raised',
                padx=10,
                pady=10,
                command= lambda event=title: self.execute_event(event),
            )
            btn.grid(row=valRow, column=valCol, padx=5, pady=2, sticky='nsew')

        for i in range(8):
            self.root.grid_rowconfigure(i, weight=1)
        for j in range(1):
            self.root.grid_columnconfigure(j, weight=1)

    def execute_event(self, event):
        match event:
            case 'Standard PyCalculator':
                runCalculator(self.root)
                self.root.withdraw()
            case 'BMI PyCalculator':
                runBMICalc(self.root)
                self.root.withdraw()
            case 'Unit PyConverter':
                runLengthConv(self.root)
                self.root.withdraw()
            case 'Temperature PyConverter':
                pass
            case 'Volume PyConverter':
                pass
            case 'Mass PyConverter':
                pass
    
    def raiseConcern(self):
        self.response = sys_msg.showinfo(
            title="App is up to date",
            message='The current action can\'t be done. The app is still on progress...'
        )

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = mainWindow()
    app.run()


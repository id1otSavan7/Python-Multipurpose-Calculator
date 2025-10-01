import tkinter as tk
from tkinter import messagebox as sys_msg
from win.pyCalculator import runCalculator
from win.pyBMICalc import runPy_BMI_Calculator as runBMICalc
from win.pyLengthConv import run_Length_pyConverter as runLengthConv

class mainWindow():
    def __init__(self):
        self.root = tk.Tk()
        self.pages = {}
        self.active_page = (
            runCalculator,
            runBMICalc,
            runLengthConv,
        )

        self.root.title("Multipurpose PyCalculator")
        self.root.geometry("320x510")
        #self.root.resizable(False,False)
        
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
            bg='white',
        )
        self.root_mainFrame.pack()

        for Page in self.active_page:
            page_name = Page.__name__
            frame = Page(parent = self.root_mainFrame, controller = self)
            self.pages[page_name] = frame
            frame.page.grid(row = 0, column = 0, sticky = 'nsew')
        
        self.view_page("runCalculator")

    def view_page(self, page_name):
        frame = self.pages[page_name]
        frame.page.tkraise()

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = mainWindow()
    app.run()


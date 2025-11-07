import tkinter as tk

class Master:
    def __init__(self, master):
        self.master = master
        self.master.title('test')
        self.master.geometry('500x500')
        self.master.btn = tk.Button(text='Test')
        self.master.btn.pack()


if __name__ == "__main__":
    root = tk.Tk()
    Master(root)
    root.mainloop()
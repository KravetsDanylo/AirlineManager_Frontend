import tkinter as tk
from tkinter import messagebox
from app import AirlineApp

if __name__ == "__main__":
    try:

        import airline_backend
    except ImportError:
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror("Critical Error", "Could not import 'airline_backend.pyd'.\nMake sure the C++ module is in the same folder.")
        exit(1)

    app = AirlineApp()
    app.mainloop()


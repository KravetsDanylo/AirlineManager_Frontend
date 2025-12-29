import tkinter as tk
from tkinter import ttk, messagebox
import airline_backend
from tabs.passengers import PassengerTab
from tabs.flights import FlightTab
from tabs.bookings import BookingTab
from tabs.routes import RouteTab


class AirlineApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Airline Manager System")
        self.geometry("1100x750")

        self.manager = airline_backend.AirlineManager()

        try:
            self.manager.loadData()
        except Exception as e:
            print(f"Data load info: {e}")

        self.style = ttk.Style()
        self.style.theme_use('clam')

        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)


        self.passenger_tab = PassengerTab(self.notebook, self.manager)
        self.flight_tab = FlightTab(self.notebook, self.manager)
        self.booking_tab = BookingTab(self.notebook, self.manager)
        self.route_tab = RouteTab(self.notebook, self.manager)


        self.notebook.add(self.passenger_tab, text="Passengers")
        self.notebook.add(self.flight_tab, text="Flights")
        self.notebook.add(self.booking_tab, text="Bookings")
        self.notebook.add(self.route_tab, text="Route Planner")

        self.protocol("WM_DELETE_WINDOW", self.on_close)
        self.notebook.bind("<<NotebookTabChanged>>", self.on_tab_change)

    def on_tab_change(self, event):
        current_tab = self.notebook.select()
        if current_tab == self.passenger_tab._w:
            self.passenger_tab.refresh_list()
        elif current_tab == self.flight_tab._w:
            self.flight_tab.refresh_list()
        elif current_tab == self.booking_tab._w:
            self.booking_tab.refresh_tickets()


    def on_close(self):
        try:
            self.manager.saveData()
        except Exception as e:
            messagebox.showerror("Save Error", f"Failed to save data: {e}")
        finally:
            self.destroy()
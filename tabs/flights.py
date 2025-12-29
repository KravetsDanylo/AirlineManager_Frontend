import tkinter as tk
from tkinter import ttk, messagebox
import airline_backend


class FlightTab(ttk.Frame):
    def __init__(self, parent, manager):
        super().__init__(parent)
        self.manager = manager
        self.setup_ui()

    def setup_ui(self):

        top_frame = ttk.Frame(self)
        top_frame.pack(fill="x", padx=5, pady=5)

        ttk.Label(top_frame, text="Search:").pack(side="left")
        self.search_var = tk.StringVar()
        entry_search = ttk.Entry(top_frame, textvariable=self.search_var)
        entry_search.pack(side="left", padx=5)
        entry_search.bind('<Return>', lambda e: self.search_flights())


        self.search_criteria = tk.StringVar(value="Destination")
        cb_criteria = ttk.Combobox(top_frame, textvariable=self.search_criteria, state="readonly", width=12)
        cb_criteria['values'] = ("Destination", "Origin", "Both")
        cb_criteria.pack(side="left", padx=5)

        ttk.Button(top_frame, text="Go", command=self.search_flights).pack(side="left")
        ttk.Button(top_frame, text="Reset", command=self.reset_search).pack(side="left", padx=2)


        ttk.Button(top_frame, text="Sort: Seats",
                   command=lambda: self.sort_flights(airline_backend.SortCriteria.BY_MAX_SEATS)).pack(side="right",
                                                                                                      padx=2)
        ttk.Button(top_frame, text="Sort: Dest",
                   command=lambda: self.sort_flights(airline_backend.SortCriteria.BY_DESTINATION)).pack(side="right",
                                                                                                        padx=2)
        ttk.Button(top_frame, text="Sort: Duration",
                   command=lambda: self.sort_flights(airline_backend.SortCriteria.BY_DURATION)).pack(side="right",
                                                                                                     padx=2)


        list_frame = ttk.LabelFrame(self, text="Flights List")
        list_frame.pack(side="left", fill="both", expand=True, padx=5, pady=5)

        columns = ("ID", "Origin", "Dest", "Date", "Duration", "Seats")
        self.tree = ttk.Treeview(list_frame, columns=columns, show="headings")

        self.tree.heading("ID", text="ID")
        self.tree.heading("Origin", text="Origin")
        self.tree.heading("Dest", text="Destination")
        self.tree.heading("Date", text="Date")
        self.tree.heading("Duration", text="Duration (min)")
        self.tree.heading("Seats", text="Booked/Max")

        self.tree.column("ID", width=40, anchor="center")
        self.tree.column("Origin", width=100)
        self.tree.column("Dest", width=100)
        self.tree.column("Duration", width=90, anchor="center")

        self.tree.pack(fill="both", expand=True)


        form_frame = ttk.LabelFrame(self, text="Create / Manage Flight")
        form_frame.pack(side="right", fill="y", padx=5, pady=5)

        self.entries = {}


        field_config = [
            ("ID", "Flight ID"),
            ("Origin", "Origin"),
            ("Destination", "Destination"),
            ("Date", "Date"),
            ("Duration", "Duration (min)"),
            ("MaxSeats", "Max Seats")
        ]

        for key, label_text in field_config:
            ttk.Label(form_frame, text=label_text + ":").pack(anchor="w", padx=5)
            entry = ttk.Entry(form_frame)
            entry.pack(fill="x", padx=5, pady=2)
            self.entries[key] = entry

        ttk.Button(form_frame, text="Create Flight", command=self.create_flight).pack(pady=10, fill="x", padx=5)
        ttk.Button(form_frame, text="Cancel Selected", command=self.cancel_flight).pack(pady=5, fill="x", padx=5)

    def refresh_list(self, flights=None):
        for item in self.tree.get_children():
            self.tree.delete(item)

        if flights is None:
            flights = self.manager.getAllFlights()

        for f in flights:
            seats_info = f"{f.getBookedSeats()} / {f.getMaxSeats()}"
            self.tree.insert("", "end", values=(
                f.getId(),
                f.getOrigin(),
                f.getDestination(),
                f.getDateTime(),
                f.getDuration(),
                seats_info
            ))

    def create_flight(self):
        try:

            f_id = int(self.entries["ID"].get().strip())
            origin = self.entries["Origin"].get().strip()
            dest = self.entries["Destination"].get().strip()
            date = self.entries["Date"].get().strip()
            duration = int(self.entries["Duration"].get().strip())
            seats = int(self.entries["MaxSeats"].get().strip())

            self.manager.createFlight(f_id, origin, dest, date, duration, seats)

            messagebox.showinfo("Success", "Flight created!")
            for entry in self.entries.values(): entry.delete(0, 'end')
            self.refresh_list()

        except ValueError as e:
            messagebox.showerror("Input Error", f"Check input fields.\nDetails: {e}")
        except RuntimeError as e:
            messagebox.showerror("Backend Error", str(e))

    def cancel_flight(self):
        selected = self.tree.selection()
        if not selected: return
        item = self.tree.item(selected[0])
        try:
            flight_id = int(item['values'][0])
            if self.manager.cancelFlight(flight_id):
                messagebox.showinfo("Success", "Flight cancelled")
                self.refresh_list()
            else:
                messagebox.showerror("Error", "Could not cancel flight")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def sort_flights(self, criteria):
        self.manager.sortFlights(criteria)
        self.refresh_list()

    def search_flights(self):
        query = self.search_var.get().strip()
        crit_str = self.search_criteria.get()

        if crit_str == "Origin":
            crit = airline_backend.SearchCriteria.BY_ORIGIN
        elif crit_str == "Destination":
            crit = airline_backend.SearchCriteria.BY_DESTINATION
        else:
            crit = airline_backend.SearchCriteria.BY_BOTH

        results = self.manager.searchFlights(query, crit)
        self.refresh_list(results)

    def reset_search(self):
        self.search_var.set("")
        self.refresh_list()
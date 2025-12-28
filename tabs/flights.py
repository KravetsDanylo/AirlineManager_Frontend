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

        ttk.Label(top_frame, text="Search Dest:").pack(side="left")
        self.search_var = tk.StringVar()
        entry_search = ttk.Entry(top_frame, textvariable=self.search_var)
        entry_search.pack(side="left", padx=5)
        entry_search.bind('<Return>', lambda e: self.search_flights())

        ttk.Button(top_frame, text="Search", command=self.search_flights).pack(side="left")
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

        columns = ("ID", "Dest", "Date", "Duration", "Seats")
        self.tree = ttk.Treeview(list_frame, columns=columns, show="headings")

        self.tree.heading("ID", text="ID")
        self.tree.heading("Dest", text="Destination")
        self.tree.heading("Date", text="Date")
        self.tree.heading("Duration", text="Duration (min)")
        self.tree.heading("Seats", text="Booked / Max")

        self.tree.column("ID", width=50, anchor="center")
        self.tree.column("Duration", width=80, anchor="center")
        self.tree.column("Seats", width=100, anchor="center")

        self.tree.pack(fill="both", expand=True)

        form_frame = ttk.LabelFrame(self, text="Manage Flights")
        form_frame.pack(side="right", fill="y", padx=5, pady=5)

        self.entries = {}
        fields = ["ID", "Destination", "Date", "Duration", "MaxSeats"]
        for field in fields:
            ttk.Label(form_frame, text=field + ":").pack(anchor="w", padx=5)
            entry = ttk.Entry(form_frame)
            entry.pack(fill="x", padx=5, pady=2)
            self.entries[field] = entry

        ttk.Button(form_frame, text="Create Flight", command=self.create_flight).pack(pady=10, fill="x", padx=5)
        ttk.Button(form_frame, text="Cancel Selected Flight", command=self.cancel_flight).pack(pady=5, fill="x", padx=5)


    def refresh_list(self, flights=None):
        for item in self.tree.get_children():
            self.tree.delete(item)

        if flights is None:
            flights = self.manager.getAllFlights()

        for f in flights:
            seats_info = f"{f.getBookedSeats()} / {f.getMaxSeats()}"
            self.tree.insert("", "end", values=(
                f.getId(), f.getDestination(), f.getDateTime(), f.getDuration(), seats_info
            ))

    def create_flight(self):
        try:
            f_id = int(self.entries["ID"].get())
            dest = self.entries["Destination"].get()
            date = self.entries["Date"].get()
            duration = int(self.entries["Duration"].get())
            seats = int(self.entries["MaxSeats"].get())

            self.manager.createFlight(f_id, dest, date, duration, seats)

            messagebox.showinfo("Success", "Flight created successfully!")


            for entry in self.entries.values():
                entry.delete(0, 'end')

            self.refresh_list()

        except ValueError as e:
            messagebox.showerror("Input Error", f"Check your input: {e}")
        except RuntimeError as e:
            messagebox.showerror("Error", str(e))

    def cancel_flight(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Selection", "Please select a flight to cancel")
            return

        item = self.tree.item(selected[0])
        flight_id = item['values'][0]

        if self.manager.cancelFlight(int(flight_id)):
            messagebox.showinfo("Success", "Flight cancelled")
            self.refresh_list()
        else:
            messagebox.showerror("Error", "Could not cancel flight")

    def sort_flights(self, criteria):

        self.manager.sortFlights(criteria)
        self.refresh_list()

    def search_flights(self):

        dest = self.search_var.get()
        results = self.manager.searchFlights(dest)
        self.refresh_list(results)

    def reset_search(self):
        self.search_var.set("")
        self.refresh_list()
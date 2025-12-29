import tkinter as tk
from tkinter import ttk, messagebox
import airline_backend


class RouteTab(ttk.Frame):
    def __init__(self, parent, manager):
        super().__init__(parent)
        self.manager = manager
        self.setup_ui()

    def setup_ui(self):

        control_frame = ttk.LabelFrame(self, text="Plan Trip (Search Route)")
        control_frame.pack(fill="x", padx=10, pady=10)

        ttk.Label(control_frame, text="From (Origin):").pack(side="left", padx=5)
        self.ent_from = ttk.Entry(control_frame)
        self.ent_from.pack(side="left", padx=5)

        ttk.Label(control_frame, text="To (Destination):").pack(side="left", padx=5)
        self.ent_to = ttk.Entry(control_frame)
        self.ent_to.pack(side="left", padx=5)

        ttk.Button(control_frame, text="Find Best Route", command=self.find_route).pack(side="left", padx=10)


        result_frame = ttk.LabelFrame(self, text="Route Itinerary")
        result_frame.pack(fill="both", expand=True, padx=10, pady=10)

        columns = ("Step", "Flight ID", "From", "To", "Date", "Duration")
        self.tree = ttk.Treeview(result_frame, columns=columns, show="headings")

        self.tree.heading("Step", text="#")
        self.tree.heading("Flight ID", text="Flight ID")
        self.tree.heading("From", text="From")
        self.tree.heading("To", text="To")
        self.tree.heading("Date", text="Date")
        self.tree.heading("Duration", text="Duration")

        self.tree.column("Step", width=30, anchor="center")
        self.tree.column("Flight ID", width=60, anchor="center")

        self.tree.pack(fill="both", expand=True)

        self.lbl_summary = ttk.Label(result_frame, text="Ready to search.")
        self.lbl_summary.pack(pady=5)

    def find_route(self):
        origin = self.ent_from.get().strip()
        dest = self.ent_to.get().strip()

        if not origin or not dest:
            messagebox.showwarning("Warning", "Please enter both Start and End cities.")
            return


        for item in self.tree.get_children():
            self.tree.delete(item)


        route = self.manager.findRoute(origin, dest)

        if not route:
            messagebox.showinfo("Result", "No route found between these cities.\nTry adding connection flights.")
            self.lbl_summary.config(text="Status: No route found.")
        else:
            total_duration = 0
            for i, flight in enumerate(route):
                self.tree.insert("", "end", values=(
                    i + 1,
                    flight.getId(),
                    flight.getOrigin(),
                    flight.getDestination(),
                    flight.getDateTime(),
                    f"{flight.getDuration()} min"
                ))
                total_duration += flight.getDuration()

            self.lbl_summary.config(text=f"Found: {len(route)} flights | Total Flight Time: {total_duration} min")
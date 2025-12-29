from tkinter import ttk, messagebox
import airline_backend


class PassengerTab(ttk.Frame):
    def __init__(self, parent, manager):
        super().__init__(parent)
        self.manager = manager
        self.setup_ui()

    def setup_ui(self):
        list_frame = ttk.LabelFrame(self, text="Passenger List")
        list_frame.pack(side="left", fill="both", expand=True, padx=5, pady=5)

        columns = ("ID", "Name", "Passport", "Phone")
        self.tree = ttk.Treeview(list_frame, columns=columns, show="headings")
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)
        self.tree.pack(fill="both", expand=True)

        form_frame = ttk.LabelFrame(self, text="Add Passenger")
        form_frame.pack(side="right", fill="y", padx=5, pady=5)

        self.entries = {}
        fields = ["Name", "Passport", "Phone", "Email", "Address", "BirthDate"]
        for field in fields:
            ttk.Label(form_frame, text=field + ":").pack(anchor="w", padx=5)
            entry = ttk.Entry(form_frame)
            entry.pack(fill="x", padx=5, pady=2)
            self.entries[field] = entry

        ttk.Button(form_frame, text="Add", command=self.add_passenger).pack(pady=10, fill="x", padx=5)
        ttk.Button(form_frame, text="Refresh", command=self.refresh_list).pack(pady=5, fill="x", padx=5)

    def refresh_list(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        passengers = self.manager.getAllPassengers()
        for p in passengers:
            self.tree.insert("", "end", values=(p.getId(), p.getName(), p.getPassport(), p.getPhone()))

    def add_passenger(self):
        d = {f: self.entries[f].get().strip() for f in self.entries}
        try:
            new_id = self.manager.createPassenger(d["Name"], d["Passport"], d["Phone"], d["Email"], d["Address"],
                                                  d["BirthDate"])
            messagebox.showinfo("Success", f"Passenger added! ID: {new_id}")

            for entry in self.entries.values():
                entry.delete(0, 'end')

            self.refresh_list()

        except ValueError as e:
            messagebox.showerror("Error", str(e))
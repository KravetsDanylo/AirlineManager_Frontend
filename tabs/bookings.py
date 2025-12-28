
from tkinter import ttk, messagebox
import airline_backend


class BookingTab(ttk.Frame):
    def __init__(self, parent, manager):
        super().__init__(parent)
        self.manager = manager
        self.setup_ui()

    def setup_ui(self):

        top_pane = ttk.Frame(self)
        top_pane.pack(fill="x", padx=5, pady=5)


        book_frame = ttk.LabelFrame(top_pane, text="Book Ticket")
        book_frame.pack(side="left", fill="both", expand=True, padx=5)

        grid_opts = {'padx': 5, 'pady': 5}

        ttk.Label(book_frame, text="Flight ID:").grid(row=0, column=0, **grid_opts)
        self.ent_flight_id = ttk.Entry(book_frame, width=10)
        self.ent_flight_id.grid(row=0, column=1, **grid_opts)

        ttk.Label(book_frame, text="Pass ID:").grid(row=0, column=2, **grid_opts)
        self.ent_pass_id = ttk.Entry(book_frame, width=10)
        self.ent_pass_id.grid(row=0, column=3, **grid_opts)

        ttk.Label(book_frame, text="Price:").grid(row=1, column=0, **grid_opts)
        self.ent_price = ttk.Entry(book_frame, width=10)
        self.ent_price.grid(row=1, column=1, **grid_opts)

        ttk.Label(book_frame, text="Class:").grid(row=1, column=2, **grid_opts)
        self.cb_class = ttk.Combobox(book_frame, values=["Economy", "Business", "First Class"], state="readonly",
                                     width=12)
        self.cb_class.current(0)
        self.cb_class.grid(row=1, column=3, **grid_opts)

        ttk.Button(book_frame, text="Book", command=self.book_ticket).grid(row=2, column=0, columnspan=4, pady=10)


        cancel_frame = ttk.LabelFrame(top_pane, text="Cancel Ticket")
        cancel_frame.pack(side="right", fill="both", expand=True, padx=5)

        ttk.Label(cancel_frame, text="Ticket ID:").pack(pady=5)
        self.ent_ticket_cancel = ttk.Entry(cancel_frame)
        self.ent_ticket_cancel.pack(pady=5)
        ttk.Button(cancel_frame, text="Cancel", command=self.cancel_ticket).pack(pady=5)


        list_frame = ttk.LabelFrame(self, text="All Tickets List")
        list_frame.pack(fill="both", expand=True, padx=5, pady=5)

        ttk.Button(list_frame, text="Refresh", command=self.refresh_tickets).pack(anchor="e", padx=5)

        columns = ("T_ID", "F_ID", "Passenger", "Class", "Price")
        self.tree = ttk.Treeview(list_frame, columns=columns, show="headings")

        self.tree.heading("T_ID", text="Ticket ID")
        self.tree.heading("F_ID", text="Flight ID")
        self.tree.heading("Passenger", text="Passenger")
        self.tree.heading("Class", text="Class")
        self.tree.heading("Price", text="Price")

        self.tree.column("T_ID", width=60, anchor="center")
        self.tree.column("F_ID", width=60, anchor="center")
        self.tree.column("Price", width=70, anchor="e")

        self.tree.pack(fill="both", expand=True)

    def refresh_tickets(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        tickets = self.manager.getAllTickets()


        for t in tickets:
            p_name = t.getPassenger().getName() if t.getPassenger() else "Unknown"
            self.tree.insert("", "end", values=(
                t.getId(),
                t.getFlightId(),
                p_name,
                t.getSeatClassStr(),
                f"${t.getPrice():.2f}"
            ))

    def book_ticket(self):
        try:
            f_id = int(self.ent_flight_id.get())
            p_id = int(self.ent_pass_id.get())
            price = float(self.ent_price.get())

            val = self.cb_class.get()
            if val == "Business":
                s_class = airline_backend.SeatClass.BUSINESS
            elif val == "First Class":
                s_class = airline_backend.SeatClass.FIRST_CLASS
            else:
                s_class = airline_backend.SeatClass.ECONOMY

            self.manager.bookTicket(f_id, p_id, price, s_class)
            messagebox.showinfo("Success", "Ticket booked!")


            self.ent_flight_id.delete(0, 'end')
            self.ent_pass_id.delete(0, 'end')
            self.ent_price.delete(0, 'end')

            self.refresh_tickets()

        except ValueError:
            messagebox.showerror("Input Error", "Check IDs (int) and Price (number).")
        except RuntimeError as e:
            messagebox.showerror("Error", str(e))

    def cancel_ticket(self):
        try:
            t_id = int(self.ent_ticket_cancel.get())
            if self.manager.cancelTicket(t_id):
                messagebox.showinfo("Success", "Ticket cancelled")
                self.ent_ticket_cancel.delete(0, 'end')
                self.refresh_tickets()
            else:
                messagebox.showerror("Error", "Ticket ID not found")
        except ValueError:
            messagebox.showerror("Error", "Ticket ID must be an integer")
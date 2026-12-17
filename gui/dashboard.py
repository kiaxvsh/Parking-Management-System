
import tkinter as tk
from tkinter import ttk, messagebox

from services.parking_service import ParkingService
from utils.serializer import Serializer
from utils.localization import Localization


class ParkingDashboard:

    def __init__(self, root):
        self.root = root
        self.service = ParkingService(capacity=50)
        self.serializer = Serializer()
        self.localization = Localization("en")

        self.pending_payment_id = None

        self.root.title("Parking Management System")
        self.root.geometry("1150x750")
        self.root.minsize(950, 650)
        self.root.configure(bg="#101827")

        self.setup_style()
        self.create_header()
        self.create_statistics()
        self.create_export_buttons()
        self.create_tabs()

        self.refresh_all()

    # ==============================
    # STYLE
    # ==============================

    def setup_style(self):
        style = ttk.Style()

        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure(
            "TNotebook",
            background="#101827",
            borderwidth=0
        )

        style.configure(
            "TNotebook.Tab",
            padding=(16, 10),
            font=("Arial", 10, "bold")
        )

        style.configure(
            "Treeview",
            rowheight=28,
            font=("Arial", 10)
        )

        style.configure(
            "Treeview.Heading",
            font=("Arial", 10, "bold")
        )

        style.configure(
            "TButton",
            padding=7,
            font=("Arial", 9, "bold")
        )

    # ==============================
    # HEADER
    # ==============================

    def create_header(self):
        header = tk.Frame(
            self.root,
            bg="#17243a",
            padx=20,
            pady=16
        )

        header.pack(fill="x")

        tk.Label(
            header,
            text="PARKING MANAGEMENT SYSTEM",
            bg="#17243a",
            fg="white",
            font=("Arial", 19, "bold")
        ).pack(side="left")

        language_frame = tk.Frame(header, bg="#17243a")
        language_frame.pack(side="right")

        tk.Label(
            language_frame,
            text="Language:",
            bg="#17243a",
            fg="white"
        ).pack(side="left", padx=5)

        self.language_box = ttk.Combobox(
            language_frame,
            values=["English", "Русский"],
            state="readonly",
            width=12
        )

        self.language_box.current(0)
        self.language_box.pack(side="left")

        self.language_box.bind(
            "<<ComboboxSelected>>",
            self.change_language
        )

    # ==============================
    # STATISTICS
    # ==============================

    def create_statistics(self):
        self.stats_frame = tk.Frame(
            self.root,
            bg="#101827",
            padx=12,
            pady=12
        )

        self.stats_frame.pack(fill="x")

        self.stat_labels = {}

        statistics = [
            ("active_vehicles", "PARKED VEHICLES"),
            ("available_spaces", "AVAILABLE SPACES"),
            ("revenue", "REVENUE ($)"),
            ("unpaid_amount", "UNPAID ($)")
        ]

        for key, title in statistics:

            card = tk.Frame(
                self.stats_frame,
                bg="#1c2d46",
                padx=18,
                pady=12
            )

            card.pack(
                side="left",
                fill="both",
                expand=True,
                padx=5
            )

            tk.Label(
                card,
                text=title,
                bg="#1c2d46",
                fg="#9fb4d0",
                font=("Arial", 9, "bold")
            ).pack(anchor="w")

            value_label = tk.Label(
                card,
                text="0",
                bg="#1c2d46",
                fg="white",
                font=("Arial", 20, "bold")
            )

            value_label.pack(anchor="w")

            self.stat_labels[key] = value_label

    # ==============================
    # EXPORT BUTTONS
    # ==============================

    def create_export_buttons(self):

        export_frame = ttk.Frame(
            self.root,
            padding=(15, 5)
        )

        export_frame.pack(fill="x")

        ttk.Label(
            export_frame,
            text="Export Parking Records:"
        ).pack(side="left", padx=5)

        ttk.Button(
            export_frame,
            text="Export JSON",
            command=lambda: self.export_records("JSON")
        ).pack(side="left", padx=5)

        ttk.Button(
            export_frame,
            text="Export XML",
            command=lambda: self.export_records("XML")
        ).pack(side="left", padx=5)

        ttk.Button(
            export_frame,
            text="Export Binary",
            command=lambda: self.export_records("Binary")
        ).pack(side="left", padx=5)

    # ==============================
    # TABS
    # ==============================

    def create_tabs(self):

        self.notebook = ttk.Notebook(self.root)

        self.notebook.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=10
        )

        self.entry_tab = ttk.Frame(
            self.notebook,
            padding=20
        )

        self.exit_tab = ttk.Frame(
            self.notebook,
            padding=20
        )

        self.parked_tab = ttk.Frame(
            self.notebook,
            padding=12
        )

        self.history_tab = ttk.Frame(
            self.notebook,
            padding=12
        )

        self.notebook.add(
            self.entry_tab,
            text="Vehicle Entry"
        )

        self.notebook.add(
            self.exit_tab,
            text="Vehicle Exit"
        )

        self.notebook.add(
            self.parked_tab,
            text="Parked Vehicles"
        )

        self.notebook.add(
            self.history_tab,
            text="History"
        )

        self.build_entry_tab()
        self.build_exit_tab()
        self.build_parked_tab()
        self.build_history_tab()

    # ==============================
    # VEHICLE ENTRY
    # ==============================

    def build_entry_tab(self):

        form = ttk.LabelFrame(
            self.entry_tab,
            text="Register New Vehicle",
            padding=20
        )

        form.pack(
            fill="x",
            anchor="nw"
        )

        self.entry_vars = {}

        fields = [
            ("Plate Number", "plate"),
            ("Owner Name", "owner"),
            ("Brand", "brand"),
            ("Color", "color")
        ]

        for row, (label, key) in enumerate(fields):

            ttk.Label(
                form,
                text=label
            ).grid(
                row=row,
                column=0,
                sticky="w",
                padx=10,
                pady=9
            )

            variable = tk.StringVar()

            self.entry_vars[key] = variable

            ttk.Entry(
                form,
                textvariable=variable,
                width=35
            ).grid(
                row=row,
                column=1,
                sticky="w",
                padx=10,
                pady=9
            )

        ttk.Label(
            form,
            text="Vehicle Type"
        ).grid(
            row=4,
            column=0,
            sticky="w",
            padx=10,
            pady=9
        )

        self.vehicle_type = tk.StringVar(value="Car")

        ttk.Combobox(
            form,
            textvariable=self.vehicle_type,
            values=["Car", "Motorcycle", "Truck"],
            state="readonly",
            width=32
        ).grid(
            row=4,
            column=1,
            sticky="w",
            padx=10,
            pady=9
        )

        ttk.Button(
            form,
            text="Register Entry",
            command=self.register_entry
        ).grid(
            row=5,
            column=1,
            sticky="w",
            padx=10,
            pady=15
        )

    # ==============================
    # VEHICLE EXIT
    # ==============================

    def build_exit_tab(self):

        form = ttk.LabelFrame(
            self.exit_tab,
            text="Vehicle Exit and Payment",
            padding=20
        )

        form.pack(
            fill="x",
            anchor="nw"
        )

        ttk.Label(
            form,
            text="Plate Number"
        ).grid(
            row=0,
            column=0,
            padx=10,
            pady=10,
            sticky="w"
        )

        self.exit_plate = tk.StringVar()

        ttk.Entry(
            form,
            textvariable=self.exit_plate,
            width=35
        ).grid(
            row=0,
            column=1,
            padx=10,
            pady=10
        )

        ttk.Label(
            form,
            text="Discount (%)"
        ).grid(
            row=1,
            column=0,
            padx=10,
            pady=10,
            sticky="w"
        )

        self.discount = tk.StringVar(value="0")

        ttk.Entry(
            form,
            textvariable=self.discount,
            width=35
        ).grid(
            row=1,
            column=1,
            padx=10,
            pady=10
        )

        ttk.Button(
            form,
            text="Calculate Exit Fee",
            command=self.calculate_exit
        ).grid(
            row=2,
            column=1,
            sticky="w",
            padx=10,
            pady=15
        )

        self.fee_label = ttk.Label(
            form,
            text="No exit calculation yet.",
            font=("Arial", 11, "bold")
        )

        self.fee_label.grid(
            row=3,
            column=0,
            columnspan=2,
            sticky="w",
            padx=10,
            pady=10
        )

        self.pay_button = ttk.Button(
            form,
            text="Confirm Payment",
            command=self.confirm_payment,
            state="disabled"
        )

        self.pay_button.grid(
            row=4,
            column=1,
            sticky="w",
            padx=10,
            pady=15
        )

    # ==============================
    # PARKED VEHICLES
    # ==============================

    def build_parked_tab(self):

        columns = (
            "plate_number",
            "owner_name",
            "brand",
            "vehicle_type",
            "spot_number",
            "entry_time"
        )

        self.parked_tree = self.create_table(
            self.parked_tab,
            columns
        )

    # ==============================
    # HISTORY
    # ==============================

    def build_history_tab(self):

        columns = (
            "id",
            "plate_number",
            "owner_name",
            "vehicle_type",
            "spot_number",
            "entry_time",
            "exit_time",
            "total_cost",
            "is_paid"
        )

        self.history_tree = self.create_table(
            self.history_tab,
            columns
        )

    # ==============================
    # TABLE CREATION
    # ==============================

    def create_table(self, parent, columns):

        frame = ttk.Frame(parent)

        frame.pack(
            fill="both",
            expand=True
        )

        tree = ttk.Treeview(
            frame,
            columns=columns,
            show="headings"
        )

        for column in columns:

            tree.heading(
                column,
                text=column.replace("_", " ").title()
            )

            tree.column(
                column,
                width=130,
                minwidth=85,
                anchor="center"
            )

        y_scroll = ttk.Scrollbar(
            frame,
            orient="vertical",
            command=tree.yview
        )

        x_scroll = ttk.Scrollbar(
            frame,
            orient="horizontal",
            command=tree.xview
        )

        tree.configure(
            yscrollcommand=y_scroll.set,
            xscrollcommand=x_scroll.set
        )

        tree.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        y_scroll.grid(
            row=0,
            column=1,
            sticky="ns"
        )

        x_scroll.grid(
            row=1,
            column=0,
            sticky="ew"
        )

        frame.rowconfigure(0, weight=1)
        frame.columnconfigure(0, weight=1)

        return tree

    # ==============================
    # REGISTER ENTRY
    # ==============================

    def register_entry(self):

        v = self.entry_vars

        result = self.service.register_entry(
            v["plate"].get(),
            v["owner"].get(),
            v["brand"].get(),
            v["color"].get(),
            self.vehicle_type.get()
        )

        if result["success"]:

            messagebox.showinfo(
                "Success",
                f'{result["message"]}\n'
                f'Parking Spot: {result["spot_number"]}'
            )

            for variable in v.values():
                variable.set("")

            self.refresh_all()

        else:

            messagebox.showerror(
                "Registration Error",
                result["message"]
            )

    # ==============================
    # CALCULATE EXIT
    # ==============================

    def calculate_exit(self):

        if self.pending_payment_id is not None:
            messagebox.showwarning(
                "Pending Payment",
                "Please complete the previous payment first."
            )
            return

        result = self.service.register_exit(
            self.exit_plate.get(),
            self.discount.get()
        )

        if not result["success"]:

            messagebox.showerror(
                "Exit Error",
                result["message"]
            )

            return

        self.pending_payment_id = result["record_id"]

        self.fee_label.configure(
            text=(
                f'Plate: {result["plate_number"]} | '
                f'Hours: {result["duration_hours"]} | '
                f'Rate: ${result["hourly_rate"]}/hour | '
                f'Discount: {result["discount"]}% | '
                f'Total: ${result["total_cost"]:.2f}'
            )
        )

        self.pay_button.configure(
            state="normal"
        )

        self.refresh_all()

    # ==============================
    # CONFIRM PAYMENT
    # ==============================

    def confirm_payment(self):

        if self.pending_payment_id is None:
            return

        result = self.service.register_payment(
            self.pending_payment_id
        )

        if result["success"]:

            messagebox.showinfo(
                "Payment",
                result["message"]
            )

            self.pending_payment_id = None

            self.pay_button.configure(
                state="disabled"
            )

            self.exit_plate.set("")
            self.discount.set("0")

            self.fee_label.configure(
                text="Payment completed."
            )

            self.refresh_all()

        else:

            messagebox.showerror(
                "Payment Error",
                result["message"]
            )

    # ==============================
    # EXPORT RECORDS
    # ==============================

    def export_records(self, file_format):

        records = self.service.get_history()

        try:

            if file_format == "JSON":

                path = self.serializer.save_json(records)

            elif file_format == "XML":

                path = self.serializer.save_xml(records)

            elif file_format == "Binary":

                path = self.serializer.save_binary(records)

            else:
                return

            messagebox.showinfo(
                "Export Successful",
                f"Records exported successfully!\n\nFile:\n{path}"
            )

        except Exception as error:

            messagebox.showerror(
                "Export Error",
                str(error)
            )

    # ==============================
    # REFRESH DASHBOARD
    # ==============================

    def refresh_all(self):

        stats = self.service.get_dashboard_data()

        for key, label in self.stat_labels.items():

            value = stats[key]

            if isinstance(value, float):
                label.configure(text=f"{value:.2f}")
            else:
                label.configure(text=str(value))

        self.fill_table(
            self.parked_tree,
            self.service.get_active_vehicles(),
            (
                "plate_number",
                "owner_name",
                "brand",
                "vehicle_type",
                "spot_number",
                "entry_time"
            )
        )

        self.fill_table(
            self.history_tree,
            self.service.get_history(),
            (
                "id",
                "plate_number",
                "owner_name",
                "vehicle_type",
                "spot_number",
                "entry_time",
                "exit_time",
                "total_cost",
                "is_paid"
            )
        )

    # ==============================
    # FILL TABLE
    # ==============================

    @staticmethod
    def fill_table(tree, records, columns):

        tree.delete(
            *tree.get_children()
        )

        for record in records:

            values = []

            for column in columns:

                value = record.get(column)

                if column == "is_paid":
                    value = "Yes" if value else "No"

                if value is None:
                    value = ""

                values.append(value)

            tree.insert(
                "",
                "end",
                values=values
            )

    # ==============================
    # LANGUAGE
    # ==============================

    def change_language(self, _event=None):

        language = (
            "ru"
            if self.language_box.get() == "Русский"
            else "en"
        )

        self.localization.set_language(language)

        self.root.title(
            self.localization.get("title")
        )

        messagebox.showinfo(
            "Language",
            "Window language setting changed. "
            "Other interface labels are currently in English."
        )


# ==============================
# RUN APPLICATION
# ==============================

def run_app():

    root = tk.Tk()

    ParkingDashboard(root)

    root.mainloop()

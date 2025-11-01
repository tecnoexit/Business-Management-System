import reflex as rx
from typing import TypedDict, Optional
import datetime


class InvoiceItem(TypedDict):
    product_id: int
    product_name: str
    quantity: int
    price: float


class Invoice(TypedDict):
    id: str
    customer_id: int
    customer_name: str
    date: str
    items: list[InvoiceItem]
    total: float
    status: str


class InvoiceState(rx.State):
    """State for managing invoices."""

    invoices: list[Invoice] = [
        {
            "id": "INV-001",
            "customer_id": 1,
            "customer_name": "Global Imports",
            "date": "2024-05-28",
            "items": [
                {
                    "product_id": 1,
                    "product_name": "Quantum Laptop",
                    "quantity": 1,
                    "price": 150.0,
                }
            ],
            "total": 150.0,
            "status": "Paid",
        },
        {
            "id": "INV-002",
            "customer_id": 2,
            "customer_name": "Local Retailers Co.",
            "date": "2024-05-28",
            "items": [
                {
                    "product_id": 3,
                    "product_name": "Ergonomic Office Chair",
                    "quantity": 2,
                    "price": 150.25,
                }
            ],
            "total": 300.5,
            "status": "Paid",
        },
        {
            "id": "INV-003",
            "customer_id": 3,
            "customer_name": "Tech Innovators",
            "date": "2024-05-27",
            "items": [
                {
                    "product_id": 2,
                    "product_name": "AI Operating System",
                    "quantity": 3,
                    "price": 400.0,
                }
            ],
            "total": 1200.0,
            "status": "Pending",
        },
        {
            "id": "INV-004",
            "customer_id": 4,
            "customer_name": "Green Grocers",
            "date": "2024-04-15",
            "items": [
                {
                    "product_id": 1,
                    "product_name": "Quantum Laptop",
                    "quantity": 1,
                    "price": 750.25,
                }
            ],
            "total": 750.25,
            "status": "Overdue",
        },
    ]
    search_query: str = ""
    filter_status: str = "All"
    filter_customer: str = "All"
    filter_date_start: Optional[str] = None
    filter_date_end: Optional[str] = None
    selected_invoice: Optional[Invoice] = None
    show_detail_modal: bool = False

    @rx.event
    def set_search_query(self, query: str):
        self.search_query = query

    @rx.event
    def set_filter_status(self, status: str):
        self.filter_status = status

    @rx.event
    def set_filter_customer(self, customer: str):
        self.filter_customer = customer

    @rx.event
    def set_filter_date_start(self, date: str):
        self.filter_date_start = date

    @rx.event
    def set_filter_date_end(self, date: str):
        self.filter_date_end = date

    @rx.event
    def toggle_detail_modal(self):
        self.show_detail_modal = not self.show_detail_modal

    @rx.event
    def view_invoice(self, invoice_id: str):
        invoice = next((i for i in self.invoices if i["id"] == invoice_id), None)
        if invoice:
            self.selected_invoice = invoice
            self.show_detail_modal = True

    @rx.var
    def filtered_invoices(self) -> list[Invoice]:
        query = self.search_query.lower()
        invoices = self.invoices
        if self.search_query:
            invoices = [
                i
                for i in invoices
                if query in i["id"].lower() or query in i["customer_name"].lower()
            ]
        if self.filter_status != "All":
            invoices = [i for i in invoices if i["status"] == self.filter_status]
        if self.filter_customer != "All":
            invoices = [
                i for i in invoices if i["customer_name"] == self.filter_customer
            ]
        if self.filter_date_start:
            invoices = [i for i in invoices if i["date"] >= self.filter_date_start]
        if self.filter_date_end:
            invoices = [i for i in invoices if i["date"] <= self.filter_date_end]
        return invoices
import reflex as rx
from typing import TypedDict


class NavItem(TypedDict):
    name: str
    icon: str
    page: str


class Transaction(TypedDict):
    id: str
    name: str
    date: str
    amount: float
    status: str


class BaseState(rx.State):
    """The base state for the app."""

    active_page: str = "Dashboard"
    sidebar_collapsed: bool = False
    nav_items: list[NavItem] = [
        {"name": "Dashboard", "icon": "layout-grid", "page": "/"},
        {"name": "Customers", "icon": "users", "page": "/customers"},
        {"name": "Suppliers", "icon": "truck", "page": "/suppliers"},
        {"name": "Products", "icon": "package", "page": "/products"},
        {"name": "Locations", "icon": "map-pin", "page": "/locations"},
        {"name": "Users", "icon": "user-cog", "page": "/users"},
        {"name": "Invoices", "icon": "receipt", "page": "/invoices"},
        {"name": "Point of Sale", "icon": "shopping-cart", "page": "/pos"},
    ]
    total_customers: int = 1256
    total_suppliers: int = 340
    total_products: int = 8790
    total_revenue: float = 542300.8
    recent_transactions: list[Transaction] = [
        {
            "id": "INV-001",
            "name": "John Doe",
            "date": "2024-05-28",
            "amount": 150.0,
            "status": "Paid",
        },
        {
            "id": "INV-002",
            "name": "Jane Smith",
            "date": "2024-05-28",
            "amount": 300.5,
            "status": "Paid",
        },
        {
            "id": "INV-003",
            "name": "ACME Corp",
            "date": "2024-05-27",
            "amount": 1200.0,
            "status": "Pending",
        },
        {
            "id": "INV-004",
            "name": "Tech Solutions",
            "date": "2024-05-27",
            "amount": 750.25,
            "status": "Paid",
        },
        {
            "id": "INV-005",
            "name": "Mike Johnson",
            "date": "2024-05-26",
            "amount": 80.0,
            "status": "Overdue",
        },
    ]

    @rx.event
    def set_active_page(self, page: str):
        self.active_page = page

    @rx.event
    def go_to_page(self, page: str):
        self.active_page = page
        return rx.redirect(self.page_routes[page])

    @rx.event
    def toggle_sidebar(self):
        self.sidebar_collapsed = not self.sidebar_collapsed

    @rx.var
    def page_routes(self) -> dict[str, str]:
        return {item["name"]: item["page"] for item in self.nav_items}
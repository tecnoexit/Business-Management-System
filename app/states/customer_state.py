import reflex as rx
from typing import TypedDict


class Customer(TypedDict):
    id: int
    name: str
    email: str
    phone: str
    address: str
    total_purchases: float
    join_date: str


from typing import Optional


class CustomerState(rx.State):
    """State for managing customers."""

    customers: list[Customer] = [
        {
            "id": 1,
            "name": "Global Imports",
            "email": "contact@globalimports.com",
            "phone": "(555) 123-4567",
            "address": "123 Import Lane, Trade City, TX",
            "total_purchases": 15000.0,
            "join_date": "2023-01-15",
        },
        {
            "id": 2,
            "name": "Local Retailers Co.",
            "email": "sales@localretailers.com",
            "phone": "(555) 987-6543",
            "address": "456 Retail Row, Shopville, CA",
            "total_purchases": 25000.5,
            "join_date": "2022-11-20",
        },
        {
            "id": 3,
            "name": "Tech Innovators",
            "email": "support@techinnovators.net",
            "phone": "(555) 555-1212",
            "address": "789 Silicon Ave, Tech Park, WA",
            "total_purchases": 7500.75,
            "join_date": "2023-03-10",
        },
        {
            "id": 4,
            "name": "Green Grocers",
            "email": "orders@greengrocers.com",
            "phone": "(555) 234-5678",
            "address": "321 Organic Way, Farmtown, FL",
            "total_purchases": 3200.0,
            "join_date": "2023-05-01",
        },
        {
            "id": 5,
            "name": "Fashion Forward",
            "email": "style@fashionforward.com",
            "phone": "(555) 876-5432",
            "address": "654 Chic St, Metro City, NY",
            "total_purchases": 48000.9,
            "join_date": "2021-08-25",
        },
        {
            "id": 6,
            "name": "Home Essentials",
            "email": "info@homeessentials.com",
            "phone": "(555) 345-6789",
            "address": "987 Comfort Dr, Suburbia, IL",
            "total_purchases": 9800.2,
            "join_date": "2023-02-18",
        },
    ]
    search_query: str = ""
    show_modal: bool = False
    form_data: dict = {}
    editing_customer_id: Optional[int] = None

    @rx.event
    def toggle_modal(self):
        self.show_modal = not self.show_modal

    @rx.event
    def reset_form_and_show_modal(self):
        self.editing_customer_id = None
        self.form_data = {}
        self.show_modal = True

    @rx.event
    def edit_customer(self, customer_id: int):
        customer = next((c for c in self.customers if c["id"] == customer_id), None)
        if customer:
            self.editing_customer_id = customer_id
            self.form_data = {
                "name": customer["name"],
                "email": customer["email"],
                "phone": customer["phone"],
                "address": customer["address"],
            }
            self.show_modal = True

    @rx.event
    def save_customer(self, form_data: dict):
        self.form_data = form_data
        if self.editing_customer_id is not None:
            customer_idx = next(
                (
                    i
                    for i, c in enumerate(self.customers)
                    if c["id"] == self.editing_customer_id
                ),
                None,
            )
            if customer_idx is not None:
                self.customers[customer_idx]["name"] = self.form_data.get("name", "")
                self.customers[customer_idx]["email"] = self.form_data.get("email", "")
                self.customers[customer_idx]["phone"] = self.form_data.get("phone", "")
                self.customers[customer_idx]["address"] = self.form_data.get(
                    "address", ""
                )
        else:
            new_id = max((c["id"] for c in self.customers)) + 1 if self.customers else 1
            self.customers.append(
                {
                    "id": new_id,
                    "name": self.form_data.get("name", ""),
                    "email": self.form_data.get("email", ""),
                    "phone": self.form_data.get("phone", ""),
                    "address": self.form_data.get("address", ""),
                    "total_purchases": 0.0,
                    "join_date": "2024-05-29",
                }
            )
        self.show_modal = False

    @rx.event
    def delete_customer(self, customer_id: int):
        self.customers = [c for c in self.customers if c["id"] != customer_id]

    @rx.var
    def filtered_customers(self) -> list[Customer]:
        if not self.search_query.strip():
            return self.customers
        query = self.search_query.lower()
        return [
            c
            for c in self.customers
            if query in c["name"].lower()
            or query in c["email"].lower()
            or query in c["phone"].lower()
        ]

    @rx.event
    def set_search_query(self, query: str):
        self.search_query = query
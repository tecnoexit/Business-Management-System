import reflex as rx
from typing import TypedDict, Optional


class Supplier(TypedDict):
    id: int
    name: str
    contact_person: str
    email: str
    phone: str
    products_supplied: str


class SupplierState(rx.State):
    suppliers: list[Supplier] = [
        {
            "id": 1,
            "name": "Tech Components Inc.",
            "contact_person": "Alice Johnson",
            "email": "alice@techcomponents.com",
            "phone": "(555) 111-2222",
            "products_supplied": "Microchips, Processors",
        },
        {
            "id": 2,
            "name": "Global Raw Materials",
            "contact_person": "Bob Williams",
            "email": "bob@globalraw.com",
            "phone": "(555) 333-4444",
            "products_supplied": "Plastics, Metals",
        },
    ]
    search_query: str = ""
    show_modal: bool = False
    form_data: dict = {}
    editing_supplier_id: Optional[int] = None

    @rx.event
    def toggle_modal(self):
        self.show_modal = not self.show_modal
        if not self.show_modal:
            self.editing_supplier_id = None
            self.form_data = {}

    @rx.event
    def edit_supplier(self, supplier_id: int):
        supplier = next((s for s in self.suppliers if s["id"] == supplier_id), None)
        if supplier:
            self.editing_supplier_id = supplier_id
            self.form_data = supplier
            self.show_modal = True

    @rx.event
    def save_supplier(self, form_data: dict):
        self.form_data = form_data
        if self.editing_supplier_id is not None:
            supplier = next(
                (s for s in self.suppliers if s["id"] == self.editing_supplier_id), None
            )
            if supplier:
                supplier.update(self.form_data)
        else:
            new_id = max((s["id"] for s in self.suppliers)) + 1 if self.suppliers else 1
            self.suppliers.append(
                {
                    "id": new_id,
                    "name": self.form_data.get("name", ""),
                    "contact_person": self.form_data.get("contact_person", ""),
                    "email": self.form_data.get("email", ""),
                    "phone": self.form_data.get("phone", ""),
                    "products_supplied": self.form_data.get("products_supplied", ""),
                }
            )
        self.toggle_modal()
        yield

    @rx.event
    def delete_supplier(self, supplier_id: int):
        self.suppliers = [s for s in self.suppliers if s["id"] != supplier_id]

    @rx.var
    def filtered_suppliers(self) -> list[Supplier]:
        if not self.search_query.strip():
            return self.suppliers
        query = self.search_query.lower()
        return [
            s
            for s in self.suppliers
            if query in s["name"].lower()
            or query in s["contact_person"].lower()
            or query in s["email"].lower()
        ]

    @rx.event
    def set_search_query(self, query: str):
        self.search_query = query
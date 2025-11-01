import reflex as rx
from typing import TypedDict, Optional
import datetime


class Product(TypedDict):
    id: int
    sku: str
    name: str
    category: str
    price: float
    stock: int
    supplier: str
    date_added: str


class ProductState(rx.State):
    """State for managing products."""

    products: list[Product] = [
        {
            "id": 1,
            "sku": "HW-001",
            "name": "Quantum Laptop",
            "category": "Electronics",
            "price": 2500.0,
            "stock": 25,
            "supplier": "Tech Components Inc.",
            "date_added": "2023-10-01",
        },
        {
            "id": 2,
            "sku": "SW-001",
            "name": "AI Operating System",
            "category": "Software",
            "price": 499.99,
            "stock": 150,
            "supplier": "Global Raw Materials",
            "date_added": "2023-09-15",
        },
        {
            "id": 3,
            "sku": "GD-001",
            "name": "Ergonomic Office Chair",
            "category": "Furniture",
            "price": 350.0,
            "stock": 40,
            "supplier": "Office Solutions Ltd.",
            "date_added": "2023-11-05",
        },
    ]
    search_query: str = ""
    show_modal: bool = False
    form_data: dict = {}
    editing_product_id: Optional[int] = None
    show_low_stock_only: bool = False
    category_filter: str = "All"

    @rx.var
    def categories(self) -> list[str]:
        return ["All"] + sorted(list(set((p["category"] for p in self.products))))

    @rx.event
    def toggle_modal(self):
        self.show_modal = not self.show_modal
        if not self.show_modal:
            self.editing_product_id = None
            self.form_data = {}

    @rx.event
    def edit_product(self, product_id: int):
        product = next((p for p in self.products if p["id"] == product_id), None)
        if product:
            self.editing_product_id = product_id
            self.form_data = product.copy()
            self.show_modal = True

    @rx.event
    def save_product(self, form_data: dict):
        form_data["price"] = float(form_data.get("price", 0))
        form_data["stock"] = int(form_data.get("stock", 0))
        if self.editing_product_id is not None:
            product_idx = next(
                (
                    i
                    for i, p in enumerate(self.products)
                    if p["id"] == self.editing_product_id
                ),
                None,
            )
            if product_idx is not None:
                self.products[product_idx].update(form_data)
        else:
            new_id = max((p["id"] for p in self.products), default=0) + 1
            new_product = {
                "id": new_id,
                "date_added": datetime.date.today().isoformat(),
                **form_data,
            }
            self.products.append(new_product)
        self.toggle_modal()
        yield

    @rx.event
    def delete_product(self, product_id: int):
        self.products = [p for p in self.products if p["id"] != product_id]

    @rx.var
    def filtered_products(self) -> list[Product]:
        query = self.search_query.lower()
        return [
            p
            for p in self.products
            if (query in p["name"].lower() or query in p["sku"].lower())
            and (self.category_filter == "All" or p["category"] == self.category_filter)
            and (not self.show_low_stock_only or p["stock"] < 50)
        ]

    @rx.event
    def set_search_query(self, query: str):
        self.search_query = query

    @rx.event
    def toggle_low_stock_filter(self):
        self.show_low_stock_only = not self.show_low_stock_only

    @rx.event
    def set_category_filter(self, category: str):
        self.category_filter = category

    @rx.event
    def update_product_stock(self, product_id: int, quantity_sold: int):
        product_idx = next(
            (i for i, p in enumerate(self.products) if p["id"] == product_id), None
        )
        if product_idx is not None:
            self.products[product_idx]["stock"] -= quantity_sold
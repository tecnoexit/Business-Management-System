import reflex as rx
from typing import TypedDict, Optional
import datetime
from app.states.product_state import ProductState, Product
from app.states.customer_state import CustomerState, Customer
from app.states.invoice_state import InvoiceState, Invoice, InvoiceItem


class CartItem(TypedDict):
    product_id: int
    sku: str
    name: str
    price: float
    quantity: int
    total: float


class POSState(rx.State):
    cart: list[CartItem] = []
    selected_customer_id: Optional[int] = None
    selected_customer_name: str = ""
    product_search_query: str = ""
    payment_method: str = "Cash"
    show_customer_modal: bool = False
    show_receipt_modal: bool = False
    receipt_data: Optional[Invoice] = None

    @rx.var
    async def search_products(self) -> list[Product]:
        product_state = await self.get_state(ProductState)
        query = self.product_search_query.lower()
        if not query:
            return product_state.products[:10]
        return [
            p
            for p in product_state.products
            if query in p["name"].lower() or query in p["sku"].lower()
        ]

    @rx.event
    def set_product_search_query(self, query: str):
        self.product_search_query = query

    @rx.event
    async def add_to_cart(self, product_id: int):
        product_state = await self.get_state(ProductState)
        product = next(
            (p for p in product_state.products if p["id"] == product_id), None
        )
        if not product:
            return
        existing_item = next(
            (item for item in self.cart if item["product_id"] == product_id), None
        )
        if existing_item:
            existing_item["quantity"] += 1
            existing_item["total"] = existing_item["quantity"] * existing_item["price"]
        else:
            self.cart.append(
                {
                    "product_id": product["id"],
                    "sku": product["sku"],
                    "name": product["name"],
                    "price": product["price"],
                    "quantity": 1,
                    "total": product["price"],
                }
            )

    @rx.event
    def remove_from_cart(self, product_id: int):
        self.cart = [item for item in self.cart if item["product_id"] != product_id]

    @rx.event
    def update_quantity(self, product_id: int, quantity: int):
        item = next(
            (item for item in self.cart if item["product_id"] == product_id), None
        )
        if item:
            item["quantity"] = int(quantity)
            if item["quantity"] <= 0:
                self.remove_from_cart(product_id)
            else:
                item["total"] = item["quantity"] * item["price"]

    @rx.var
    def cart_subtotal(self) -> float:
        return sum((item["total"] for item in self.cart))

    @rx.var
    def cart_tax(self) -> float:
        return self.cart_subtotal * 0.08

    @rx.var
    def cart_total(self) -> float:
        return self.cart_subtotal + self.cart_tax

    @rx.event
    def toggle_customer_modal(self):
        self.show_customer_modal = not self.show_customer_modal

    @rx.event
    async def select_customer(self, customer_id: int):
        self.selected_customer_id = customer_id
        customer_state = await self.get_state(CustomerState)
        customer = next(
            (c for c in customer_state.customers if c["id"] == customer_id), None
        )
        if customer:
            self.selected_customer_name = customer["name"]
        self.toggle_customer_modal()

    @rx.event
    async def complete_sale(self):
        if not self.cart or self.selected_customer_id is None:
            yield rx.toast.error("Cart is empty or no customer selected.")
            return
        invoice_state = await self.get_state(InvoiceState)
        product_state = await self.get_state(ProductState)
        new_invoice_id = f"INV-{len(invoice_state.invoices) + 1:03d}"
        invoice_items = [
            {
                "product_id": item["product_id"],
                "product_name": item["name"],
                "quantity": item["quantity"],
                "price": item["price"],
            }
            for item in self.cart
        ]
        new_invoice = {
            "id": new_invoice_id,
            "customer_id": self.selected_customer_id,
            "customer_name": self.selected_customer_name,
            "date": datetime.date.today().isoformat(),
            "items": invoice_items,
            "total": self.cart_total,
            "status": "Paid",
        }
        invoice_state.invoices.append(new_invoice)
        for item in self.cart:
            yield ProductState.update_product_stock(
                item["product_id"], item["quantity"]
            )
        self.receipt_data = new_invoice
        self.cart = []
        self.selected_customer_id = None
        self.selected_customer_name = ""
        self.product_search_query = ""
        self.show_receipt_modal = True
        yield rx.toast.success("Sale Completed Successfully!")

    @rx.event
    def toggle_receipt_modal(self):
        self.show_receipt_modal = not self.show_receipt_modal
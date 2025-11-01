import reflex as rx
from app.components.sidebar import sidebar
from app.components.dashboard import dashboard
from app.states.base_state import BaseState


def layout(main_content: rx.Component) -> rx.Component:
    """The main layout for the app."""
    return rx.el.div(
        sidebar(),
        rx.el.div(main_content, class_name="flex-1 bg-gray-50 overflow-y-auto"),
        class_name="flex h-screen w-screen bg-white font-['Poppins']",
    )


def index() -> rx.Component:
    return layout(dashboard())


from app.components.customer_page import customer_page as customers_page
from app.components.supplier_page import supplier_page as suppliers_page
from app.components.product_page import product_page as products_page
from app.components.location_page import location_page as locations_page
from app.components.user_page import user_page as users_page
from app.components.invoice_page import invoice_page as invoices_page
from app.components.pos_page import pos_page

app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(index, on_load=BaseState.set_active_page("Dashboard"))
app.add_page(
    customers_page, route="/customers", on_load=BaseState.set_active_page("Customers")
)
app.add_page(
    suppliers_page, route="/suppliers", on_load=BaseState.set_active_page("Suppliers")
)
app.add_page(
    products_page, route="/products", on_load=BaseState.set_active_page("Products")
)
app.add_page(
    locations_page, route="/locations", on_load=BaseState.set_active_page("Locations")
)
app.add_page(users_page, route="/users", on_load=BaseState.set_active_page("Users"))
app.add_page(
    invoices_page, route="/invoices", on_load=BaseState.set_active_page("Invoices")
)
app.add_page(pos_page, route="/pos", on_load=BaseState.set_active_page("Point of Sale"))
from app.states.product_state import ProductState
from app.states.location_state import LocationState
from app.states.user_state import UserState
from app.states.invoice_state import InvoiceState
from app.states.pos_state import POSState
from app.states.customer_state import CustomerState
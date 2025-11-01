import reflex as rx
from app.states.pos_state import POSState, CartItem
from app.states.product_state import Product
from app.states.customer_state import CustomerState, Customer


def product_search_item(product: Product) -> rx.Component:
    return rx.el.div(
        rx.image(
            src="/placeholder.svg", class_name="h-16 w-16 object-cover rounded-md"
        ),
        rx.el.div(
            rx.el.p(product["name"], class_name="font-semibold"),
            rx.el.p(f"SKU: {product['sku']}", class_name="text-sm text-gray-500"),
            rx.el.p(f"Stock: {product['stock']}", class_name="text-sm text-gray-500"),
        ),
        rx.el.p(f"${product['price']:.2f}", class_name="font-bold text-lg ml-auto"),
        on_click=lambda: POSState.add_to_cart(product["id"]),
        class_name="flex items-center gap-4 p-2 rounded-lg hover:bg-violet-50 cursor-pointer transition-colors",
    )


def cart_row(item: CartItem) -> rx.Component:
    return rx.el.tr(
        rx.el.td(item["name"], class_name="py-2"),
        rx.el.td(f"${item['price']:.2f}", class_name="py-2"),
        rx.el.td(
            rx.el.input(
                on_change=lambda val: POSState.update_quantity(item["product_id"], val),
                type="number",
                class_name="w-16 p-1 border rounded text-center",
                default_value=item["quantity"].to_string(),
            )
        ),
        rx.el.td(f"${item['total']:.2f}", class_name="py-2 font-semibold text-right"),
        rx.el.td(
            rx.el.button(
                rx.icon("trash-2", class_name="h-4 w-4"),
                on_click=lambda: POSState.remove_from_cart(item["product_id"]),
                class_name="p-2 text-red-500 hover:bg-red-100 rounded-full",
            )
        ),
    )


def customer_selection_modal() -> rx.Component:
    return rx.radix.primitives.dialog.root(
        rx.radix.primitives.dialog.content(
            rx.radix.primitives.dialog.title("Select Customer"),
            rx.el.div(
                rx.foreach(
                    CustomerState.filtered_customers,
                    lambda customer: rx.el.div(
                        rx.el.p(customer["name"]),
                        rx.el.p(customer["email"], class_name="text-sm text-gray-500"),
                        on_click=lambda: POSState.select_customer(customer["id"]),
                        class_name="p-2 hover:bg-gray-100 cursor-pointer rounded-md",
                    ),
                ),
                class_name="mt-4 max-h-80 overflow-y-auto",
            ),
            rx.radix.primitives.dialog.close(
                rx.el.button(
                    "Cancel",
                    on_click=POSState.toggle_customer_modal,
                    class_name="mt-4 px-4 py-2 bg-gray-200 rounded",
                )
            ),
            style={"max_width": "500px"},
        ),
        open=POSState.show_customer_modal,
    )


def receipt_modal() -> rx.Component:
    return rx.radix.primitives.dialog.root(
        rx.radix.primitives.dialog.content(
            rx.cond(
                POSState.receipt_data,
                rx.el.div(
                    rx.el.h2(
                        "Sale Complete!",
                        class_name="text-2xl font-bold text-center text-green-600 mb-4",
                    ),
                    rx.el.div(
                        rx.el.p(f"Invoice: {POSState.receipt_data['id']}"),
                        rx.el.p(f"Customer: {POSState.receipt_data['customer_name']}"),
                        class_name="mb-4",
                    ),
                    rx.el.table(
                        rx.el.tbody(
                            rx.foreach(
                                POSState.receipt_data["items"],
                                lambda item: rx.el.tr(
                                    rx.el.td(item["product_name"]),
                                    rx.el.td(
                                        f"{item['quantity']} x ${item['price']:.2f}"
                                    ),
                                    rx.el.td(
                                        f"${item['quantity'] * item['price']:.2f}",
                                        class_name="text-right",
                                    ),
                                ),
                            )
                        ),
                        class_name="w-full mb-4",
                    ),
                    rx.el.p(
                        f"Total: ${POSState.receipt_data['total']:.2f}",
                        class_name="text-xl font-bold text-right",
                    ),
                ),
                rx.el.p("No receipt data."),
            ),
            rx.radix.primitives.dialog.close(
                rx.el.button(
                    "Close",
                    on_click=POSState.toggle_receipt_modal,
                    class_name="mt-4 px-4 py-2 bg-gray-200 rounded",
                )
            ),
            style={"max_width": "400px"},
        ),
        open=POSState.show_receipt_modal,
    )


def pos_page() -> rx.Component:
    return rx.el.div(
        rx.el.h1("Point of Sale", class_name="text-3xl font-bold text-gray-800 mb-6"),
        rx.el.div(
            rx.el.div(
                rx.el.h2("Products", class_name="text-xl font-semibold mb-4"),
                rx.el.input(
                    placeholder="Search products by name or SKU...",
                    on_change=POSState.set_product_search_query.debounce(300),
                    class_name="w-full p-2 border rounded-md mb-4",
                ),
                rx.el.div(
                    rx.foreach(POSState.search_products, product_search_item),
                    class_name="space-y-2 overflow-y-auto h-[60vh]",
                ),
                class_name="w-1/2 bg-white p-6 rounded-lg shadow-md",
            ),
            rx.el.div(
                rx.el.h2("Cart", class_name="text-xl font-semibold mb-4"),
                rx.el.button(
                    rx.cond(
                        POSState.selected_customer_id,
                        POSState.selected_customer_name,
                        "Select Customer",
                    ),
                    on_click=POSState.toggle_customer_modal,
                    class_name="w-full p-2 mb-4 border rounded-md bg-violet-100 text-violet-700 font-semibold",
                ),
                rx.el.div(
                    rx.el.table(
                        rx.el.thead(
                            rx.el.tr(
                                rx.el.th("Product"),
                                rx.el.th("Price"),
                                rx.el.th("Qty"),
                                rx.el.th("Total"),
                                rx.el.th(""),
                            )
                        ),
                        rx.el.tbody(rx.foreach(POSState.cart, cart_row)),
                        class_name="w-full",
                    ),
                    class_name="overflow-y-auto h-[40vh] mb-4",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.el.p("Subtotal"),
                        rx.el.p(f"${POSState.cart_subtotal:.2f}"),
                        class_name="flex justify-between",
                    ),
                    rx.el.div(
                        rx.el.p("Tax (8%)"),
                        rx.el.p(f"${POSState.cart_tax:.2f}"),
                        class_name="flex justify-between",
                    ),
                    rx.el.div(
                        rx.el.p("Total", class_name="font-bold text-lg"),
                        rx.el.p(
                            f"${POSState.cart_total:.2f}",
                            class_name="font-bold text-lg",
                        ),
                        class_name="flex justify-between mt-2 pt-2 border-t",
                    ),
                    class_name="space-y-1 mb-4",
                ),
                rx.el.div(
                    rx.el.button(
                        "Complete Sale",
                        on_click=POSState.complete_sale,
                        disabled=~(
                            (POSState.cart.length() > 0)
                            & POSState.selected_customer_id.is_not_none()
                        ),
                        class_name="w-full p-4 bg-green-600 text-white font-bold rounded-lg hover:bg-green-700 disabled:bg-gray-400",
                    )
                ),
                class_name="w-1/2 bg-white p-6 rounded-lg shadow-md",
            ),
            class_name="flex gap-6",
        ),
        customer_selection_modal(),
        receipt_modal(),
        class_name="p-8",
    )
import reflex as rx
from app.states.invoice_state import InvoiceState, Invoice, InvoiceItem
from app.states.customer_state import CustomerState


def status_badge(status: rx.Var[str]) -> rx.Component:
    return rx.el.span(
        status,
        class_name=rx.match(
            status,
            (
                "Paid",
                "px-3 py-1 text-xs font-semibold rounded-full bg-green-100 text-green-800",
            ),
            (
                "Pending",
                "px-3 py-1 text-xs font-semibold rounded-full bg-yellow-100 text-yellow-800",
            ),
            (
                "Overdue",
                "px-3 py-1 text-xs font-semibold rounded-full bg-red-100 text-red-800",
            ),
            "px-3 py-1 text-xs font-semibold rounded-full bg-gray-100 text-gray-800",
        ),
    )


def invoice_row(invoice: Invoice) -> rx.Component:
    return rx.el.tr(
        rx.el.td(invoice["id"], class_name="px-6 py-4"),
        rx.el.td(invoice["date"], class_name="px-6 py-4"),
        rx.el.td(invoice["customer_name"], class_name="px-6 py-4"),
        rx.el.td(
            f"${invoice['total']:.2f}", class_name="px-6 py-4 font-semibold text-right"
        ),
        rx.el.td(status_badge(invoice["status"]), class_name="px-6 py-4"),
        rx.el.td(
            rx.el.button(
                rx.icon("eye", class_name="h-4 w-4"),
                "View",
                on_click=lambda: InvoiceState.view_invoice(invoice["id"]),
                class_name="flex items-center gap-2 px-3 py-1 text-sm bg-violet-100 text-violet-700 rounded-md hover:bg-violet-200",
            ),
            class_name="px-6 py-4 text-right",
        ),
        class_name="hover:bg-gray-50 transition-colors",
    )


def invoice_detail_modal() -> rx.Component:
    return rx.radix.primitives.dialog.root(
        rx.radix.primitives.dialog.content(
            rx.cond(
                InvoiceState.selected_invoice,
                rx.el.div(
                    rx.radix.primitives.dialog.title(
                        f"Invoice {InvoiceState.selected_invoice['id']}",
                        class_name="text-2xl font-bold mb-2",
                    ),
                    rx.el.div(
                        rx.el.p(
                            f"Customer: {InvoiceState.selected_invoice['customer_name']}"
                        ),
                        rx.el.p(f"Date: {InvoiceState.selected_invoice['date']}"),
                        status_badge(InvoiceState.selected_invoice["status"]),
                        class_name="flex justify-between items-center text-sm text-gray-600 mb-4",
                    ),
                    rx.el.table(
                        rx.el.thead(
                            rx.el.tr(
                                rx.el.th("Product"),
                                rx.el.th("Qty"),
                                rx.el.th("Price"),
                                rx.el.th("Total"),
                            )
                        ),
                        rx.el.tbody(
                            rx.foreach(
                                InvoiceState.selected_invoice["items"],
                                lambda item: rx.el.tr(
                                    rx.el.td(item["product_name"]),
                                    rx.el.td(item["quantity"]),
                                    rx.el.td(f"${item['price']:.2f}"),
                                    rx.el.td(
                                        f"${item['quantity'] * item['price']:.2f}"
                                    ),
                                ),
                            )
                        ),
                        class_name="w-full mb-4",
                    ),
                    rx.el.div(
                        rx.el.p(
                            f"Total: ${InvoiceState.selected_invoice['total']:.2f}",
                            class_name="text-xl font-bold",
                        ),
                        class_name="text-right",
                    ),
                ),
                rx.el.p("No invoice selected."),
            ),
            rx.radix.primitives.dialog.close(
                rx.el.button(
                    "Close",
                    on_click=InvoiceState.toggle_detail_modal,
                    class_name="mt-4 px-4 py-2 bg-gray-200 rounded",
                )
            ),
            style={"max_width": "600px"},
        ),
        open=InvoiceState.show_detail_modal,
    )


def invoice_page() -> rx.Component:
    return rx.el.div(
        rx.el.h1("Invoice History", class_name="text-3xl font-bold text-gray-800 mb-6"),
        rx.el.div(
            rx.el.input(
                placeholder="Search by Invoice # or Customer...",
                on_change=InvoiceState.set_search_query.debounce(300),
                class_name="w-full max-w-sm p-2 border rounded",
            ),
            rx.el.div(
                rx.el.input(
                    type="date",
                    on_change=InvoiceState.set_filter_date_start,
                    class_name="p-2 border rounded",
                ),
                rx.el.input(
                    type="date",
                    on_change=InvoiceState.set_filter_date_end,
                    class_name="p-2 border rounded",
                ),
                rx.el.select(
                    rx.el.option("All Statuses", value="All"),
                    rx.el.option("Paid", value="Paid"),
                    rx.el.option("Pending", value="Pending"),
                    rx.el.option("Overdue", value="Overdue"),
                    on_change=InvoiceState.set_filter_status,
                    class_name="p-2 border rounded",
                ),
                class_name="flex gap-4",
            ),
            class_name="flex justify-between items-center mb-6",
        ),
        rx.el.div(
            rx.el.table(
                rx.el.thead(
                    rx.el.tr(
                        rx.el.th("Invoice #"),
                        rx.el.th("Date"),
                        rx.el.th("Customer"),
                        rx.el.th("Total"),
                        rx.el.th("Status"),
                        rx.el.th(""),
                    ),
                    class_name="bg-gray-50",
                ),
                rx.el.tbody(rx.foreach(InvoiceState.filtered_invoices, invoice_row)),
                class_name="min-w-full divide-y divide-gray-200",
            ),
            class_name="shadow overflow-hidden border-b border-gray-200 sm:rounded-lg bg-white",
        ),
        invoice_detail_modal(),
        class_name="p-8",
    )
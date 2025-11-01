import reflex as rx
from app.states.supplier_state import SupplierState, Supplier


def supplier_modal() -> rx.Component:
    return rx.radix.primitives.dialog.root(
        rx.radix.primitives.dialog.trigger(
            rx.el.button(
                rx.icon("truck", class_name="h-5 w-5 mr-2"),
                "Add Supplier",
                on_click=SupplierState.toggle_modal,
                class_name="flex items-center px-4 py-2 bg-violet-600 text-white font-semibold rounded-lg shadow-md hover:bg-violet-700 focus:outline-none focus:ring-2 focus:ring-violet-500 focus:ring-opacity-75 transition-all duration-300 transform hover:-translate-y-0.5",
            )
        ),
        rx.radix.primitives.dialog.content(
            rx.radix.primitives.dialog.title(
                rx.cond(
                    SupplierState.editing_supplier_id,
                    "Edit Supplier",
                    "Add New Supplier",
                ),
                class_name="text-xl font-bold mb-4",
            ),
            rx.el.form(
                rx.el.div(
                    rx.el.label("Name", class_name="text-sm font-medium"),
                    rx.el.input(
                        default_value=SupplierState.form_data.get("name", ""),
                        name="name",
                        class_name="w-full p-2 border rounded mt-1",
                    ),
                    class_name="mb-4",
                ),
                rx.el.div(
                    rx.el.label("Contact Person", class_name="text-sm font-medium"),
                    rx.el.input(
                        default_value=SupplierState.form_data.get("contact_person", ""),
                        name="contact_person",
                        class_name="w-full p-2 border rounded mt-1",
                    ),
                    class_name="mb-4",
                ),
                rx.el.div(
                    rx.el.label("Email", class_name="text-sm font-medium"),
                    rx.el.input(
                        default_value=SupplierState.form_data.get("email", ""),
                        name="email",
                        type="email",
                        class_name="w-full p-2 border rounded mt-1",
                    ),
                    class_name="mb-4",
                ),
                rx.el.div(
                    rx.el.label("Phone", class_name="text-sm font-medium"),
                    rx.el.input(
                        default_value=SupplierState.form_data.get("phone", ""),
                        name="phone",
                        class_name="w-full p-2 border rounded mt-1",
                    ),
                    class_name="mb-4",
                ),
                rx.el.div(
                    rx.el.label("Products Supplied", class_name="text-sm font-medium"),
                    rx.el.input(
                        default_value=SupplierState.form_data.get(
                            "products_supplied", ""
                        ),
                        name="products_supplied",
                        class_name="w-full p-2 border rounded mt-1",
                    ),
                    class_name="mb-4",
                ),
                rx.el.div(
                    rx.radix.primitives.dialog.close(
                        rx.el.button(
                            "Cancel", class_name="px-4 py-2 bg-gray-200 rounded"
                        )
                    ),
                    rx.el.button(
                        "Save",
                        type="submit",
                        class_name="px-4 py-2 bg-violet-600 text-white rounded",
                    ),
                    class_name="flex justify-end gap-2 mt-6",
                ),
                on_submit=SupplierState.save_supplier,
            ),
            style={"max_width": "500px"},
        ),
        open=SupplierState.show_modal,
    )


def supplier_row(supplier: Supplier) -> rx.Component:
    return rx.el.tr(
        rx.el.td(
            supplier["id"],
            class_name="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900",
        ),
        rx.el.td(
            supplier["name"],
            class_name="px-6 py-4 whitespace-nowrap text-sm text-gray-700",
        ),
        rx.el.td(
            supplier["contact_person"],
            class_name="px-6 py-4 whitespace-nowrap text-sm text-gray-500",
        ),
        rx.el.td(
            supplier["email"],
            class_name="px-6 py-4 whitespace-nowrap text-sm text-gray-500",
        ),
        rx.el.td(
            supplier["phone"],
            class_name="px-6 py-4 whitespace-nowrap text-sm text-gray-500",
        ),
        rx.el.td(
            supplier["products_supplied"],
            class_name="px-6 py-4 whitespace-nowrap text-sm text-gray-500",
        ),
        rx.el.td(
            rx.el.div(
                rx.el.button(
                    rx.icon("pencil", class_name="h-4 w-4"),
                    on_click=lambda: SupplierState.edit_supplier(supplier["id"]),
                    class_name="p-2 text-gray-500 hover:text-violet-600 hover:bg-violet-50 rounded-full transition",
                ),
                rx.el.button(
                    rx.icon("trash-2", class_name="h-4 w-4"),
                    on_click=lambda: SupplierState.delete_supplier(supplier["id"]),
                    class_name="p-2 text-gray-500 hover:text-red-600 hover:bg-red-50 rounded-full transition",
                ),
                class_name="flex items-center justify-end gap-2",
            ),
            class_name="px-6 py-4 whitespace-nowrap text-right text-sm font-medium",
        ),
        class_name="hover:bg-gray-50 transition-colors",
    )


def supplier_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.h1("Suppliers", class_name="text-3xl font-bold text-gray-800"),
                rx.el.p("Manage your suppliers.", class_name="text-gray-500 mt-1"),
            ),
            rx.el.div(supplier_modal()),
            class_name="flex justify-between items-center mb-6",
        ),
        rx.el.div(
            rx.el.div(
                rx.icon("search", class_name="h-5 w-5 text-gray-400"),
                rx.el.input(
                    placeholder="Search suppliers...",
                    on_change=SupplierState.set_search_query.debounce(300),
                    class_name="w-full bg-transparent focus:outline-none pl-2 text-gray-700 font-medium",
                ),
                class_name="flex items-center w-full max-w-sm bg-white border border-gray-200 rounded-lg px-3 py-2 shadow-sm",
            ),
            class_name="mb-6",
        ),
        rx.el.div(
            rx.el.table(
                rx.el.thead(
                    rx.el.tr(
                        rx.el.th(
                            "ID",
                            class_name="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase tracking-wider",
                        ),
                        rx.el.th(
                            "Name",
                            class_name="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase tracking-wider",
                        ),
                        rx.el.th(
                            "Contact Person",
                            class_name="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase tracking-wider",
                        ),
                        rx.el.th(
                            "Email",
                            class_name="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase tracking-wider",
                        ),
                        rx.el.th(
                            "Phone",
                            class_name="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase tracking-wider",
                        ),
                        rx.el.th(
                            "Products Supplied",
                            class_name="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase tracking-wider",
                        ),
                        rx.el.th("", class_name="px-6 py-3"),
                    ),
                    class_name="bg-gray-50",
                ),
                rx.el.tbody(
                    rx.foreach(SupplierState.filtered_suppliers, supplier_row),
                    class_name="bg-white divide-y divide-gray-200",
                ),
                class_name="min-w-full divide-y divide-gray-200",
            ),
            class_name="shadow overflow-hidden border-b border-gray-200 sm:rounded-lg bg-white",
        ),
        class_name="p-8",
    )
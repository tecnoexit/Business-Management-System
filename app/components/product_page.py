import reflex as rx
from app.states.product_state import ProductState, Product
from app.states.supplier_state import SupplierState


def product_modal() -> rx.Component:
    return rx.radix.primitives.dialog.root(
        rx.radix.primitives.dialog.trigger(
            rx.el.button(
                rx.icon("package-plus", class_name="h-5 w-5 mr-2"),
                "Add Product",
                on_click=ProductState.toggle_modal,
                class_name="flex items-center px-4 py-2 bg-violet-600 text-white font-semibold rounded-lg shadow-md hover:bg-violet-700 focus:outline-none focus:ring-2 focus:ring-violet-500 focus:ring-opacity-75 transition-all duration-300 transform hover:-translate-y-0.5",
            )
        ),
        rx.radix.primitives.dialog.content(
            rx.radix.primitives.dialog.title(
                rx.cond(
                    ProductState.editing_product_id, "Edit Product", "Add New Product"
                ),
                class_name="text-xl font-bold mb-4",
            ),
            rx.el.form(
                rx.el.div(
                    rx.el.label("SKU", class_name="text-sm font-medium"),
                    rx.el.input(
                        default_value=ProductState.form_data.get("sku", ""),
                        name="sku",
                        class_name="w-full p-2 border rounded mt-1",
                    ),
                    class_name="mb-4",
                ),
                rx.el.div(
                    rx.el.label("Product Name", class_name="text-sm font-medium"),
                    rx.el.input(
                        default_value=ProductState.form_data.get("name", ""),
                        name="name",
                        class_name="w-full p-2 border rounded mt-1",
                    ),
                    class_name="mb-4",
                ),
                rx.el.div(
                    rx.el.label("Category", class_name="text-sm font-medium"),
                    rx.el.input(
                        default_value=ProductState.form_data.get("category", ""),
                        name="category",
                        class_name="w-full p-2 border rounded mt-1",
                    ),
                    class_name="mb-4",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.el.label("Price", class_name="text-sm font-medium"),
                        rx.el.input(
                            default_value=ProductState.form_data.get("price", ""),
                            name="price",
                            type="number",
                            class_name="w-full p-2 border rounded mt-1",
                        ),
                    ),
                    rx.el.div(
                        rx.el.label("Stock", class_name="text-sm font-medium"),
                        rx.el.input(
                            default_value=ProductState.form_data.get("stock", ""),
                            name="stock",
                            type="number",
                            class_name="w-full p-2 border rounded mt-1",
                        ),
                    ),
                    class_name="grid grid-cols-2 gap-4 mb-4",
                ),
                rx.el.div(
                    rx.el.label("Supplier", class_name="text-sm font-medium"),
                    rx.el.select(
                        rx.foreach(
                            SupplierState.suppliers,
                            lambda s: rx.el.option(s["name"], value=s["name"]),
                        ),
                        default_value=ProductState.form_data.get("supplier", ""),
                        name="supplier",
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
                on_submit=ProductState.save_product,
            ),
            style={"max_width": "500px"},
        ),
        open=ProductState.show_modal,
    )


def product_row(product: Product) -> rx.Component:
    return rx.el.tr(
        rx.el.td(
            product["sku"],
            class_name="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900",
        ),
        rx.el.td(
            product["name"],
            class_name="px-6 py-4 whitespace-nowrap text-sm text-gray-700",
        ),
        rx.el.td(
            product["category"],
            class_name="px-6 py-4 whitespace-nowrap text-sm text-gray-500",
        ),
        rx.el.td(
            f"${product['price']:.2f}",
            class_name="px-6 py-4 whitespace-nowrap text-sm text-gray-800 font-semibold",
        ),
        rx.el.td(
            product["stock"],
            class_name=rx.cond(
                product["stock"] < 50, "text-red-600 font-bold", "text-gray-800"
            ),
        ),
        rx.el.td(
            product["supplier"],
            class_name="px-6 py-4 whitespace-nowrap text-sm text-gray-500",
        ),
        rx.el.td(
            rx.el.div(
                rx.el.button(
                    rx.icon("pencil", class_name="h-4 w-4"),
                    on_click=lambda: ProductState.edit_product(product["id"]),
                    class_name="p-2 text-gray-500 hover:text-violet-600 hover:bg-violet-50 rounded-full transition",
                ),
                rx.el.button(
                    rx.icon("trash-2", class_name="h-4 w-4"),
                    on_click=lambda: ProductState.delete_product(product["id"]),
                    class_name="p-2 text-gray-500 hover:text-red-600 hover:bg-red-50 rounded-full transition",
                ),
                class_name="flex items-center justify-end gap-2",
            ),
            class_name="px-6 py-4 whitespace-nowrap text-right text-sm font-medium",
        ),
        class_name="hover:bg-gray-50 transition-colors",
    )


def product_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.h1("Products", class_name="text-3xl font-bold text-gray-800"),
                rx.el.p("Manage your inventory.", class_name="text-gray-500 mt-1"),
            ),
            product_modal(),
            class_name="flex justify-between items-center mb-6",
        ),
        rx.el.div(
            rx.el.div(
                rx.icon("search", class_name="h-5 w-5 text-gray-400"),
                rx.el.input(
                    placeholder="Search products by name or SKU...",
                    on_change=ProductState.set_search_query.debounce(300),
                    class_name="w-full bg-transparent focus:outline-none pl-2 text-gray-700 font-medium",
                ),
                class_name="flex items-center w-full max-w-sm bg-white border border-gray-200 rounded-lg px-3 py-2 shadow-sm",
            ),
            rx.el.div(
                rx.el.select(
                    rx.foreach(
                        ProductState.categories, lambda c: rx.el.option(c, value=c)
                    ),
                    on_change=ProductState.set_category_filter,
                    class_name="w-48 bg-white border border-gray-200 rounded-lg px-3 py-2 shadow-sm focus:outline-none focus:ring-2 focus:ring-violet-500",
                ),
                rx.el.div(
                    rx.el.input(
                        type="checkbox",
                        on_change=ProductState.toggle_low_stock_filter,
                        class_name="mr-2",
                    ),
                    rx.el.label("Show low stock only (< 50)"),
                    class_name="flex items-center text-sm font-medium text-gray-600",
                ),
                class_name="flex items-center gap-4",
            ),
            class_name="flex justify-between items-center mb-6",
        ),
        rx.el.div(
            rx.el.table(
                rx.el.thead(
                    rx.el.tr(
                        rx.el.th(
                            "SKU",
                            class_name="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase tracking-wider",
                        ),
                        rx.el.th(
                            "Name",
                            class_name="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase tracking-wider",
                        ),
                        rx.el.th(
                            "Category",
                            class_name="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase tracking-wider",
                        ),
                        rx.el.th(
                            "Price",
                            class_name="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase tracking-wider",
                        ),
                        rx.el.th(
                            "Stock",
                            class_name="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase tracking-wider",
                        ),
                        rx.el.th(
                            "Supplier",
                            class_name="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase tracking-wider",
                        ),
                        rx.el.th("", class_name="px-6 py-3"),
                    ),
                    class_name="bg-gray-50",
                ),
                rx.el.tbody(
                    rx.foreach(ProductState.filtered_products, product_row),
                    class_name="bg-white divide-y divide-gray-200",
                ),
                class_name="min-w-full divide-y divide-gray-200",
            ),
            class_name="shadow overflow-hidden border-b border-gray-200 sm:rounded-lg bg-white",
        ),
        class_name="p-8",
    )
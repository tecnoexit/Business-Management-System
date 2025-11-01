import reflex as rx
from app.states.base_state import BaseState, Transaction


def metric_card(
    icon: str, title: str, value: rx.Var[str | int | float], color: str
) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(icon, class_name=f"h-7 w-7 {color}"),
            class_name="p-3 bg-white rounded-full shadow-sm",
        ),
        rx.el.div(
            rx.el.p(title, class_name="text-sm font-medium text-gray-500"),
            rx.el.p(value, class_name="text-2xl font-bold text-gray-800"),
            class_name="mt-2",
        ),
        class_name="bg-white p-5 rounded-xl border border-gray-100 shadow-md hover:shadow-xl transition-shadow duration-300",
    )


def quick_action_button(icon: str, text: str) -> rx.Component:
    return rx.el.button(
        rx.icon(icon, class_name="h-5 w-5 mr-2"),
        text,
        class_name="flex items-center px-4 py-2 bg-violet-600 text-white font-semibold rounded-lg shadow-md hover:bg-violet-700 focus:outline-none focus:ring-2 focus:ring-violet-500 focus:ring-opacity-75 transition-all duration-300 transform hover:-translate-y-0.5",
    )


def transaction_row(transaction: Transaction) -> rx.Component:
    return rx.el.tr(
        rx.el.td(
            transaction["id"],
            class_name="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900",
        ),
        rx.el.td(
            transaction["name"],
            class_name="px-6 py-4 whitespace-nowrap text-sm text-gray-700",
        ),
        rx.el.td(
            transaction["date"],
            class_name="px-6 py-4 whitespace-nowrap text-sm text-gray-500",
        ),
        rx.el.td(
            f"${transaction['amount']:.2f}",
            class_name="px-6 py-4 whitespace-nowrap text-sm font-semibold text-gray-800",
        ),
        rx.el.td(
            rx.el.span(
                transaction["status"],
                class_name=rx.match(
                    transaction["status"],
                    (
                        "Paid",
                        "px-3 py-1 inline-flex text-xs leading-5 font-semibold rounded-full bg-green-100 text-green-800",
                    ),
                    (
                        "Pending",
                        "px-3 py-1 inline-flex text-xs leading-5 font-semibold rounded-full bg-yellow-100 text-yellow-800",
                    ),
                    (
                        "Overdue",
                        "px-3 py-1 inline-flex text-xs leading-5 font-semibold rounded-full bg-red-100 text-red-800",
                    ),
                    "px-3 py-1 inline-flex text-xs leading-5 font-semibold rounded-full bg-gray-100 text-gray-800",
                ),
            ),
            class_name="px-6 py-4 whitespace-nowrap text-sm text-gray-500",
        ),
        class_name="hover:bg-gray-50 transition-colors",
    )


def dashboard() -> rx.Component:
    return rx.el.main(
        rx.el.h1(
            f"Welcome to your {BaseState.active_page}",
            class_name="text-3xl font-bold text-gray-800 mb-6",
        ),
        rx.el.div(
            metric_card(
                "users", "Total Customers", BaseState.total_customers, "text-blue-500"
            ),
            metric_card(
                "truck", "Total Suppliers", BaseState.total_suppliers, "text-orange-500"
            ),
            metric_card(
                "package", "Total Products", BaseState.total_products, "text-green-500"
            ),
            metric_card(
                "dollar-sign",
                "Total Revenue",
                f"${BaseState.total_revenue.to_string()}",
                "text-violet-500",
            ),
            class_name="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6 mb-8",
        ),
        rx.el.div(
            rx.el.h2(
                "Quick Actions", class_name="text-xl font-semibold text-gray-700 mb-4"
            ),
            rx.el.div(
                quick_action_button("circle_plus", "New Sale"),
                quick_action_button("user-plus", "New Customer"),
                quick_action_button("package-plus", "New Product"),
                class_name="flex flex-wrap gap-4",
            ),
            class_name="mb-8 p-6 bg-white rounded-xl border border-gray-100 shadow-md",
        ),
        rx.el.div(
            rx.el.h2(
                "Recent Transactions",
                class_name="text-xl font-semibold text-gray-700 mb-4",
            ),
            rx.el.div(
                rx.el.table(
                    rx.el.thead(
                        rx.el.tr(
                            rx.el.th(
                                "Invoice ID",
                                class_name="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase tracking-wider",
                            ),
                            rx.el.th(
                                "Customer",
                                class_name="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase tracking-wider",
                            ),
                            rx.el.th(
                                "Date",
                                class_name="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase tracking-wider",
                            ),
                            rx.el.th(
                                "Amount",
                                class_name="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase tracking-wider",
                            ),
                            rx.el.th(
                                "Status",
                                class_name="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase tracking-wider",
                            ),
                        ),
                        class_name="bg-gray-50",
                    ),
                    rx.el.tbody(
                        rx.foreach(BaseState.recent_transactions, transaction_row),
                        class_name="bg-white divide-y divide-gray-200",
                    ),
                    class_name="min-w-full divide-y divide-gray-200",
                ),
                class_name="shadow overflow-hidden border-b border-gray-200 sm:rounded-lg",
            ),
            class_name="p-6 bg-white rounded-xl border border-gray-100 shadow-md",
        ),
        class_name="p-8",
    )
import reflex as rx
from app.states.user_state import UserState, User


def user_modal() -> rx.Component:
    return rx.radix.primitives.dialog.root(
        rx.radix.primitives.dialog.trigger(
            rx.el.button(
                rx.icon("user-plus", class_name="h-5 w-5 mr-2"),
                "Add User",
                on_click=UserState.toggle_modal,
                class_name="flex items-center px-4 py-2 bg-violet-600 text-white font-semibold rounded-lg shadow-md hover:bg-violet-700 focus:outline-none focus:ring-2 focus:ring-violet-500 focus:ring-opacity-75 transition-all duration-300 transform hover:-translate-y-0.5",
            )
        ),
        rx.radix.primitives.dialog.content(
            rx.radix.primitives.dialog.title(
                rx.cond(UserState.editing_user_id, "Edit User", "Add New User"),
                class_name="text-xl font-bold mb-4",
            ),
            rx.el.form(
                rx.el.div(
                    rx.el.label("Full Name", class_name="text-sm font-medium"),
                    rx.el.input(
                        default_value=UserState.form_data.get("name", ""),
                        name="name",
                        class_name="w-full p-2 border rounded mt-1",
                    ),
                    class_name="mb-4",
                ),
                rx.el.div(
                    rx.el.label("Email", class_name="text-sm font-medium"),
                    rx.el.input(
                        default_value=UserState.form_data.get("email", ""),
                        name="email",
                        type="email",
                        class_name="w-full p-2 border rounded mt-1",
                    ),
                    class_name="mb-4",
                ),
                rx.el.div(
                    rx.el.label("Role", class_name="text-sm font-medium"),
                    rx.el.select(
                        rx.foreach(UserState.roles, lambda r: rx.el.option(r, value=r)),
                        default_value=UserState.form_data.get("role", ""),
                        name="role",
                        class_name="w-full p-2 border rounded mt-1",
                    ),
                    class_name="mb-4",
                ),
                rx.el.div(
                    rx.el.label("Status", class_name="text-sm font-medium"),
                    rx.el.select(
                        rx.foreach(
                            UserState.statuses, lambda s: rx.el.option(s, value=s)
                        ),
                        default_value=UserState.form_data.get("status", ""),
                        name="status",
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
                on_submit=UserState.save_user,
            ),
            style={"max_width": "500px"},
        ),
        open=UserState.show_modal,
    )


def user_row(user: User) -> rx.Component:
    return rx.el.tr(
        rx.el.td(
            user["id"],
            class_name="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900",
        ),
        rx.el.td(
            rx.image(
                src=f"https://api.dicebear.com/9.x/notionists/svg?seed={user['email']}",
                class_name="h-8 w-8 rounded-full",
            ),
            class_name="px-6 py-4",
        ),
        rx.el.td(
            user["name"], class_name="px-6 py-4 whitespace-nowrap text-sm text-gray-700"
        ),
        rx.el.td(
            user["email"],
            class_name="px-6 py-4 whitespace-nowrap text-sm text-gray-500",
        ),
        rx.el.td(
            user["role"], class_name="px-6 py-4 whitespace-nowrap text-sm text-gray-500"
        ),
        rx.el.td(
            rx.el.span(
                user["status"],
                class_name=rx.cond(
                    user["status"] == "Active",
                    "px-3 py-1 text-xs font-semibold rounded-full bg-green-100 text-green-800",
                    "px-3 py-1 text-xs font-semibold rounded-full bg-red-100 text-red-800",
                ),
            ),
            class_name="px-6 py-4 whitespace-nowrap text-sm",
        ),
        rx.el.td(
            user["last_login"],
            class_name="px-6 py-4 whitespace-nowrap text-sm text-gray-500",
        ),
        rx.el.td(
            rx.el.div(
                rx.el.button(
                    rx.icon("pencil", class_name="h-4 w-4"),
                    on_click=lambda: UserState.edit_user(user["id"]),
                    class_name="p-2 text-gray-500 hover:text-violet-600 hover:bg-violet-50 rounded-full transition",
                ),
                rx.el.button(
                    rx.icon("trash-2", class_name="h-4 w-4"),
                    on_click=lambda: UserState.delete_user(user["id"]),
                    class_name="p-2 text-gray-500 hover:text-red-600 hover:bg-red-50 rounded-full transition",
                ),
                class_name="flex items-center justify-end gap-2",
            ),
            class_name="px-6 py-4 whitespace-nowrap text-right text-sm font-medium",
        ),
        class_name="hover:bg-gray-50 transition-colors",
    )


def user_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.h1(
                    "User Management", class_name="text-3xl font-bold text-gray-800"
                ),
                rx.el.p(
                    "Manage user accounts and permissions.",
                    class_name="text-gray-500 mt-1",
                ),
            ),
            user_modal(),
            class_name="flex justify-between items-center mb-6",
        ),
        rx.el.div(
            rx.el.div(
                rx.icon("search", class_name="h-5 w-5 text-gray-400"),
                rx.el.input(
                    placeholder="Search users by name or email...",
                    on_change=UserState.set_search_query.debounce(300),
                    class_name="w-full bg-transparent focus:outline-none pl-2 text-gray-700 font-medium",
                ),
                class_name="flex items-center w-full max-w-sm bg-white border border-gray-200 rounded-lg px-3 py-2 shadow-sm",
            ),
            rx.el.div(
                rx.el.select(
                    rx.el.option("All Roles", value="All"),
                    rx.foreach(UserState.roles, lambda r: rx.el.option(r, value=r)),
                    on_change=UserState.set_filter_role,
                    class_name="w-40 bg-white border border-gray-200 rounded-lg px-3 py-2 shadow-sm focus:outline-none focus:ring-2 focus:ring-violet-500",
                ),
                rx.el.select(
                    rx.el.option("All Statuses", value="All"),
                    rx.foreach(UserState.statuses, lambda s: rx.el.option(s, value=s)),
                    on_change=UserState.set_filter_status,
                    class_name="w-40 bg-white border border-gray-200 rounded-lg px-3 py-2 shadow-sm focus:outline-none focus:ring-2 focus:ring-violet-500",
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
                            "ID",
                            class_name="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase tracking-wider",
                        ),
                        rx.el.th("Avatar", class_name="px-6 py-3"),
                        rx.el.th(
                            "Name",
                            class_name="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase tracking-wider",
                        ),
                        rx.el.th(
                            "Email",
                            class_name="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase tracking-wider",
                        ),
                        rx.el.th(
                            "Role",
                            class_name="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase tracking-wider",
                        ),
                        rx.el.th(
                            "Status",
                            class_name="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase tracking-wider",
                        ),
                        rx.el.th(
                            "Last Login",
                            class_name="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase tracking-wider",
                        ),
                        rx.el.th("", class_name="px-6 py-3"),
                    ),
                    class_name="bg-gray-50",
                ),
                rx.el.tbody(
                    rx.foreach(UserState.filtered_users, user_row),
                    class_name="bg-white divide-y divide-gray-200",
                ),
                class_name="min-w-full divide-y divide-gray-200",
            ),
            class_name="shadow overflow-hidden border-b border-gray-200 sm:rounded-lg bg-white",
        ),
        class_name="p-8",
    )
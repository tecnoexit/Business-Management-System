import reflex as rx
from app.states.base_state import BaseState, NavItem


def nav_item(item: NavItem) -> rx.Component:
    return rx.el.a(
        rx.el.div(
            rx.icon(
                item["icon"],
                class_name="h-5 w-5 transition-transform duration-300 ease-in-out group-hover:scale-110",
            ),
            rx.cond(
                ~BaseState.sidebar_collapsed,
                rx.el.span(
                    item["name"],
                    class_name="ml-3 font-medium text-sm whitespace-nowrap transition-opacity duration-300",
                ),
                None,
            ),
            class_name=rx.cond(
                BaseState.sidebar_collapsed,
                "flex items-center justify-center p-3 rounded-lg transition-all duration-300 ease-in-out",
                "flex items-center p-3 rounded-lg transition-all duration-300 ease-in-out",
            ),
        ),
        href="#",
        on_click=lambda: BaseState.go_to_page(item["name"]),
        class_name=rx.cond(
            BaseState.active_page == item["name"],
            "group flex items-center bg-violet-100 text-violet-800 rounded-lg shadow-[0_2px_4px_rgba(98,0,234,0.2)]",
            "group flex items-center text-gray-600 hover:bg-gray-100 hover:text-gray-900 rounded-lg",
        ),
    )


def sidebar() -> rx.Component:
    return rx.el.aside(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.icon("box", class_name="h-8 w-8 text-violet-600"),
                    rx.cond(
                        ~BaseState.sidebar_collapsed,
                        rx.el.span(
                            "ERP Suite",
                            class_name="text-xl font-bold text-gray-800 ml-2",
                        ),
                        None,
                    ),
                    class_name="flex items-center h-16 px-4 shrink-0",
                ),
                rx.el.button(
                    rx.icon(
                        "chevrons-left",
                        class_name=rx.cond(
                            BaseState.sidebar_collapsed, "rotate-180", ""
                        ),
                    ),
                    on_click=BaseState.toggle_sidebar,
                    class_name="p-2 rounded-full hover:bg-gray-200 transition-colors",
                ),
                class_name="flex items-center justify-between border-b border-gray-200 h-16 px-2",
            ),
            rx.el.div(
                rx.el.nav(
                    rx.foreach(BaseState.nav_items, nav_item),
                    class_name="flex flex-col gap-2",
                ),
                class_name="flex-1 overflow-y-auto overflow-x-hidden p-4",
            ),
            rx.el.div(
                rx.el.a(
                    rx.el.div(
                        rx.image(
                            src="https://api.dicebear.com/9.x/notionists/svg?seed=Admin",
                            class_name="h-10 w-10 rounded-full",
                        ),
                        rx.cond(
                            ~BaseState.sidebar_collapsed,
                            rx.el.div(
                                rx.el.p(
                                    "Admin User", class_name="font-semibold text-sm"
                                ),
                                rx.el.p(
                                    "admin@erp.com", class_name="text-xs text-gray-500"
                                ),
                                class_name="ml-3",
                            ),
                            None,
                        ),
                        class_name="flex items-center",
                    ),
                    href="#",
                ),
                class_name="p-4 border-t border-gray-200",
            ),
            class_name="flex flex-col h-full bg-white",
        ),
        class_name=rx.cond(
            BaseState.sidebar_collapsed,
            "w-20 transition-all duration-300 ease-in-out shadow-lg border-r border-gray-200 z-10",
            "w-64 transition-all duration-300 ease-in-out shadow-lg border-r border-gray-200 z-10",
        ),
    )
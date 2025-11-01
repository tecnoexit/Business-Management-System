import reflex as rx
from typing import TypedDict, Optional
import datetime


class User(TypedDict):
    id: int
    name: str
    email: str
    role: str
    status: str
    last_login: str


class UserState(rx.State):
    """State for managing users."""

    users: list[User] = [
        {
            "id": 1,
            "name": "Admin User",
            "email": "admin@erp.com",
            "role": "Admin",
            "status": "Active",
            "last_login": "2024-05-29T10:00:00Z",
        },
        {
            "id": 2,
            "name": "Jane Manager",
            "email": "jane.manager@erp.com",
            "role": "Manager",
            "status": "Active",
            "last_login": "2024-05-29T09:30:00Z",
        },
        {
            "id": 3,
            "name": "John Cashier",
            "email": "john.cashier@erp.com",
            "role": "Cashier",
            "status": "Inactive",
            "last_login": "2024-05-20T17:00:00Z",
        },
    ]
    roles: list[str] = ["Admin", "Manager", "Cashier", "Viewer"]
    statuses: list[str] = ["Active", "Inactive"]
    search_query: str = ""
    filter_role: str = "All"
    filter_status: str = "All"
    show_modal: bool = False
    form_data: dict = {}
    editing_user_id: Optional[int] = None

    @rx.event
    def toggle_modal(self):
        self.show_modal = not self.show_modal
        if not self.show_modal:
            self.editing_user_id = None
            self.form_data = {}

    @rx.event
    def edit_user(self, user_id: int):
        user = next((u for u in self.users if u["id"] == user_id), None)
        if user:
            self.editing_user_id = user_id
            self.form_data = user.copy()
            self.show_modal = True

    @rx.event
    def save_user(self, form_data: dict):
        if self.editing_user_id is not None:
            user_idx = next(
                (
                    i
                    for i, u in enumerate(self.users)
                    if u["id"] == self.editing_user_id
                ),
                None,
            )
            if user_idx is not None:
                self.users[user_idx].update(form_data)
        else:
            new_id = max((u["id"] for u in self.users), default=0) + 1
            new_user = {
                "id": new_id,
                "last_login": datetime.datetime.now().isoformat(),
                **form_data,
            }
            self.users.append(new_user)
        self.toggle_modal()
        yield

    @rx.event
    def delete_user(self, user_id: int):
        self.users = [u for u in self.users if u["id"] != user_id]

    @rx.var
    def filtered_users(self) -> list[User]:
        query = self.search_query.lower()
        return [
            u
            for u in self.users
            if (query in u["name"].lower() or query in u["email"].lower())
            and (self.filter_role == "All" or u["role"] == self.filter_role)
            and (self.filter_status == "All" or u["status"] == self.filter_status)
        ]

    @rx.event
    def set_search_query(self, query: str):
        self.search_query = query

    @rx.event
    def set_filter_role(self, role: str):
        self.filter_role = role

    @rx.event
    def set_filter_status(self, status: str):
        self.filter_status = status
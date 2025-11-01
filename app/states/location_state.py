import reflex as rx
from typing import TypedDict, Optional


class Location(TypedDict):
    id: int
    name: str
    address: str
    capacity: int
    current_stock: int


class LocationState(rx.State):
    """State for managing locations/warehouses."""

    locations: list[Location] = [
        {
            "id": 1,
            "name": "Main Warehouse",
            "address": "123 Industrial Ave, Metro City",
            "capacity": 50000,
            "current_stock": 37500,
        },
        {
            "id": 2,
            "name": "West Coast Distribution",
            "address": "456 Ocean Blvd, Bay City",
            "capacity": 75000,
            "current_stock": 60000,
        },
    ]
    search_query: str = ""
    show_modal: bool = False
    form_data: dict = {}
    editing_location_id: Optional[int] = None

    @rx.event
    def toggle_modal(self):
        self.show_modal = not self.show_modal
        if not self.show_modal:
            self.editing_location_id = None
            self.form_data = {}

    @rx.event
    def edit_location(self, location_id: int):
        location = next(
            (loc for loc in self.locations if loc["id"] == location_id), None
        )
        if location:
            self.editing_location_id = location_id
            self.form_data = location.copy()
            self.show_modal = True

    @rx.event
    def save_location(self, form_data: dict):
        form_data["capacity"] = int(form_data.get("capacity", 0))
        form_data["current_stock"] = int(form_data.get("current_stock", 0))
        if self.editing_location_id is not None:
            location_idx = next(
                (
                    i
                    for i, loc in enumerate(self.locations)
                    if loc["id"] == self.editing_location_id
                ),
                None,
            )
            if location_idx is not None:
                self.locations[location_idx].update(form_data)
        else:
            new_id = max((loc["id"] for loc in self.locations), default=0) + 1
            new_location = {"id": new_id, **form_data}
            self.locations.append(new_location)
        self.toggle_modal()
        yield

    @rx.event
    def delete_location(self, location_id: int):
        self.locations = [loc for loc in self.locations if loc["id"] != location_id]

    @rx.var
    def filtered_locations(self) -> list[Location]:
        query = self.search_query.lower()
        return [
            loc
            for loc in self.locations
            if query in loc["name"].lower() or query in loc["address"].lower()
        ]

    @rx.event
    def set_search_query(self, query: str):
        self.search_query = query
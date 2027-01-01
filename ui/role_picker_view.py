"""First screen on launch: choose Organizer (PIN-protected) or Volunteer."""

import customtkinter as ctk

from database import get_all_volunteers
from services import (
    is_valid_pin_format,
    organizer_pin_is_set,
    set_organizer_pin,
    verify_organizer_pin,
)


class RolePickerView(ctk.CTkFrame):
    def __init__(self, master, app):
        super().__init__(master)
        self.app = app

        ctk.CTkLabel(self, text="Who's using VolunteerHub?",
                     font=ctk.CTkFont(size=24)).pack(pady=20)

        # Two side-by-side columns inside a transparent container.
        columns = ctk.CTkFrame(self, fg_color="transparent")
        columns.pack(pady=20)
        left = ctk.CTkFrame(columns)
        left.pack(side="left", padx=30, fill="y")
        right = ctk.CTkFrame(columns)
        right.pack(side="left", padx=30, fill="y")

        # ---------- Organizer column ----------
        self.creating_pin = not organizer_pin_is_set()
        heading = "Create an organizer PIN" if self.creating_pin else "I'm an organizer:"
        ctk.CTkLabel(left, text=heading, font=ctk.CTkFont(size=16)).pack(pady=(10, 4))

        self.pin_entry = ctk.CTkEntry(left, placeholder_text="PIN (4–8 digits)", show="•")
        self.pin_entry.pack(pady=6)

        self.pin_confirm = None
        if self.creating_pin:
            self.pin_confirm = ctk.CTkEntry(left, placeholder_text="Confirm PIN", show="•")
            self.pin_confirm.pack(pady=6)

        ctk.CTkButton(left, text="Organizer",
                      command=self._continue_as_organizer).pack(pady=10)

        self.pin_error = ctk.CTkLabel(left, text="", text_color="red")
        self.pin_error.pack()

        # ---------- Volunteer column ----------
        ctk.CTkLabel(right, text="I'm a volunteer:",
                     font=ctk.CTkFont(size=16)).pack(pady=(10, 4))

        self.volunteers = get_all_volunteers()
        if not self.volunteers:
            ctk.CTkLabel(right, text="No volunteers exist yet",
                         font=ctk.CTkFont(size=16)).pack(pady=20)
            return

        names = ["Select your name..."] + [
            f"{v.first_name} {v.last_name}" for v in self.volunteers
        ]
        self.name_menu = ctk.CTkOptionMenu(right, values=names)
        self.name_menu.pack(pady=6)

        ctk.CTkButton(right, text="Continue",
                      command=self._continue_as_volunteer).pack(pady=10)

        self.error_label = ctk.CTkLabel(right, text="", text_color="red")
        self.error_label.pack()

    # ---------- handlers ----------

    def _continue_as_organizer(self):
        pin = self.pin_entry.get().strip()

        # Format check: right shape?
        if not is_valid_pin_format(pin):
            self.pin_error.configure(text="PIN must be 4–8 digits")
            return

        # Semantic check: right meaning?
        if self.creating_pin:
            assert self.pin_confirm is not None
            if pin != self.pin_confirm.get().strip():
                self.pin_error.configure(text="PINs don't match")
                return
            set_organizer_pin(pin)
        else:
            if not verify_organizer_pin(pin):
                self.pin_error.configure(text="Incorrect PIN")
                self.pin_entry.delete(0, "end")
                return

        self.app.set_role("organizer")

    def _continue_as_volunteer(self):
        chosen = self.name_menu.get()
        for v in self.volunteers:
            if f"{v.first_name} {v.last_name}" == chosen:
                self.app.set_role("volunteer", v.id)
                return
        # .configure() changes a widget's properties after it's been created.
        self.error_label.configure(text="Please select your name")
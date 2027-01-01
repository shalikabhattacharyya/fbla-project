import customtkinter as ctk

class MyHoursView(ctk.CTkFrame):
    def __init__(self,master,app):
        super().__init__(master)
        self.app= app
        ctk.CTkLabel(self, text="My Hours", font=ctk.CTkFont(size=24)).pack(pady=20)

        
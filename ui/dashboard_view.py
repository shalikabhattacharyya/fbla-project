import customtkinter as ctk

class DashboardView(ctk.CTkFrame):
    def __init__(self,master,app):
        super().__init__(master)
        self.app= app
        ctk.CTkLabel(self, text="Dashboard", font=ctk.CTkFont(size=24)).pack(pady=20)

        
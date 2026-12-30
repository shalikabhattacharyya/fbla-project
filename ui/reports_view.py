import customtkinter as ctk

class ReportsView(ctk.CTkFrame):
    def __init__(self,master,app):
        super().__init__(master)
        self.app= app
        ctk.CTkLabel(self, text="Reports", font=ctk.CTkFont(size=24)).pack(pady=20)

        
import customtkinter as ctk

class OpportunitiesView(ctk.CTkFrame):
    def __init__(self,master,app):
        super().__init__(master)
        self.app= app
        ctk.CTkLabel(self, text="Opportunities", font=ctk.CTkFont(size=24)).pack(pady=20)

        
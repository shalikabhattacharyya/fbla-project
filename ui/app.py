import customtkinter as ctk 

from ui.dashboard_view import DashboardView
from ui.volunteers_view import VolunteersView
from ui.opportunities_view import OpportunitiesView
from ui.reports_view import ReportsView
from ui.help_view import HelpView

class App(ctk.CTk):
    """Main window: a sidebar of navigation buttons and a content area"""
    VIEWS = {
        "dashboard": ("Dashboard", DashboardView),
        "volunteers": ("Volunteers", VolunteersView),
        "reports": ("Reports", ReportsView),
        "help": ("Help", HelpView),
        "opportunities": ("Opportunities", OpportunitiesView)
    }

    def __init__(self):
        super().__init__()
        self.title("VolunteerHub")
        self.geometry("1100x700")

        # Two columns: sidebar fixed, content stretches
        self.grid_columnconfigure(1,weight =1)
        self.grid_rowconfigure(0,weight=1)
        
        self.sidebar = ctk.CTkFrame(self,width=200)
        self.sidebar.grid(row=0,column=0, sticky="nsew")

        self.content = ctk.CTkFrame(self)
        self.content.grid(row=0, column=1, sticky="nsew")

        self.current_view = None
        self._build_sidebar()
        self.show_view("dashboard")

    def _build_sidebar(self):
        ctk.CTkLabel(self.sidebar, text = "VolunteerHub",
                     font =ctk.CTkFont(size=20, weight="bold")).pack(pady=20)
        for key, (label, _) in self.VIEWS.items():
            ctk.CTkButton(self.sidebar, text=label,
                          command=lambda k=key: self.show_view(k)).pack(pady=6, padx=12, fill="x")

    def show_view(self, key: str):
        """Whatever is in the content area should be replaced with the named view"""
        if self.current_view is not None:
            self.current_view.destroy()
        _, view_class = self.VIEWS[key]
        self.current_view = view_class(self.content, self)
        self.current_view.pack(fill="both", expand=True)
        




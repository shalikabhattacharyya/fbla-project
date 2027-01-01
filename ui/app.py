import customtkinter as ctk 

from ui.dashboard_view import DashboardView
from ui.volunteers_view import VolunteersView
from ui.opportunities_view import OpportunitiesView
from ui.reports_view import ReportsView
from ui.help_view import HelpView
from ui.browse_view import BrowseView
from ui.my_hours_view import MyHoursView
from ui.my_schedule_view import MyScheduleView
from ui.role_picker_view import RolePickerView


class App(ctk.CTk):
    """Main window: a sidebar of navigation buttons and a content area"""
    ORGANIZER_VIEWS = {
        "dashboard": ("Dashboard", DashboardView),
        "volunteers": ("Volunteers", VolunteersView),
        "opportunities": ("Opportunities", OpportunitiesView),
        "reports": ("Reports", ReportsView),
        "help": ("Help", HelpView),
    }

    VOLUNTEER_VIEWS = {
        "browse": ("Browse Opportunities", BrowseView),
        "my_schedule": ("My Schedule", MyScheduleView),
        "my_hours": ("My Hours", MyHoursView),
        "help": ("Help", HelpView),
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

        self.role = None
        self.current_volunteer_id = None
        self.views = {}

        self.current_view = None
        self.show_role_picker()



    def show_role_picker(self):
        """Clear the sidebar and show the role selection screen"""
        for widget in self.sidebar.winfo_children(): # Tkinter's winfo_children() lists everything inside this widget
            widget.destroy()
        if self.current_view is not None:
            self.current_view.destroy()
        self.current_view = RolePickerView(self.content, self)
        self.current_view.pack(fill = "both", expand=True)

    def set_role(self, role: str, volunteer_id: int | None = None):
        """Store the chosen role, build its sidebar, and open its first screen"""
        self.role = role
        self.current_volunteer_id = volunteer_id
        if role == "organizer":
            self.views = self.ORGANIZER_VIEWS
        else:
            self.views = self.VOLUNTEER_VIEWS
        self._build_sidebar()
        first_key = next(iter(self.views))
        self.show_view(first_key)


    def _build_sidebar(self):
        ctk.CTkLabel(self.sidebar, text = "VolunteerHub",
                     font =ctk.CTkFont(size=20, weight="bold")).pack(pady=20)
        for key, (label, _) in self.views.items():
            ctk.CTkButton(self.sidebar, text=label,
                          command=lambda k=key: self.show_view(k)).pack(pady=6, padx=12, fill="x")
        ctk.CTkButton(self.sidebar, text="Switch role",
                          command=self.show_role_picker).pack(pady=6, padx=12, fill="x")
    
    def show_view(self, key: str):
        """Whatever is in the content area should be replaced with the named view"""
        if self.current_view is not None:
            self.current_view.destroy()
        _, view_class = self.views[key]
        self.current_view = view_class(self.content, self)
        self.current_view.pack(fill="both", expand=True)


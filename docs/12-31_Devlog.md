12/31/26

File: ![Role Picker](docs/images/1-1_Dashboard.png)

File: ![Organizer sidebar](docs/images/12-31_Organizer_View.png)

File: ![Volunteer sidebar](docs/images/12-31_Volunteer_View.png)

What I did:
    - Built role picker screen
        - Organizer button
        - Volunteer name dropdown
        - Continue Button
        - Error Message
    - Two versions of the sidebar for organizers and volunteers
        - Chosen at launch
        - Button to switch roles
    - Added set_role and show_role_picker to App


Decisions I made and why:
    - Roles instead of logins. The user picks Organizer or Volunteer, no passwords or accounts. It is a feature I will add moving forward, but for now, I want to be able to quickly switch between roles.
    - One nonprofit per install. No organizations table or organization_id anywhere. Each nonprofit runs its own copy with its own .db file. Multi-tenant would mean scoping every query plus real authentication.
    - Dropdown starts on "Select your name..." instead of the first volunteer, so nobody accidentally continues as whoever is first alphabetically. Clicking Continue without picking shows an error instead of silently doing nothing. First real input validation.
    - Switch role button instead of closing the app. For ease of access, if incorrect role was accidentally chosen.


What broke and how I fixed it:
    - self.name_menu = CTkOptionMenu(...).pack() stored None because .pack() returns none, so .get() crashed later. Fixed by putting create and pack on separate lines when you need the widget reference.
    - self.sidebar.winfo_children without a () looped over the method instead of calling it


Next:
    - Organizer PIN
    - Organizer screens (volunteers first)
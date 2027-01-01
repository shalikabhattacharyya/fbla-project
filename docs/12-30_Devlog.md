12/30/26

File: ![Sidebar.png](12-30_Siidebar.png)

What I did:
    - Made the database schema
    - Made the volunteer CRUD
    - Displayed a working app window

Decisions I made and why:
    - Decided to archive a volunteer which sets their is_active to 0 rather than running DELETE. Their rows in signups and hours_log point at their volunteers row through foreign keys, so deleting the volunteer means you would have to delete the rows as well. This would affect the organizer's hours report, as it would silently lose data. Archiving hides from the lists but keeps them in the records. AKA a "soft delete"
    - Used ? placeholders for every query instead of f-strings so user input gets passed to SQLite as data, not glued into the SQL. Otherwise someone could type something like x' OR '1'='1 into a form and change what the query does (SQL injection).
    - Used a relative path to make the project portable
    - Why Python/ CustomTkinter/ SQLite:
        - Python: Highly readable, and its standard library already covers persistence (sqlite3), serialization (csv,json), and validation (re, datetime) with no extra dependencies
        - CustomTkinter: No heavy framework to install as it builds on Tkinter which ships with Python. Produces a native-desktop window which fulfills the rubric's "standalone" requirement while adding a modern look.
        - SQLite: The app is a standalone desktop tool for one coordinator. Whole database is a single file, no server to install or run, but am still allowed to get real SQL so the database enforces data rules itself. 

What broke and how I fixed it:
    - Missed double underscores in "__main__" which caused create_tables() to never run. 
    - FOREIGN KEY takes a column as its argument, not the name of the table


Next: 
    - Role picker
    - Organizer screens


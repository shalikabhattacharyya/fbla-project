from database import create_tables
from ui.app import App

if __name__ == "__main__":
    create_tables()
    App().mainloop()

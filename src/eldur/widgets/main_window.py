from gi.repository import Adw

from eldur.widgets.header_bar import HeaderBar


class MainWindow(Adw.ApplicationWindow):
    def __init__(self, application):
        super().__init__()

        self.set_application(application)
        self.set_title("Eldur")
        self.set_default_size(500, 600)

        view = Adw.ToolbarView()
        view.add_top_bar(HeaderBar())

        self.set_content(view)

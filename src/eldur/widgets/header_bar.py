from gi.repository import Adw

from eldur.widgets.menu_button import MenuButton
from eldur.widgets.play_button import PlayButton


class HeaderBar(Adw.Bin):
    def __init__(self):
        super().__init__()

        self._headerbar = Adw.HeaderBar()

        self._headerbar.pack_start(MenuButton())
        self._headerbar.pack_start(PlayButton())
        self._headerbar.set_decoration_layout("icon:minimize,close")

        self.set_child(self._headerbar)

"""首页。"""

import ttkbootstrap as ttk

from pages._layout import build_centered_panel

WELCOME_TITLE = "欢迎使用 ExcelFlow"
WELCOME_SUBTITLE = "请选择左侧功能。"


class HomePage(ttk.Frame):
    """默认欢迎页。"""

    def __init__(self, parent: ttk.Widget) -> None:
        super().__init__(parent)
        build_centered_panel(self, WELCOME_TITLE, WELCOME_SUBTITLE)

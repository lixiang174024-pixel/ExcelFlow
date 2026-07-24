"""设置页面。"""

import ttkbootstrap as ttk

from pages._layout import build_centered_panel

PAGE_TITLE = "设置"
PAGE_SUBTITLE = "功能开发中，敬请期待。"


class SettingsPage(ttk.Frame):
    """设置页。"""

    def __init__(self, parent: ttk.Widget) -> None:
        super().__init__(parent)
        build_centered_panel(self, PAGE_TITLE, PAGE_SUBTITLE)

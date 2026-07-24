"""数据去重页面。"""

import ttkbootstrap as ttk

from pages._layout import build_centered_panel

PAGE_TITLE = "数据去重"
PAGE_SUBTITLE = "功能开发中，敬请期待。"


class DeduplicatePage(ttk.Frame):
    """数据去重功能页。"""

    def __init__(self, parent: ttk.Widget) -> None:
        super().__init__(parent)
        build_centered_panel(self, PAGE_TITLE, PAGE_SUBTITLE)

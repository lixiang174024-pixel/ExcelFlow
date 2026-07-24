"""合并 Excel 页面。"""

import ttkbootstrap as ttk

from pages._layout import build_centered_panel

PAGE_TITLE = "合并Excel"
PAGE_SUBTITLE = "功能开发中，敬请期待。"


class MergePage(ttk.Frame):
    """合并 Excel 功能页。"""

    def __init__(self, parent: ttk.Widget) -> None:
        super().__init__(parent)
        build_centered_panel(self, PAGE_TITLE, PAGE_SUBTITLE)

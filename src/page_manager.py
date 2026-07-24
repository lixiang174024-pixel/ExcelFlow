"""页面管理系统。"""

import ttkbootstrap as ttk
from ttkbootstrap.constants import NSEW


class PageManager:
    """管理 Frame 页面的注册与切换。"""

    def __init__(self, container: ttk.Frame) -> None:
        self.container = container
        self.container.columnconfigure(0, weight=1)
        self.container.rowconfigure(0, weight=1)

        self._pages: dict[str, ttk.Frame] = {}
        self._current_key: str | None = None

    def register(self, key: str, page_cls: type[ttk.Frame]) -> None:
        """注册并实例化页面，初始状态为隐藏。"""
        page = page_cls(self.container)
        page.grid(row=0, column=0, sticky=NSEW)
        page.grid_remove()
        self._pages[key] = page

    def show(self, key: str) -> None:
        """隐藏当前页面，显示目标页面。"""
        if key not in self._pages:
            raise KeyError(f"未注册的页面: {key}")

        if self._current_key == key:
            return

        if self._current_key is not None:
            self._pages[self._current_key].grid_remove()

        self._pages[key].grid()
        self._current_key = key

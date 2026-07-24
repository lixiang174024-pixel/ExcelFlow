"""页面布局辅助函数。"""

import ttkbootstrap as ttk
from ttkbootstrap.constants import CENTER, N, W


def build_centered_panel(
    parent: ttk.Frame,
    title: str,
    subtitle: str,
) -> None:
    """在工作区居中显示标题与副标题。"""
    panel = ttk.Frame(parent, bootstyle="light", padding=48)
    panel.place(relx=0.5, rely=0.42, anchor=N)

    ttk.Label(
        panel,
        text=title,
        font=("Segoe UI", 20),
        bootstyle="dark",
        anchor=CENTER,
    ).pack()

    ttk.Label(
        panel,
        text=subtitle,
        font=("Segoe UI", 12),
        bootstyle="secondary",
        anchor=CENTER,
    ).pack(pady=(12, 0))

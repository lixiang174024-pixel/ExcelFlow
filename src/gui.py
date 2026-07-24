"""ExcelFlow 图形界面。"""

import ttkbootstrap as ttk
from ttkbootstrap.constants import (
    BOTH,
    DISABLED,
    END,
    EW,
    LEFT,
    NSEW,
    W,
    X,
    Y,
    YES,
)
from ttkbootstrap.widgets import ScrolledText

from page_manager import PageManager
from pages import PAGE_REGISTRY

NAV_ITEMS: list[tuple[str, str]] = [
    ("📊", "合并Excel"),
    ("📑", "拆分Excel"),
    ("🔄", "CSV转换"),
    ("🗑", "数据去重"),
    ("📈", "数据统计"),
    ("⚙", "设置"),
]

SIDEBAR_WIDTH = 220
WINDOW_SIZE = (1100, 700)


class ExcelFlowApp:
    """ExcelFlow 主窗口。"""

    def __init__(self) -> None:
        self.root = ttk.Window(
            title="ExcelFlow",
            themename="litera",
            size=WINDOW_SIZE,
            resizable=(True, True),
        )
        self.root.minsize(*WINDOW_SIZE)

        self._nav_buttons: dict[str, ttk.Button] = {}
        self._active_nav: str | None = None
        self.page_manager: PageManager

        self._build_layout()
        self._show_home()

    def _build_layout(self) -> None:
        container = ttk.Frame(self.root, padding=0)
        container.pack(fill=BOTH, expand=YES)

        self._build_sidebar(container)

        content = ttk.Frame(container, padding=(24, 20, 24, 16))
        content.pack(side=LEFT, fill=BOTH, expand=YES)
        content.columnconfigure(0, weight=1)
        content.rowconfigure(1, weight=1)

        self._build_header(content)
        self._build_page_container(content)
        self._build_log_area(content)

    def _build_sidebar(self, parent: ttk.Frame) -> None:
        sidebar = ttk.Frame(parent, bootstyle="secondary", width=SIDEBAR_WIDTH)
        sidebar.pack(side=LEFT, fill=Y)
        sidebar.pack_propagate(False)

        brand = ttk.Frame(sidebar, bootstyle="secondary", padding=(20, 28, 20, 20))
        brand.pack(fill=X)

        ttk.Label(
            brand,
            text="ExcelFlow",
            font=("Segoe UI", 18, "bold"),
            bootstyle="inverse-secondary",
        ).pack(anchor=W)

        ttk.Label(
            brand,
            text="导航",
            font=("Segoe UI", 9),
            bootstyle="inverse-secondary",
        ).pack(anchor=W, pady=(18, 8))

        nav = ttk.Frame(sidebar, bootstyle="secondary", padding=(12, 0, 12, 12))
        nav.pack(fill=BOTH, expand=YES)

        for icon, label in NAV_ITEMS:
            btn = ttk.Button(
                nav,
                text=f" {icon}  {label}",
                bootstyle="secondary",
                command=lambda name=label: self._on_nav_select(name),
            )
            btn.pack(fill=X, pady=3, ipady=6)
            self._nav_buttons[label] = btn

    def _build_header(self, parent: ttk.Frame) -> None:
        header = ttk.Frame(parent)
        header.grid(row=0, column=0, sticky=EW, pady=(0, 8))
        header.columnconfigure(0, weight=1)

        ttk.Label(
            header,
            text="ExcelFlow",
            font=("Segoe UI", 26, "bold"),
            bootstyle="dark",
        ).grid(row=0, column=0, sticky=W)

        ttk.Label(
            header,
            text="Professional Excel Toolkit",
            font=("Segoe UI", 11),
            bootstyle="secondary",
        ).grid(row=1, column=0, sticky=W, pady=(4, 12))

        ttk.Separator(header, bootstyle="secondary").grid(
            row=2, column=0, sticky=EW
        )

    def _build_page_container(self, parent: ttk.Frame) -> None:
        work = ttk.Frame(parent, padding=(0, 8, 0, 0))
        work.grid(row=1, column=0, sticky=NSEW)
        work.columnconfigure(0, weight=1)
        work.rowconfigure(0, weight=1)

        self.page_manager = PageManager(work)
        for key, page_cls in PAGE_REGISTRY.items():
            self.page_manager.register(key, page_cls)

    def _build_log_area(self, parent: ttk.Frame) -> None:
        log_frame = ttk.Labelframe(
            parent,
            text=" 运行日志 ",
            bootstyle="secondary",
            padding=(12, 8),
        )
        log_frame.grid(row=2, column=0, sticky=EW, pady=(16, 0))
        log_frame.columnconfigure(0, weight=1)

        self.log_text = ScrolledText(
            log_frame,
            height=6,
            autohide=True,
            bootstyle="secondary",
            font=("Consolas", 10),
        )
        self.log_text.grid(row=0, column=0, sticky=EW)
        self.log_text.insert(END, "就绪。\n")
        self.log_text.text.config(state=DISABLED)

    def _set_nav_active(self, label: str | None) -> None:
        for name, btn in self._nav_buttons.items():
            btn.configure(bootstyle="primary" if name == label else "secondary")

    def _show_home(self) -> None:
        self._active_nav = None
        self._set_nav_active(None)
        self.page_manager.show("home")

    def _on_nav_select(self, label: str) -> None:
        self._active_nav = label
        self._set_nav_active(label)
        self.page_manager.show(label)

    def run(self) -> None:
        self.root.mainloop()


def launch_app() -> None:
    """启动 ExcelFlow 应用程序。"""
    app = ExcelFlowApp()
    app.run()

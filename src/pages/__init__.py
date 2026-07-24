"""页面模块。"""

from pages.csv_page import CsvPage
from pages.deduplicate_page import DeduplicatePage
from pages.home_page import HomePage
from pages.merge_page import MergePage
from pages.settings_page import SettingsPage
from pages.split_page import SplitPage
from pages.statistics_page import StatisticsPage

PAGE_REGISTRY: dict[str, type] = {
    "home": HomePage,
    "合并Excel": MergePage,
    "拆分Excel": SplitPage,
    "CSV转换": CsvPage,
    "数据去重": DeduplicatePage,
    "数据统计": StatisticsPage,
    "设置": SettingsPage,
}

__all__ = [
    "PAGE_REGISTRY",
    "CsvPage",
    "DeduplicatePage",
    "HomePage",
    "MergePage",
    "SettingsPage",
    "SplitPage",
    "StatisticsPage",
]

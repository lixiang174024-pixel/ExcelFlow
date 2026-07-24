"""Excel 与 CSV 互转功能。"""

from pathlib import Path

import pandas as pd


def excel_to_csv(input_path: Path, output_path: Path) -> None:
    """将 Excel 文件转换为 CSV。"""
    df = pd.read_excel(input_path)
    df.to_csv(output_path, index=False, encoding="utf-8-sig")


def csv_to_excel(input_path: Path, output_path: Path) -> None:
    """将 CSV 文件转换为 Excel。"""
    df = pd.read_csv(input_path)
    df.to_excel(output_path, index=False)

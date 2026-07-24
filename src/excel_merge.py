"""Excel 合并功能。"""

from pathlib import Path

import pandas as pd


def merge_excel_files(file_paths: list[Path], output_path: Path) -> None:
    """将多个 Excel 文件合并为一个文件。"""
    frames = [pd.read_excel(path) for path in file_paths]
    merged = pd.concat(frames, ignore_index=True)
    merged.to_excel(output_path, index=False)

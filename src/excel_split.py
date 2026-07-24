"""Excel 拆分功能。"""

from pathlib import Path

import pandas as pd


def split_excel_by_column(
    input_path: Path, output_dir: Path, column: str
) -> None:
    """按指定列的值将 Excel 拆分为多个文件。"""
    df = pd.read_excel(input_path)
    output_dir.mkdir(parents=True, exist_ok=True)

    for value, group in df.groupby(column):
        safe_name = str(value).replace("/", "_")
        group.to_excel(output_dir / f"{safe_name}.xlsx", index=False)

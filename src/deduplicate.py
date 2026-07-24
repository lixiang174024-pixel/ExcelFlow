"""Excel 去重功能。"""

from pathlib import Path

import pandas as pd


def deduplicate_excel(
    input_path: Path,
    output_path: Path,
    subset: list[str] | None = None,
) -> None:
    """去除 Excel 中的重复行。"""
    df = pd.read_excel(input_path)
    deduped = df.drop_duplicates(subset=subset, keep="first")
    deduped.to_excel(output_path, index=False)

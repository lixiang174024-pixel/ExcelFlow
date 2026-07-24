# Excel-Assist

Excel 辅助工具，支持合并、拆分、格式转换与去重。

## 功能

- **合并** — 将多个 Excel 文件合并为一个
- **拆分** — 按列值拆分为多个文件
- **转换** — Excel 与 CSV 互转
- **去重** — 去除重复行

## 项目结构

```
Excel-Assist/
├── src/
│   ├── main.py           # 入口
│   ├── gui.py            # 图形界面
│   ├── excel_merge.py    # 合并
│   ├── excel_split.py    # 拆分
│   ├── csv_convert.py    # 格式转换
│   ├── deduplicate.py    # 去重
│   └── utils.py          # 工具函数
├── assets/               # 静态资源
├── output/               # 输出目录
├── tests/                # 测试
├── requirements.txt
└── README.md
```

## 安装

```bash
pip install -r requirements.txt
```

## 运行

```bash
python src/main.py
```

# clean-old-pics

清理指定目录下创建时间超过一定天数的旧图片。

支持 dry-run 预览、自定义天数阈值、自定义扩展名。macOS 上使用真正的创建时间（`birthtime`），其他平台 fallback 到修改时间（`mtime`）。

## 环境要求

- Python 3.6.8 及以上
- 仅使用标准库，无需 `pip install`

## 用法

```bash
# 预览（dry-run，只列出不删除）
python3 clean_old_pics.py <目录>

# 真正执行删除
python3 clean_old_pics.py <目录> --delete

# 自定义天数阈值（默认 365 天）
python3 clean_old_pics.py <目录> --days 730

# 自定义扩展名
python3 clean_old_pics.py <目录> --ext jpg png

# 组合使用
python3 clean_old_pics.py ~/Pictures --days 180 --ext jpg heic --delete
```

## 参数

| 参数 | 说明 | 默认值 |
| --- | --- | --- |
| `directory` | 要清理的目录（必填） | — |
| `--days` | 超过多少天算旧 | `365` |
| `--ext` | 匹配的扩展名（可多个） | `jpg jpeg png gif bmp webp tiff heic` |
| `--delete` | 真正删除；不加则只列出 | 关闭 |

## 输出示例

```
模式: DRY-RUN（仅列出，不删除）
目录: /Users/you/Pictures
阈值: 创建时间早于 2024-05-21 00:00:00（365 天前）
扩展名: bmp, gif, heic, jpeg, jpg, png, tiff, webp
------------------------------------------------------------
  [2023-08-12]   2.1MB  2023/holiday/IMG_0001.jpg
  [2024-01-03]   1.5MB  2024/screenshots/snap.png
------------------------------------------------------------
将删除: 2 个文件, 共 3.6MB

确认无误后加 --delete 真正执行删除。
```

## 建议流程

1. 先不加 `--delete` 跑一遍，确认列表无误
2. 必要时用 `--days` 和 `--ext` 收窄范围
3. 加 `--delete` 真正执行

> 删除是不可逆操作，建议在重要目录上先备份再执行。

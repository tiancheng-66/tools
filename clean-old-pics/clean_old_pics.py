#!/usr/bin/env python3
"""
清理指定目录下创建时间超过一年的图片文件。

用法:
    python clean_old_pics.py <目录>                # dry-run，只列出不删除
    python clean_old_pics.py <目录> --delete       # 真正执行删除
    python clean_old_pics.py <目录> --days 365     # 自定义阈值天数（默认 365）
    python clean_old_pics.py <目录> --ext jpg png  # 自定义扩展名

在 macOS 上会优先使用 birthtime（真正的创建时间）；
其他平台 fallback 到 mtime（修改时间）。
"""
import argparse
import os
import sys
import time
from pathlib import Path
from typing import Iterator, Set

DEFAULT_EXTS = {"jpg", "jpeg", "png", "gif", "bmp", "webp", "tiff", "heic"}


def get_creation_time(path: Path) -> float:
    """返回文件创建时间的 Unix 时间戳。macOS 用 birthtime，其他平台用 mtime。"""
    st = path.stat()
    return getattr(st, "st_birthtime", st.st_mtime)


def iter_old_images(root: Path, exts: Set[str], cutoff: float) -> Iterator[Path]:
    """递归遍历 root，yield 创建时间早于 cutoff 的图片路径。"""
    for dirpath, _, filenames in os.walk(root):
        for name in filenames:
            ext = name.rsplit(".", 1)[-1].lower() if "." in name else ""
            if ext not in exts:
                continue
            path = Path(dirpath) / name
            try:
                if get_creation_time(path) < cutoff:
                    yield path
            except OSError as e:
                print(f"  [跳过] 无法读取 {path}: {e}", file=sys.stderr)


def human_size(n: int) -> str:
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if n < 1024:
            return f"{n:.1f}{unit}"
        n /= 1024
    return f"{n:.1f}PB"


def main() -> int:
    parser = argparse.ArgumentParser(description="清理超过指定天数的旧图片")
    parser.add_argument("directory", help="要清理的目录")
    parser.add_argument("--days", type=int, default=365, help="超过多少天算旧（默认 365）")
    parser.add_argument(
        "--ext",
        nargs="+",
        default=sorted(DEFAULT_EXTS),
        help=f"要匹配的扩展名（默认: {' '.join(sorted(DEFAULT_EXTS))}）",
    )
    parser.add_argument("--delete", action="store_true", help="真正删除（不加只列出）")
    args = parser.parse_args()

    root = Path(args.directory).expanduser().resolve()
    if not root.is_dir():
        print(f"错误: {root} 不是一个有效目录", file=sys.stderr)
        return 1

    exts = {e.lower().lstrip(".") for e in args.ext}
    cutoff = time.time() - args.days * 86400
    cutoff_str = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(cutoff))

    mode = "删除" if args.delete else "DRY-RUN（仅列出，不删除）"
    print(f"模式: {mode}")
    print(f"目录: {root}")
    print(f"阈值: 创建时间早于 {cutoff_str}（{args.days} 天前）")
    print(f"扩展名: {', '.join(sorted(exts))}")
    print("-" * 60)

    count = 0
    total_size = 0
    errors = 0
    for path in iter_old_images(root, exts, cutoff):
        try:
            size = path.stat().st_size
            ctime = get_creation_time(path)
        except OSError as e:
            print(f"  [跳过] {path}: {e}", file=sys.stderr)
            continue

        ctime_str = time.strftime("%Y-%m-%d", time.localtime(ctime))
        rel = path.relative_to(root)
        print(f"  [{ctime_str}] {human_size(size):>8}  {rel}")

        if args.delete:
            try:
                path.unlink()
            except OSError as e:
                print(f"    !! 删除失败: {e}", file=sys.stderr)
                errors += 1
                continue

        count += 1
        total_size += size

    print("-" * 60)
    verb = "已删除" if args.delete else "将删除"
    print(f"{verb}: {count} 个文件, 共 {human_size(total_size)}")
    if errors:
        print(f"失败: {errors} 个", file=sys.stderr)
    if not args.delete and count > 0:
        print("\n确认无误后加 --delete 真正执行删除。")
    return 0 if errors == 0 else 2


if __name__ == "__main__":
    sys.exit(main())

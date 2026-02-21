#!/usr/bin/env python3
"""Display data (files and subdirectories) inside a given folder."""

import os
import sys
from datetime import datetime


def format_size(size_bytes):
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if size_bytes < 1024:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024
    return f"{size_bytes:.1f} PB"


def display_folder(path="."):
    if not os.path.isdir(path):
        print(f"Error: '{path}' is not a valid directory.")
        sys.exit(1)

    abs_path = os.path.abspath(path)
    print(f"Folder: {abs_path}\n")

    header = f"{'Name':<40} {'Type':<6} {'Size':>10}  {'Last Modified'}"
    print(header)
    print("-" * len(header))

    entries = sorted(os.scandir(abs_path), key=lambda e: (not e.is_dir(), e.name.lower()))

    if not entries:
        print("  (empty)")
        return

    for entry in entries:
        stat = entry.stat()
        entry_type = "DIR" if entry.is_dir() else "FILE"
        size = format_size(stat.st_size) if entry.is_file() else "-"
        modified = datetime.fromtimestamp(stat.st_mtime).strftime("%Y-%m-%d %H:%M")
        print(f"{entry.name:<40} {entry_type:<6} {size:>10}  {modified}")

    total_files = sum(1 for e in os.scandir(abs_path) if e.is_file())
    total_dirs = sum(1 for e in os.scandir(abs_path) if e.is_dir())
    print(f"\nTotal: {total_dirs} director{'ies' if total_dirs != 1 else 'y'}, {total_files} file{'s' if total_files != 1 else ''}")


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "."
    display_folder(target)

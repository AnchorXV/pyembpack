import os
from pathlib import Path

def name_from_filename(filename: str, remove_extension: bool = False) -> str:
    p = Path(filename)
    return p.stem if remove_extension else p.name

def name_from_filename_no_extension(filename: str, keep_path: bool = False) -> str:
    p = Path(filename)
    return str(p.with_suffix('')) if keep_path else p.stem

def folder_from_filename(filename: str) -> str:
    p = Path(filename)
    folder = str(p.parent)
    return folder + os.sep if folder != '.' else ""

def extension_from_filename(filename: str, lower: bool = False) -> str:
    ext = Path(filename).suffix
    if ext.startswith('.'):
        ext = ext[1:]
    return ext.lower() if lower else ext

def split_string(string: str, delimiter: str) -> list[str]:
    return string.split(delimiter)
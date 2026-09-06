from pathlib import Path

def replace_in_file(file_path, replacements):
    path = Path(file_path)

    if not path.exists():
      print(f"File not found: {file_path}")
      return

    content = path.read_text(encoding="utf-8")

    for old, new in replacements:
        content = content.replace(old, new)

    path.write_text(content, encoding="utf-8")

    print(f"Updated config at {path}")
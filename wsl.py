import re

def get_prefix(match):
  return f"/mnt/{match.groups()[0].lower()}/"

def from_windows_to_wsl_path(path: str):
  withNormalSlashes = path.replace("\\", "/")
  return re.sub(re.compile("^(\\w):/"), get_prefix, withNormalSlashes)

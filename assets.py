import argparse, hashlib,json
from pathlib import Path

def inventory(root):
    root=Path(root)
    if not root.is_dir():raise ValueError("Folder required")
    result=[]
    for p in sorted(root.rglob("*")):
        if p.is_symlink() or not p.is_file() or ".git" in p.parts:continue
        h=hashlib.sha256()
        with p.open("rb") as f:
            for chunk in iter(lambda:f.read(65536),b""):h.update(chunk)
        result.append({"path":p.relative_to(root).as_posix(),"bytes":p.stat().st_size,"sha256":h.hexdigest()})
    return result
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("folder");a=p.parse_args();print(json.dumps(inventory(a.folder),indent=2))

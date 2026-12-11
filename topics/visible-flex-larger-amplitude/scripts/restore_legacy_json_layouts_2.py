"""Restore and verify the original byte layout of compacted legacy JSON."""
from pathlib import Path
import json,hashlib,sys
root=Path(__file__).resolve().parents[1]
def restore(name):
    path=root/name
    assert path.resolve().is_relative_to(root)
    for inventory in (root/"notes").glob("legacy-json-layouts-2-*.json"):
        records=json.loads(inventory.read_text())
        for row in records:
            p,sha,indent,ascii,newline=row
            if p==name:
                value=json.loads(path.read_bytes())
                data=(json.dumps(value,indent=indent,ensure_ascii=ascii)+newline).encode()
                assert hashlib.sha256(data).hexdigest()==sha
                return data
    raise KeyError(name)
if __name__=="__main__":
    sys.stdout.buffer.write(restore(sys.argv[1]))

"""Storage-only R309 continuation. Keep only the four signed fields retained from each radial subbox."""
from hashlib import sha256
from pathlib import Path
import sys

owner = Path(sys.argv.pop(1))
code = owner.read_bytes()
assert sha256(code).hexdigest() == '9e9e58a861066fdda54b39752a75284030b9f5c2f5f7d13110024dd56568d90c'
old = b'    boxes.append(calc(rh))'
new = b'    subbox=calc(rh)\n    boxes.append(SimpleNamespace(local=subbox.local,balance=subbox.balance))\n    del subbox'
assert code.count(old) == 1
exec(compile(code.replace(old, new), str(owner), 'exec'), dict(__name__='__main__', __file__=str(owner)))

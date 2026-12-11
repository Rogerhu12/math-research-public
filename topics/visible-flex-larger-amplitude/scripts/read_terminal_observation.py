"""Write a byte-identical original terminal report on stdout without changing the checkout."""
import gzip,hashlib,json,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
catalog=json.loads((root/'notes/terminal-observations-lossless.json').read_text())['reports']
for key in sys.argv[1:] or catalog:
    item=catalog[key]
    original=(root/key)
    z=(root/(key+'.gz')).read_bytes()
    assert hashlib.sha256(z).hexdigest()==item['gzip_sha256']
    b=gzip.decompress(z)
    assert len(b)==item['bytes']
    assert hashlib.sha256(b).hexdigest()==item['sha256']
    assert hashlib.sha1(b"blob "+str(len(b)).encode()+bytes([0])+b).hexdigest()==item['git']
    assert (root/item['terminal']).is_file()
    if len(sys.argv)==2:sys.stdout.buffer.write(b)
    else:print(key,item['git'])

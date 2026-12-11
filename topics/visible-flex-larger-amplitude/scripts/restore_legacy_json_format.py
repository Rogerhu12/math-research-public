"""Restore legacy JSON indentation without changing any literal token."""
import re,hashlib
from pathlib import Path
TOKEN=re.compile(r'"(?:\\.|[^"\\])*"|[{}\[\],:]|-?(?:0|[1-9]\d*)(?:\.\d+)?(?:[eE][+-]?\d+)?|true|false|null')
def tokens(text):
    out=[];at=0
    for m in TOKEN.finditer(text):
        assert not text[at:m.start()].strip()
        out.append(m.group());at=m.end()
    assert not text[at:].strip()
    return out
def restore(data,indent,trailing):
    ts=tokens(data.decode());out=[];depth=0
    for i,t in enumerate(ts):
        before=ts[i-1] if i else ""
        after=ts[i+1] if i+1<len(ts) else ""
        if t in ("{","["):
            out.append(t);depth+=1
            if after not in ("}","]"):out.append("\n"+indent*depth)
        elif t in ("}","]"):
            depth-=1
            if before not in ("{","["):out.append("\n"+indent*depth)
            out.append(t)
        elif t==",":out.append(",\n"+indent*depth)
        elif t==":":out.append(": ")
        else:out.append(t)
    assert depth==0
    return ("".join(out)+trailing).encode()
if __name__=="__main__":
    import argparse,sys
    p=argparse.ArgumentParser()
    p.add_argument("file");p.add_argument("--indent",default="2")
    p.add_argument("--trailing-newline",action="store_true")
    p.add_argument("--sha256",required=True)
    a=p.parse_args()
    indent="\t" if a.indent=="tab" else " "*int(a.indent)
    out=restore(Path(a.file).read_bytes(),indent,"\n" if a.trailing_newline else "")
    assert hashlib.sha256(out).hexdigest()==a.sha256
    sys.stdout.buffer.write(out)

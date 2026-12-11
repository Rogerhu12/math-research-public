"""Recover exact scientific source files from an immutable workflow in this repository."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('manifest',type=Path)
    ap.add_argument('output',type=Path)
    ap.add_argument('--repository',type=Path,default=Path('.'))
    args=ap.parse_args()
    spec=json.loads(args.manifest.read_text())['source']
    rev=spec['revision']+':'+spec['workflow']
    def get(*cmd):
        return subprocess.run(['git','-C',str(args.repository),*cmd],
                              stdout=subprocess.PIPE,check=True).stdout
    size=int(get('cat-file','-s',rev))
    if not 0<size<100000:raise ValueError('unexpected workflow size')
    lines=get('show',rev).splitlines(keepends=True)
    args.output.mkdir(parents=True,exist_ok=True)
    for f in spec['files']:
        path=f['name'];tag=f['terminator'];indent=b'          '
        if Path(path).name!=path:raise ValueError('unexpected source name')
        start=indent+("cat > "+path+" <<'"+tag+"'\n").encode('ascii')
        stop=indent+tag.encode('ascii')+b'\n'
        if lines.count(start)!=1:raise ValueError('source marker '+path)
        i=lines.index(start)+1;j=lines.index(stop,i)
        if not all(x.startswith(indent) for x in lines[i:j]):raise ValueError('literal indentation')
        data=b''.join(x[len(indent):] for x in lines[i:j])
        if len(data)!=f['bytes'] or hashlib.sha256(data).hexdigest()!=f['sha256']:
            raise ValueError('source identity '+path)
        dst=args.output/path
        if dst.exists():
            if dst.read_bytes()!=data:raise ValueError('different existing output '+str(dst))
        else:
            with dst.open('xb') as stream:stream.write(data)
        print(path,len(data),hashlib.sha256(data).hexdigest())


if __name__=='__main__':main()

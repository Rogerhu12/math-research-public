"""Read the original two endpoint outputs; no quadrature is repeated."""
import hashlib,subprocess,json,zipfile,io
from pathlib import Path
from flint import arb,ctx
ctx.prec=128
parent="repos/Rogerhu12/math-research-public/actions"
def gh(x):
    return subprocess.check_output(["gh","api",parent+x])
tot=[arb(0) for i in range(4)]
checks={}
for run,n,name,filename in [('48620216203',28,'broad-period-inequality','integral.json'),('48617530167',8,'primitive-cohomology-bounds','trial.json')]:
    art=json.loads(gh("/runs/"+run+"/artifacts?per_page=100"))["artifacts"]
    assert len(art)==n
    for j in range(n):
        a,=[z for z in art if z['name']=="larger-%s-%d-"%(name,j)+run]
        with zipfile.ZipFile(io.BytesIO(gh("/artifacts/%d/zip"%a["id"]))) as f:
            raw=f.read(filename);src=f.read('source.py')
        row=json.loads(raw)
        v=dict(word=j,name=name,sha=hashlib.sha256(raw).hexdigest(),source=hashlib.sha256(src).hexdigest())
        assert checks.setdefault(name,v["source"])==v["source"]
        if n==28:
            h=j//14
            assert row["word"]==j and row['h']==h and row['Q']==2520 and row['N']==2160
            for i,x in enumerate(row['upper']):tot[2*h+i]+=arb(x)
        else:v["rows"]=row["rows"]
        print("SLICE",json.dumps(v),flush=True)
P=tot[0]*(tot[2] if tot[2]>tot[3] else tot[3])
result=dict(bounds=list(map(str,tot)),prod=str(P),floor=str((1-P)/(1+P)))
print("PROVED",json.dumps(result))
b=json.dumps(result).encode();Path("combined.json").write_bytes(b)
print("DIGEST","combined.json",len(b),hashlib.sha256(b).hexdigest())

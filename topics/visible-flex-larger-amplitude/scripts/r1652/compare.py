"""Read the original whole conformal energy outputs; no quadrature is repeated."""
import hashlib,subprocess,json,zipfile,io
from pathlib import Path
from flint import arb,ctx
ctx.prec=128
parent="repos/Rogerhu12/math-research-public/actions"
def gh(x):
    return subprocess.check_output(["gh","api",parent+x])

run="48641247524"
art=json.loads(gh("/runs/"+run+"/artifacts?per_page=100"))["artifacts"]
assert len(art)==14
other="48655439366"
more=json.loads(gh("/runs/"+other+"/artifacts?per_page=100"))["artifacts"]
assert len(more)==6
keys=[];rows=[];sources=set()
for j in range(14):
    a,=[z for z in art if z["name"]=="larger-powered-closed-forms-%d-"%j+run]
    with zipfile.ZipFile(io.BytesIO(gh("/artifacts/%d/zip"%a["id"]))) as f:
        raw=f.read("powers.json");src=f.read("source.py")
    old=json.loads(raw)
    if j>1 and j%2:
        q,=[z for z in more if z["name"]=="larger-independent-energy-speeds-%d-"%j+other]
        with zipfile.ZipFile(io.BytesIO(gh("/artifacts/%d/zip"%q["id"]))) as f:
            new=f.read("powers.json");src=f.read("source.py")
        known=json.loads(new)
        assert known["coeff"]==old["coeff"] and known["entries"][0]["old"]==hashlib.sha256(raw).hexdigest()
        raw=new
    r=json.loads(raw)["entries"][-1]
    assert r["Q"]==(1792 if j<2 else (840 if j%2 else 784)) and r["i"]==j%2
    keys.append((j,hashlib.sha256(raw).hexdigest(),hashlib.sha256(src).hexdigest()))
    rows.append(r)
assert len(set(z[2] for z in keys))==2
def upper(r,t):
    return arb(r["data"][t][1])+arb("1e-10")
def lower(r,t):
    return arb(r["data"][t][0])-arb("1e-10")
def bar(x):return str(x.upper())
def out(j,d):
    a,b=rows[j+d],rows[j+1-d]
    t=a["axis"];p=a["p"]
    assert p==b["p"] and t==b["axis"]
    z=upper(a,t)*upper(b,1-t)**(p-1)
    if p>2:z*= (upper(a,2)/lower(b,2))**(p//2-1)
    s=z.root(p//2)
    e=(1-s)/(1+s)
    x=dict(axis=t,p=p,first=d,Z=bar(z),epsilon=str(e.lower()))
    print("TEST",json.dumps(x))
    return x
data=[out(j,d) for j in range(0,len(rows),2) for d in (0,1)]
raw=json.dumps(dict(data=data,keys=keys)).encode()
Path("compare.json").write_bytes(raw)
print("DIGEST","compare.json",len(raw),hashlib.sha256(raw).hexdigest())

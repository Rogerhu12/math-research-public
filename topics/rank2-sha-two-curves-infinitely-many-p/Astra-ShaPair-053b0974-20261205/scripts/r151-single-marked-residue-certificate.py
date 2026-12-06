import json, math, sys, subprocess
from pathlib import Path
from functools import lru_cache
Q=73
source=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("r136-isogeny-pencil.mjs")
node_code=r"""
const fs=require('fs');
const source=fs.readFileSync(process.argv[1],'utf8');
const stop=source.indexOf('function sylvester');
if(stop<0)throw Error('R136 constructor not found');
const [A,B]=Function(source.slice(0,stop)+'\nreturn [A,isogenyCoefficients()];')();
const red=x=>Number((x%73n+73n)%73n);
console.log(JSON.stringify([A.map(z=>red(z[0])),B.map(z=>(red(z[0])+27*red(z[1]))%73),B.map(z=>(red(z[0])-27*red(z[1])%73+73)%73)]));
"""
A,B,C=json.loads(subprocess.check_output(["node","-e",node_code,str(source)],text=True))
def trim(v):
    while v and not v[-1]: v.pop()
    return v
def add(a,b,k=1):
    return trim([((a[j] if j<len(a) else 0)+k*(b[j] if j<len(b) else 0))%Q for j in range(max(len(a),len(b)))])
def mult(a,b):
    if not a or not b: return []
    m=len(a)+len(b)-1
    # 32-bit blocks encode this product exactly before reduction.
    assert (Q-1)**2*min(len(a),len(b)) < 1<<32
    def pack(v): return int.from_bytes(b''.join(x.to_bytes(4,'little') for x in v),'little')
    c=(pack(a)*pack(b)).to_bytes(4*m,'little')
    return trim([int.from_bytes(c[k:k+4],'little')%Q for k in range(0,len(c),4)])
def sq(a): return mult(a,a)
def cube(a): return mult(sq(a),a)
def scalar(a,c): return [x*c%Q for x in a]
y4=scalar(sq([0,-1%Q,0,1]),16)
@lru_cache(None)
def psi(k):
    seeds=[[],[1],[1],[-1,0,-6,0,3],[2,0,-10,0,-10,0,2]]
    if k<5: return [x%Q for x in seeds[k]]
    m=k//2
    if k%2:
        l=mult(psi(m+2),cube(psi(m)));r=mult(psi(m-1),cube(psi(m+1)))
        if m%2: r=mult(r,y4)
        else: l=mult(l,y4)
        return add(l,r,-1)
    return mult(psi(m),add(mult(psi(m+2),sq(psi(m-1))),mult(psi(m-2),sq(psi(m+1))),-1))
def shift1(v):
    w=[]
    for c in reversed(v):
        w=mult(w,[1,1]);w=add(w,[c])
    return w
def lifts(n,polys):
    f=psi(n);assert all(x==0 for x in f[1::2])
    D=scalar(f[::2],pow(f[0],-1,Q));assert pow(n*pow(D[-1],-1,Q),4,Q)==1
    B1=shift1(D)
    v=sq(sq(B1));u=mult([1,1],sq(sq(shift1(D[::-1]))))
    powers=[[1]]
    for j in range(34): powers.append(mult(powers[-1],v))
    ans=[]
    for L in polys:
        r=[L[-1]]
        for j in range(33,-1,-1): r=add(mult(r,u),powers[34-j],L[j])
        ans.append(mult(r,B1))
    return ans
def choose(n,k):
    if k<0 or k>n: return 0
    out=1
    while n or k:
        a,b=n%Q,k%Q
        if b>a:return 0
        out=out*math.comb(a,b)%Q;n//=Q;k//=Q
    return out
Aa,Ca=lifts(5,[A,C]);Ab,Bb=lifts(11,[A,B])
F=add(mult(Ab,Ca),mult(Bb,Aa),-1)
n=(Q-1)//4;d=(137*Q-1)//2
assert len(F)==d+1 and not F[0] and F[1]!=0
coef=sum(c*((-1)**(d-j))*choose(n+d-j,n) for j,c in enumerate(F))%Q
mark=((-1)**(d+1)*coef*pow(2,-1,Q))%Q
assert mark==38
print("degree, first two node coefficients, top coefficient, marked residue, J =",d,F[:2],coef,mark,mark*pow(4*27,-1,Q)%Q)

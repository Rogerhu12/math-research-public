"""Integrate the selected full mean radial rate for the common terminal amplitude."""
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
import importlib.util,json,sys
from flint import arb
repo,work=map(lambda x:Path(x).resolve(),sys.argv[1:3])
p=repo/'topics/visible-flex-exact-nearby/notes/astra-fa7bea82-waist-four-natural-directed-context.py'
assert sha256(p.read_bytes()).hexdigest()=='67e48508c9e6fc70c30a653077f45185936b48f66451bfb6110854d02b104b9e'
sp=importlib.util.spec_from_file_location('directed_inputs',p);mod=importlib.util.module_from_spec(sp);sp.loader.exec_module(mod)
_,_,_,_,_,np,c,tc,pos,h,base,dire,off,rows,read,plan,neg=mod.load(repo,work)
assert len(neg)==3073 and neg[0][2:]==h.ROOT and neg[-1][2]==0
d=c.exact(h.DELTA)
delta=c.arb_box(arb(0,d))
X=lambda z:c.exact(F(z))
def state(obj,tag,piece,lo,hi):
    a=F(float(obj['radial_nodes'][piece]))
    assert a<=lo<=hi<=F(float(obj['radial_nodes'][piece+1]))
    dr=c.Box(c.box(lo-a).lo,c.box(hi-a).hi)
    coeff=obj['piece_coefficients'][:,piece,:]
    out=c.Box(coeff[0])
    for line in coeff[1:]:out=out*dr+c.Box(line)
    if tag=='base':out=out*c.box(h.ALPHA)
    return out+c.Box(off[tag]['lower'][piece],off[tag]['upper'][piece])
def real(z):return arb(float(z.lo)).union(arb(float(z.hi)))
def one(row,piece,lo,hi):
    native=rows[row]['intrinsic_whole_third_jets']
    K=read(native['K']);ga=read(native['gamma']);be=read(native['beta']);s=read(native['s'])
    active=h.CONTROL[0]<=lo and hi<=h.CONTROL[1]
    assert active or hi<=h.CONTROL[0] or lo>=h.CONTROL[1]
    if active:
        a=read(native['a'])
        assert a.lower()>0 and ga.lower()>0
        eb=abs(be).upper()/(2*(a.lower()*ga.lower())**2)
        ek=abs(K).upper()*(d.exp()-1)+d*eb*X(F(2400,13))*d.exp()
        K+=arb(0,ek.upper())
    q=state(base,'base',piece,lo,hi)
    z=delta*state(dire,'direction',piece,lo,hi)
    U=z[:96];V=z[97:]
    ulo=U[:32]+q[:32];vlo=V[:32]+q[33:]
    m=c.box(s)+q[32]+z[96]
    eu=(c.reduce_box(ulo*ulo,axis=0)+c.reduce_box(U[32:]*U[32:],axis=0))*.5
    ev=m*m+(c.reduce_box(vlo*vlo,axis=0)+c.reduce_box(V[32:]*V[32:],axis=0))*.5
    return -2*be*(real(eu)+K*real(ev)),real(m),ga,read(native['K1'])
total=arb(0);last=F(0)
for i,(row,piece,lo,hi) in enumerate(reversed(neg)):
    assert lo==last;last=hi
    a,m,ga,kp=one(row,piece,lo,hi)
    if i==len(neg)-1:
        assert (lo,hi)==h.ROOT
        length=arb(0).union(X(hi-lo));eta=-ga*m
        assert eta.lower()>0 and kp.lower()>0
    else:length=X(hi-lo)
    total+=length*a
ng=X(F('0.9999066893427'))
assert ng>0 and eta.upper()<3 and kp.lower()>50
inv=(2*arb.pi()).sqrt()*(eta/kp)**X(F(1,6))*total.exp()/ng
print('complete selected count',len(neg))
print('signed log integral',total)
print('root eta,Kprime',eta,kp)
print('actual leading inverse upper',inv.upper())

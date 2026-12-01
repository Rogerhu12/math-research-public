"""A new whole-negative metric weight and mean floor for leading-scalar stability."""
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
import importlib.util,sys
from flint import arb,ctx
ctx.prec=320
repo,work=map(lambda x:Path(x).resolve(),sys.argv[1:3])
p=repo/'topics/visible-flex-exact-nearby/notes/astra-fa7bea82-waist-four-natural-directed-context.py'
assert sha256(p.read_bytes()).hexdigest()=='67e48508c9e6fc70c30a653077f45185936b48f66451bfb6110854d02b104b9e'
sp=importlib.util.spec_from_file_location('leading_neighborhood_inputs',p)
mod=importlib.util.module_from_spec(sp);sp.loader.exec_module(mod)
_,_,_,_,_,np,c,tc,pos,h,base,dire,off,rows,read,plan,neg=mod.load(repo,work)
assert len(neg)==3073 and neg[0][2:]==h.ROOT and neg[-1][2]==0
X=lambda z:c.exact(F(z))
d=X(h.DELTA);delta=c.arb_box(arb(0,d))
def mean_coefficient(obj,tag,piece,lo,hi,slot):
    a=F(float(obj['radial_nodes'][piece]))
    assert a<=lo<=hi<=F(float(obj['radial_nodes'][piece+1]))
    dr=c.Box(c.box(lo-a).lo,c.box(hi-a).hi)
    coeff=obj['piece_coefficients'][:,piece,slot]
    z=c.Box(coeff[0])
    for x in coeff[1:]:z=z*dr+c.Box(x)
    if tag=='base':z=z*c.box(h.ALPHA)
    return z+c.Box(off[tag]['lower'][piece,slot],off[tag]['upper'][piece,slot])
def real(z):return arb(float(z.lo)).union(arb(float(z.hi)))
weight=arb(0);minimum=None;last=F(0)
for row,piece,lo,hi in reversed(neg):
    assert lo==last;last=hi
    native=rows[row]['intrinsic_whole_third_jets']
    K=read(native['K']);ga=read(native['gamma']);be=read(native['beta']);s=read(native['s'])
    active=h.CONTROL[0]<=lo and hi<=h.CONTROL[1]
    assert active or hi<=h.CONTROL[0] or lo>=h.CONTROL[1]
    if active:
        a=read(native['a']);assert a.lower()>0 and ga.lower()>0
        eb=abs(be).upper()/(2*(a.lower()*ga.lower())**2)
        ek=abs(K).upper()*(d.exp()-1)+d*eb*X(F(2400,13))*d.exp()
        K+=arb(0,ek.upper())
    mass=max(arb(1),abs(K).upper())
    weight+=2*X(hi-lo)*abs(be).upper()*mass
    mean=real(c.box(s)+mean_coefficient(base,'base',piece,lo,hi,32)
              +delta*mean_coefficient(dire,'direction',piece,lo,hi,96))
    assert mean.upper()<0
    floor=abs(mean).lower()
    minimum=floor if minimum is None else min(minimum,floor)
assert last==h.ROOT[1] and minimum>0
M=X(7)+19*d
epsilon=X(F(1,10**6))
relative=epsilon/minimum
log_rate=weight*(2*M*epsilon+epsilon**2)
ratio_log=X(F(13,6))*relative+log_rate
new_inverse=X(F('1.374329'))*ratio_log.exp()
assert relative<X(F(1,10000))
assert new_inverse<X(F('1.375'))
print('whole negative pieces',len(neg))
print('metric quadratic weight upper',weight.upper())
print('uniform absolute mean floor',minimum)
print('state pair ceiling',M.upper())
print('C0-pair-L2 radius',epsilon)
print('relative mean upper',relative.upper())
print('signed-rate difference absolute upper',log_rate.upper())
print('inverse scalar neighborhood upper',new_inverse.upper())

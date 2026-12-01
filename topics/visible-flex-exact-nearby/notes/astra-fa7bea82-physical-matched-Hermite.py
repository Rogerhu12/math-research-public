"""The genuine double-matched degree-12 plus Hermite trial through the whole negative root piece and 2548."""
from pathlib import Path
from fractions import Fraction as Q
from types import SimpleNamespace
from hashlib import sha256
from functools import lru_cache
from importlib.util import spec_from_file_location,module_from_spec
import gzip,inspect,json,sys
from flint import arb,acb
owner=Path(sys.argv.pop(1));receiver=Path(sys.argv.pop(1));piece=int(sys.argv.pop(1))
work=Path(sys.argv.pop(1));p293=Path(sys.argv.pop(1));pouter=Path(sys.argv.pop(1))
assert piece in (2548,2549)
def paid(path,sha):
    data=path.read_bytes();assert sha256(data).hexdigest()==sha;return data
paid(owner,'2ed2f6971c525130b19cc9f943bee9695d6f9634f00ee103fd37f00f2f45d4ad')
raw=paid(receiver,'bc2e0de6c84f1aaced5c15237ee5491bfd050b2d23f6e9d47e572d0178cc011b').decode()
br=json.loads(paid(p293,'3f3919386aac13dbb2163177046df265d32e47a48656f7356ca161005e9f6421'))
old=paid(pouter,'a1ff0140946f776ec172bcc8e4b1336f9c535d50338be4eb73a4f9efaf1a49a6')
outer=next(json.loads(x) for x in old.splitlines() if x.startswith(b'{"mode": "outer", "segment"'))
spec=spec_from_file_location('R300_original_fields',owner);F=module_from_spec(spec);spec.loader.exec_module(F)
q=F.exact;up=F.up;zero=F.zero;O=F.O;C=F.C;W=F.W;null=(zero,zero)
left,right=F.left,F.right;rootlo,roothi=map(Q,O.ROOT)
L=q(rootlo-left).union(q(roothi-left))
assert 0<L and L<q(Q(1,6000))
# Every coefficient below is an actual endpoint function, not an arbitrarily chosen point of an enclosure.
# Values/derivatives of its signed part are supplied by the exact polynomial and separate holomorphic tails.
def endpoint():
    ej=F.aa['correction']['w'];edges={}
    dmax=F.A.J.restore(F.bgjet['d']).get(which='actual')
    for j,name in enumerate(('w1a','w1b')):
        M,R,S=F.major[name];rows={}
        for r in (0,1):
            for a in range(3):
                tail=F.cauchy_tail((M,R,S-O.WIDTH),L.upper(),len(F.arr[name]),r,a)
                rows[r,a]=tail+F.delta(ej[j],r,a)
        rows[1,0]=min(rows[1,0].upper(),(q(outer['Dcut'][j])+dmax*rows[0,1]).upper())
        edges[name]=rows
    return edges
end=endpoint()
circ=inspect.getsource(F.circle).split('    def diff(')[0]
def sub(a,b):
    global circ
    assert circ.count(a)==1,a
    circ=circ.replace(a,b)
sub('def circle(a,b):','def hermite(rho):')
sub('    rho=exact(Q(O.ROOT[0])-b).union(exact(Q(O.ROOT[1])-a))\n    assert 0<rho and rho<exact(Q(1,6000))',
'''    assert rho.upper()<exact(Q(1,6000))
    def delta(v,i=0,j=0):return genuine_delta(v,i,j) if piece==2548 else arb(0)
    s=(rho/L).intersection(arb(0).union(arb(1)))
    h0=s*s*(3-2*s); h1=s*s*(s-1)
    hp0=[h0,-6*s*(1-s)/L,(6-12*s)/(L*L)]
    hp1=[L*h1,-(3*s*s-2*s),(6*s-2)/L]''')
sub("    def poly(k,r=0,p=0):return field(k,r,p,True)",
'''    @lru_cache(None)
    def poly(k,r=0,p=0):
        return field(k,r,p,True).inflate(abs(hp0[r]).upper()*end[k][0,p]+abs(hp1[r]).upper()*end[k][1,p])''')
sub('balance=[(s+f).inflate(oldjet(z))','balance=[(s+f).inflate(oldjet(z) if piece==2548 else 0)')
circ+='''
    return SimpleNamespace(g=g,bg=bg,words=words,base=base,local=local,balance=balance,
        rho=rho,phase=g['chi'].separated_mean()[1],u=actual('T').cap())
'''
ns={**vars(F),'piece':piece,'genuine_delta':F.delta,'end':end,'L':L}
exec(compile(circ,str(owner),'exec'),ns);calc=ns['hermite']
# Enclose a union of complete signed strips, with an actual common physical parameter on every subinterval.
def hull(fields):
    lo=min(z.lo for z in fields);hi=max(z.lo+len(z.p) for z in fields)
    def coeff(i):
        c=fields[0].coeff(i)
        for z in fields[1:]:
            h=z.coeff(i);c=acb(c.real.union(h.real),c.imag.union(h.imag))
        return c
    return F.Field(lo,[coeff(i) for i in range(lo,hi)],max(z.error for z in fields))
if piece==2548:
    l0=rootlo-right;l1=roothi-right;lenlo=lenhi=right-left
else:
    l0=l1=Q(0);lenlo=rootlo-right;lenhi=roothi-right
length=q(lenhi);v=calc(q(l0).union(q(l1+lenhi)))
# The completed R300 actions are not reevaluated. Only the new Hermite body is tested.
blocks=8; boxes=[]
for k in range(blocks):
    rh=q(l0+lenlo*Q(k,blocks)).union(q(l1+lenhi*Q(k+1,blocks)))
    boxes.append(calc(rh))
for key in ('local','balance'):
    vec=[hull([getattr(z,key)[i] for z in boxes]) for i in range(2)]
    setattr(v,key,vec)
del boxes
# Enclose the real-centred free profile on a local unit Airy disk before applying the original shifted receivers.
ctx=F.ctx;mode='body';g=v.g;w=v.words;circle=dict(piece=piece,region='Hermite',left=str(left),right=str(right))
ji=O.ReflectedInverse(v.base,w,circle=circle,qualify_background=lambda c,w0:c==circle and w0 is w and w0.b is v.base and w.eta>0)
adj=O.adjoint_mean.coefficient_rows(w,ji);assert ji.D>0
prims={1:q(F.p281['r1']),2:q(br['bounds']['7'][3]),3:q(br['bounds']['7'][4])}
d=length;lf=q('10.611');pre=q('.571')*q('4.394308');post=q('.571')*q('7.83')
P=O.plan_bands();T=v.g['T'].value;center,fluct=T.separated_mean()
assert center.imag.contains(0)
scalar=center.real
model=F.top/'notes/astra-fa7bea82-physical-cayley-shear.py'
raw_model=paid(model,'89742e365906e0c41d13cea19540b4f05944af85687f66b887e48ec88fbae8e6')
m={'__file__':str(model)};save_args=sys.argv[:];sys.argv[1]=str(F.p271_path)
exec(compile(raw_model[:raw_model.index(b'cuts = [97,')],str(model),'exec'),m);sys.argv[:]=save_args
def wave_pair(n,lo,hi):
    gamma=m['signed_shear'](lo) if lo==hi else arb(0,q(F.p271['bounds'][str(max(int(k) for k in F.p271['bounds'] if int(k)<=lo))][1]).upper())
    n23=n**q(Q(2,3));z=scalar*n23;u=fluct.scale(n23);rad=u.cap()
    assert rad<q('.01') and abs(z).upper()<8
    lower,upper=z.lower(),z.upper()
    samples=max(1,int((16*(upper-lower)).upper().ceil().unique_fmpz()))
    val=der=None
    for k in range(samples):
        p=(lower+(upper-lower)*k/samples).union(lower+(upper-lower)*(k+1)/samples)
        y=p.airy_ai()+gamma*p.airy_bi();yp=p.airy_ai(derivative=1)+gamma*p.airy_bi(derivative=1)
        val=y if val is None else val.union(y);der=yp if der is None else der.union(yp)
    M=2*(abs(z).upper()+1).sqrt().exp()*max(abs(val).upper(),abs(der).upper())
    order=10;cs=[val,der]
    for k in range(order):
        cs.append((z*cs[k]+(cs[k-1] if k else 0))/((k+1)*(k+2)))
    def expand(p):
        y=zero
        for k in range(order,-1,-1):y=u*y+(cs[k] if not p else (k+1)*cs[k+1])
        tail=M*rad**(order+1)/(1-rad)
        if p:tail=tail*((order+2)+rad/(1-rad))
        return y.inflate(tail)
    return expand(0),expand(1).scale(n**q(Q(-1,3)))
helper=(F.top/'notes/astra-fa7bea82-physical-free-collar-body.py').read_text()
nshelp=dict(W=W,O=O,arb=arb);exec(helper[helper.index('def scale_local('):helper.index('if __name__')],nshelp)
scale_local=nshelp['scale_local'];scale_row=nshelp['scale_row'];category=nshelp['category']
print(json.dumps(dict(piece=piece,physical_length=up(d),t=up(v.u),true_D=O.low(ji.D),radial_subintervals=blocks,
    full_local=[up(z.cap()) for z in v.local],full_transport=[up(z.cap()) for z in v.balance],
    endpoint_E=[up(end[k][0,0]) for k in end],endpoint_F=[up(end[k][1,0]) for k in end])),flush=True)
# The same authentic finite receiver consumes new fields with the independent new profile.
main=raw[raw.index('def costs(lo,hi):'):]
main=main.replace("checkpoint=work/('R300-'+mode+'-checkpoint.json.gz')","checkpoint=work/('R309-'+str(piece)+'-checkpoint.json.gz')")
main=main.replace("identity=[sha256(p.read_bytes()).hexdigest() for p in (src,Path(__file__))]","identity=[sha256(p.read_bytes()).hexdigest() for p in (owner,receiver,Path(__file__))]")
main=main.replace("print(json.dumps(dict(mode=mode,fields=","print(json.dumps(dict(piece=piece,mode=mode,fields=")
import os,math
exec(compile(main,str(receiver),'exec'),globals())

"""Complete new outside-collar part of physical cubic 2549 on the seven-axis complement."""
from pathlib import Path
from hashlib import sha256
from types import SimpleNamespace
from fractions import Fraction as Q
from flint import arb
import json,sys
top=Path(sys.argv.pop(1)).resolve()
mode=sys.argv.pop(1);assert mode in ('finite','infinite')
# The R290 small body is parameterized by exact surgical substitutions below.
# The old-source main is never run on its old physical interval.
r293=Path(sys.argv.pop(1)).read_bytes()
assert sha256(r293).hexdigest()=='3f3919386aac13dbb2163177046df265d32e47a48656f7356ca161005e9f6421'
br=json.loads(r293)
path=top/'notes/astra-fa7bea82-physical-free-collar-body.py'
ss=path.read_bytes();assert sha256(ss).hexdigest()=='fc3c22fafcb40a4374d8d0a9c6fb653fea6108b757064f8c14235267db6e39f4'
ss=ss.decode()
def change(a,b):
    global ss
    assert ss.count(a)==1,a
    ss=ss.replace(a,b)
change('length=F(O.ROOT[1])-O.CUT;d=exact(length)\nrho=arb(0).union(d)',
'''left=F(O.PIECE[0]);length=O.CUT-left;d=exact(length)
rho=exact(F(O.ROOT[0])-O.CUT).union(exact(F(O.ROOT[1])-left))
assert 0<rho and left<O.CUT and length>0
R=F(1,8192)''')
change("circle=dict(slab=0,original_sha=O.ORIGINAL,root=list(O.ROOT),cut=str(O.CUT),JCR=O.JCR)\nji=O.SameCircleJCR(base,w,circle)",
'''circle=dict(piece=2549,interval=[str(left),str(O.CUT)],root=list(O.ROOT),original=O.ORIGINAL)
def qualified(circ,words):
    return (circ==circle and left==F(2147184947341121,9007199254740992)
            and rho.upper()<exact(F(1,6000)) and words is w and w.b is base)
ji=O.ReflectedInverse(base,w,circle=circle,qualify_background=qualified)
assert ji.D.lower()>0''')
change("prims={1:r1,2:r2,3:r3}","r2=exact(br['bounds']['7'][3]);r3=exact(br['bounds']['7'][4]);prims={1:r1,2:r2,3:r3}")
change("scale=n**2*exact(R)**3;assert scale.upper()<1","scale=n**2*exact(R)**3;assert scale.upper()<33")
change("ga=arb(0,b.upper())","ga=actual_single_shear(lo) if n.lower()==n.upper() else arb(0,b.upper())")
change("radius=3*max(abs(y).upper(),abs(slope).upper())","radius=2*scale.upper().sqrt().exp()*max(abs(y).upper(),abs(slope).upper())")
# Preserve all original provenance checks while storing the signed stages and
# polynomials as reversible gzip buffers. Only an accessed LP is expanded.
change("ctx.prec,ctx.cap=256,9",'''import inspect,zlib
import fourfold_codazzi_true_characteristic_seed_admission as admission
import fourfold_codazzi_root_Laurent_Taylor_algebra as algebra
class PackedPayload(dict):
    def __setitem__(self,key,value):
        super().__setitem__(key,zlib.compress(json.dumps(value,separators=(',',':')).encode(),1))
    def __getitem__(self,key):
        return json.loads(zlib.decompress(super().__getitem__(key)))
copy=inspect.getsource(admission.admit)
assert copy.count('stages={}')==1
exec(compile(copy.replace('stages={}','stages=PackedPayload()'),admission.__file__,'exec'),
     dict(vars(admission),PackedPayload=PackedPayload),admitted:={})
admission.admit=admitted['admit']
unpack_lp=algebra.LP.restore
class PackedPolynomial:
    def __init__(self,raw):
        self.packed=zlib.compress(json.dumps(raw,separators=(',',':')).encode(),1)
    def __getattr__(self,key):
        return getattr(unpack_lp(json.loads(zlib.decompress(self.packed))),key)
algebra.LP.restore=staticmethod(PackedPolynomial)
ctx.prec,ctx.cap=256,9''')
head,main=ss.split("if __name__=='__main__':")
ns={'__file__':str(path),'__name__':'root_piece_2549_new','br':br};exec(compile(head,str(path),'exec'),ns)
F=SimpleNamespace(**ns);q=F.exact;up=F.up
# All true intermediate radii on the positive optical integral. Bounds
# ensure the same signed two-ray composition and optical width of GIB.
whole=F.C.geometry(F.arr,F.major,arb(0).union(F.rho.upper()))
X=whole['Xp'].value;Xdev=(X-F.Field.scalar(1)).cap()
T=whole['T'].value.cap();Tang=whole['y'].value.cap()
dev=Xdev+T.sqrt()*Tang
assert dev<q(Q(1,80)) and ((1+Xdev)/(1-Xdev)).log()*q(Q(2,3))<q(Q(1,50))
N=F.K.N;n=arb(N);ratio=max(arb(1),(128*(T+n**q(Q(-2,3))).sqrt()).upper())
z=arb(4*2**20)**q(Q(2,3))*T
# Rigorous real Airy row maxima on [0,z], divided in boxes for sharpness.
a,ap,b,bp=[arb(0)]*4
for i in range(128):
    az=(-(z*i/128)).union(-(z*(i+1)/128))
    a=max(a,abs(az.airy_ai()).upper());ap=max(ap,abs(az.airy_ai(derivative=1)).upper())
    b=max(b,abs(az.airy_bi()).upper());bp=max(bp,abs(az.airy_bi(derivative=1)).upper())
a=(a+q('.032955845')*b)*F.na.cap();b=(ap+q('.032955845')*bp)*F.nb.cap()
# R293 controls both fractional moments on the unretained original axes.
g1=q(1)/32;G=q('1.275676');Gtail=q('.000009199229')
other=[230,361,441,321,983,652,1023,732,1645,1936]
model=top/'notes/astra-fa7bea82-physical-cayley-shear.py'
src=model.read_bytes();assert sha256(src).hexdigest()=='89742e365906e0c41d13cea19540b4f05944af85687f66b887e48ec88fbae8e6'
mo={'__file__':str(model)}
original_args=sys.argv[:];sys.argv[1]=original_args[2]
exec(compile(src[:src.index(b'cuts = [97,')],str(model),'exec'),mo)
sys.argv[:]=original_args
ns['actual_single_shear']=mo['signed_shear']
assert set(other)==set(br['signed_original_axis_order'][7:])
gs={}
for j in other:
    nn=arb(4*j);t=mo['nu']/nn
    sn,cs=(mo['pi']*mo['rho']*j+t.atan()-mo['pi']/4).sin_cos()
    gs[j]=1/(nn*(1+t*t).sqrt()*abs(sn+mo['signed_shear'](j)*cs))
def moment(t):
    t=q(t)
    terms=[g1/arb(388)**t,G**(1-t)*Gtail**t]+[v/arb(4*j)**t for j,v in gs.items()]
    H=q('.9749')**q(Q(-3,2))+q('.162')/(388*q('.9749')**q(Q(5,2)))
    return q('1.013')**(1-t)*H**t*max(y.upper() for y in terms)
diag=F.d*F.pre*F.lf*(a*moment(Q(1,2))+b*moment(Q(5,6))
    +(a/arb(388).sqrt()+b/arb(388)**q(Q(5,6)))*q(br['full_primitive_difference']))
print(json.dumps(dict(segment=str(F.length),true_D_lower=F.O.low(F.ji.D),matrix_phase_slope_deviation=up(dev),
    Tu=up(T),airyz=up(z),profile_ratio=up(ratio),diagonal7=up(diag))),flush=True)
if mode=='finite':
    # Same complete radii now received on the new location with the genuine
    # new material jets, cutoff, pure free terminal radius, and restricted chart.
    import gzip,os
    from math import isfinite
    checkpoint=Path(sys.argv[1]).parent.parent/'physical-input/R297-finite-checkpoint.json.gz'
    signature=sha256(Path(__file__).read_bytes()).hexdigest()
    def pack(x):
        if isinstance(x,dict):return {k:pack(v) for k,v in x.items()}
        if isinstance(x,(list,tuple)):return [pack(v) for v in x]
        value=F.up(x);assert isfinite(value) and value>=0
        return value
    def unpack(x):
        if isinstance(x,dict):return {k:unpack(v) for k,v in x.items()}
        if isinstance(x,list):return [unpack(v) for v in x]
        return F.exact(x)
    start=0;previous=None
    if checkpoint.is_file():
        prior=json.loads(gzip.decompress(checkpoint.read_bytes()))
        assert prior['signature']==signature
        start=prior['completed'];previous=prior['groups']
    def save(groups,at):
        payload={'signature':signature,'completed':at,'groups':[[p,k,pack(v)] for (p,k),v in groups.items()]}
        temp=checkpoint.with_suffix('.tmp');temp.write_bytes(gzip.compress(json.dumps(payload,separators=(',',':')).encode(),1))
        os.replace(temp,checkpoint)
    main=main.replace("for i,(lo,hi) in enumerate(bands):","if previous is not None:groups={(p,k):unpack(v) for p,k,v in previous}\n    for i,(lo,hi) in enumerate(bands):\n        if i<start:continue")
    main=main.replace("if i%10==0:print","save(groups,i+1)\n        if i%10==0:print")
    ns.update(previous=previous,unpack=unpack,start=start,save=save)
    exec(compile("if True:"+main,str(path),'exec'),ns)
else:
    p=top/'notes/astra-fa7bea82-physical-free-collar-infinite.py';raw=p.read_bytes()
    assert sha256(raw).hexdigest()=='14ec21d96983c184fa4d3f60e5cc6133d0a4a7acdd027846caf1110bdc06e311'
    tr=raw.decode().split('from flint import arb,acb\n')[1]
    assert tr.count('rec=K.slab_bound(F.w,F.ji,parts)')==tr.count('local=profile*ps*')==1
    tr=tr.replace('rec=K.slab_bound(F.w,F.ji,parts)','rec=K.slab_bound(F.w,F.ji,{k:v*ratio for k,v in parts.items()})')
    tr=tr.replace('local=profile*ps*','local=ratio*profile*ps*')
    ns.update(F=F,ratio=ratio,source=Path(__file__),sha256=sha256)
    exec(compile('from flint import arb,acb\n'+tr,str(p),'exec'),ns)


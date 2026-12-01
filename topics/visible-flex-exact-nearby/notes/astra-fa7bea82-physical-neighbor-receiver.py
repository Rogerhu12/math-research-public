"""Receive the two true cut traces, complete finite residuals, and unmodified infinite trial on cubic 2548."""
from importlib.util import spec_from_file_location,module_from_spec
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import gzip,json,os,sys
from flint import arb,acb
src=Path(sys.argv.pop(1));mode=sys.argv.pop(1);work=Path(sys.argv.pop(1))
r293=Path(sys.argv.pop(1)).read_bytes();assert sha256(r293).hexdigest()=='3f3919386aac13dbb2163177046df265d32e47a48656f7356ca161005e9f6421'
br=json.loads(r293);assert mode in ('body','inner','outer','infinite')
spec=spec_from_file_location('new_polynomial',src);F=module_from_spec(spec);spec.loader.exec_module(F)
q=F.exact;up=F.up;W=F.W;O=F.O;C=F.C;zero=F.zero;null=(zero,zero)
a,b={'inner':(F.right,F.right),'outer':(F.left,F.left)}.get(mode,(F.left,F.right))
v=F.circle(a,b);w=v.words;circle=dict(piece=2548,left=str(a),right=str(b),original=O.ORIGINAL)
ji=O.ReflectedInverse(v.base,w,circle=circle,qualify_background=lambda c,w0:c==circle and w0 is w and w0.b is v.base and w.eta>0)
adj=O.adjoint_mean.coefficient_rows(w,ji);assert ji.D>0
lf=q('10.611');pre=q('.571')*q('4.394308');post=q('.571')*q('7.83')
prims={1:q(F.p281['r1']),2:q(br['bounds']['7'][3]),3:q(br['bounds']['7'][4])}
h=F.left;u=v.u;T=v.g['T'].value;y=v.g['y'].value;x=v.g['Xp'].value
dx=(x-1).cap();assert dx+u.sqrt()*y.cap()<q(Q(1,80)) and ((1+dx)/(1-dx)).log()*q(Q(2,3))<q(Q(1,50))
d=q(F.right-F.left) if mode in ('body','infinite') else arb(1)
if mode=='outer':
    # H_D^-1 and the regular first-order identity for the difference of the true w1 and p.
    # All complete actual V=D H_D+kappa H_phi-T0 H_D upper rows use the authenticated paired data.
    data=F.aa['phase'];co=F.aa['forcing']['operator'];bj=F.bgjet
    def j(x):return F.A.J.restore(x)
    X,Y,Qf,Tf=[j(data[k]) for k in ('x','y','Q','T')]
    D0=j(co['d']);t0=j(co['T0']);kap=j(bj['K'])*j(bj['eta'])*j(bj['eta'])
    H=[[X,Y*Tf],[Y,X]];di=Qf*Tf*Y;off=Qf*X;HD=[[di,off*Tf],[off,di]]
    A0=[z.cap() for z in v.balance];z=[v.cut[k].value.cap() for k in ('w1a','w1b')]
    zp=[v.cut[k].derivative.cap() for k in ('w1a','w1b')]
    for i in range(2):
        for l in range(2):
            hd=HD[i][l];matrix=hd.deriv(1)+D0*hd.deriv(0,1)+kap*H[i][l].deriv(0,1)+t0*hd
            A0[i]+=matrix.get(which='actual')*z[l]
    qx,qy,qq=map(lambda t:t.get(which='actual'),(X,Y,Qf))
    mu=arb(F.aa['forcing']['mu_gap_actual']['ball']).lower();amin=arb(data['A_gap_actual']['ball']).lower()
    tlower=(v.rho.lower()*amin**q(Q(2,3))).lower()
    assert mu>0 and tlower>0
    vals=[qq/(2*mu)*(qy*A0[0]+qx*A0[1])+qq*u*zp[1],
          qq/(2*mu)*(qx*A0[0]/tlower+qy*A0[1])+qq*zp[0]]
    for k,s in zip(('w1a','w1b'),vals):v.cut['D'][k]=zero.inflate(min(s.upper(),v.cut['D'][k].cap()))
print(json.dumps(dict(mode=mode,segment=[str(a),str(b)],true_D=O.low(ji.D),u=up(u),slope=up(dx+u.sqrt()*y.cap()),
    Dcut=[up(v.cut['D'][k].cap()) for k in ('w1a','w1b')])),flush=True)
if mode=='infinite':
    nv=F.stage('complete-adjacent-piece-amplitude-and-Nraw','d001c65ba6ae5b2a21ca4f5116bffa414debb227f0e989e1725448d269c47014')
    budget=next(b for b in nv['budgets'] if Q(b['exact_output_phi_width'])==O.WIDTH)
    nr=budget['complete_Nraw_derivative_budgets']['strip_sup']
    p=F.top/'notes/astra-fa7bea82-physical-free-collar-infinite.py';code=p.read_bytes()
    assert sha256(code).hexdigest()=='14ec21d96983c184fa4d3f60e5cc6133d0a4a7acdd027846caf1110bdc06e311'
    body=code.decode().split('from flint import arb,acb\n')[1]
    assert body.count('rec=K.slab_bound(F.w,F.ji,parts)')==body.count('local=profile*ps*')==1
    body=body.replace('rec=K.slab_bound(F.w,F.ji,parts)','rec=K.slab_bound(F.w,F.ji,{k:y*ratio for k,y in parts.items()})').replace('local=profile*ps*','local=ratio*profile*ps*')
    from types import SimpleNamespace
    inf=SimpleNamespace(**{k:getattr(F,k) for k in ('up','exact','K','C','O')})
    inf.g=v.trueg;inf.bg=v.bg;inf.w=w;inf.ji=ji;inf.adj=adj;inf.na,inf.nb=[zero.inflate(arb(nr[k]['0']['ball']).upper()) for k in ('a','b')]
    inf.null=null;inf.lf=lf;inf.pre=pre;inf.post=post;inf.r1=prims[1];inf.d=d
    ratio=max(arb(1),(128*(u+arb(F.K.N)**q(Q(-2,3))).sqrt()).upper())
    print('weighted_infinite_profile_ratio',up(ratio),flush=True)
    exec(compile('from flint import arb,acb\n'+body,str(p),'exec'),dict(F=inf,ratio=ratio,source=src,sha256=sha256,json=json))
    sys.exit(0)
raw=(F.top/'notes/astra-fa7bea82-physical-free-collar-body.py').read_text()
helpers=raw[raw.index('def scale_local('):raw.index('if __name__')]
namespace=dict(W=W,O=O,arb=arb);exec(helpers,namespace)
scale_local=namespace['scale_local'];scale_row=namespace['scale_row'];category=namespace['category']
profile_src=F.top/'notes/astra-fa7bea82-physical-cayley-shear.py';cs=profile_src.read_bytes()
assert sha256(cs).hexdigest()=='89742e365906e0c41d13cea19540b4f05944af85687f66b887e48ec88fbae8e6'
m={"__file__":str(profile_src)};old=sys.argv[:];sys.argv[1]=str(F.p271_path)
exec(compile(cs[:cs.index(b'cuts = [97,')],str(profile_src),'exec'),m);sys.argv[:]=old
R=q(Q(1,2048));t=T.scale(1/R);P=O.plan_bands()
def wave_pair(n,lo,hi):
    limit=n**2*R**3;assert limit.upper()<2049
    gamma=m['signed_shear'](lo) if lo==hi else arb(0,q(F.p271['bounds'][str(max(int(k) for k in F.p271['bounds'] if int(k)<=lo))][1]).upper())
    az=arb(0).airy_ai()+gamma*arb(0).airy_bi()
    ap=(arb(0).airy_ai(derivative=1)+gamma*arb(0).airy_bi(derivative=1))*n**q(Q(2,3))*R
    co=[az,ap,arb(0)]
    for i in range(3,256):co.append(limit*co[i-3]/(i*(i-1)))
    radius=2*limit.upper().sqrt().exp()*max(abs(az).upper(),abs(ap).upper())
    return F.angular_taylor(t,co,radius,order=9),F.angular_taylor(t,co,radius,1,order=9).scale(1/(R*n))
def costs(lo,hi):
    n=arb(4*lo).union(arb(4*hi));height,der=wave_pair(n,lo,hi)
    words,invs=zip(*(O.bind_coefficients(w,ji,lo,hi,sg) for sg in (1,-1)))
    inrows=[];local=[];c1=[];c2=[];g=v.g if mode=='body' else v.cut
    for ix,sg in enumerate((1,-1)):
        wt=v.phase.scale(acb(0,sg)*n).exponential();aa=wt*height;bb=wt*der
        amps=C.amplitudes(g,n,1/n**2,sg,v.bg['v'],v.bg['v_phi'],v.bg['eta'],null,null)
        row={k:F.Column(x*aa+y*bb) for k,(x,y) in amps.items()};row['local']=F.Column(zero,mean_zero=True)
        if mode=='body':
            local.append((v.local[0].scale(sg)+v.balance[0].scale(n))*aa+(v.local[1]+v.balance[1].scale(sg*n))*bb)
            inrows.append([row,row])
        else:
            word=words[ix];data=word.known_rhs(**row)
            c1.append([word.b.add(data['h'],invs[ix]._signed_formula(data['e']))]);c2.append([data['f']])
    if mode=='body':
        f,means=O.paired_sources(inrows,words,invs,adj,0)
        nf=O.receiver.band([[x] for x in f],lo,hi,Q(2,3));me=O.receiver.scalar_band([[x] for x in means],lo,hi)
        caps=[[abs(v0.coeff(h)).upper() for h in range(-128,129)] for v0 in local]
        err=max(s.error for s in local)
        return [W.band({True:(caps,err)},lo,hi,True),nf,me]
    return [O.receiver.band(c1,lo,hi,Q(2,3)),O.receiver.band(c2,lo,hi,Q(1))]
def empty():return [W.zero(),O.receiver.zero(),arb(0)] if mode=='body' else [O.receiver.zero(),O.receiver.zero()]
def combine(z,fee,fac):
    if mode=='body':
        z[0]=W.merge(z[0],scale_local(fee[0],fac));z[1]=O.receiver.merge(z[1],scale_row(fee[1],fac));z[2]+=fee[2]*fac**2
    else:
        for i in range(2):z[i]=O.receiver.merge(z[i],scale_row(fee[i],fac))
def melt(z):
    if mode=='body':return [W.full_cost(z[0])*pre,O.receiver.full_cost(z[1])*post,z[2].sqrt()*post]
    return [O.receiver.full_cost(a)*post for a in z]
import math
def ser(z):
    if isinstance(z,dict):return {k:ser(x) for k,x in z.items()}
    if isinstance(z,(tuple,list)):return [ser(x) for x in z]
    val=up(z);assert math.isfinite(val) and val>=0
    return val
def restore(z):
    if isinstance(z,dict):return {k:restore(x) for k,x in z.items()}
    if isinstance(z,list):return [restore(x) for x in z]
    return q(z)
checkpoint=work/('R300-'+mode+'-checkpoint.json.gz')
identity=[sha256(p.read_bytes()).hexdigest() for p in (src,Path(__file__))]
groups={(p,k):empty() for p in prims for k in range(3)};start=0
if checkpoint.is_file():
    old=json.loads(gzip.decompress(checkpoint.read_bytes()));assert old['identity']==identity
    groups={(p,k):restore(z) for p,k,z in old['values']};start=old['next']
for i,(lo,hi) in enumerate(P):
    if i<start:continue
    k=category(lo);assert k==category(hi)
    fee=costs(lo,hi)
    for p in prims:
        fac=arb(4*(lo if p==1 else hi))**q(Q(p)-Q(4,3));combine(groups[p,k],fee,fac)
    blob=json.dumps(dict(identity=identity,next=i+1,values=[[p,k,ser(z)] for (p,k),z in groups.items()]),separators=(',',':'))
    tmp=checkpoint.with_suffix('.tmp');tmp.write_bytes(gzip.compress(blob.encode(),1));os.replace(tmp,checkpoint)
    if i%10==0:print('band',i,lo,hi,flush=True)
size=len(empty());total=[arb(0)]*size;pieces=[]
for k in range(3):
    full={p:[z*d*lf*prims[p] for z in melt(groups[p,k])] for p in prims}
    best=[min(full[p][i].upper() for p in prims) for i in range(size)]
    total=[x+y for x,y in zip(total,best)];pieces.append([up(v0) for v0 in best])
print(json.dumps(dict(mode=mode,fields=['preJ','postJ','mean'] if mode=='body' else ['first','second'],windows=pieces,
    normalized=[up(xx) for xx in total],total=up(sum(total,arb(0))),identities=identity)),flush=True)

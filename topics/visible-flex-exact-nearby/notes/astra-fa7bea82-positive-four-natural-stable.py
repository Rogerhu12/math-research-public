"""True four natural-to-high physical stable columns and the two full tail bounds."""
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
import json,sys
from flint import arb,acb

here=Path(__file__).resolve()
owner=here.with_name('astra-fa7bea82-physical-root-head.py')
src=owner.read_bytes();assert sha256(src).hexdigest()=='df225857b9faf0d3ec99d8df17e978ec3107f1f0962867979af3fc1c7446e79e'
receipt,dest=map(Path,sys.argv[1:]);both=receipt.read_bytes()
assert sha256(both).hexdigest()=='6e9fb6ddad23c4f8bb86bacdad8fa15269dd4ce3b40cf3fc541886a2c6fea45a'
sign=json.loads(both)['signed']
print('admitting original 112 true root sources',flush=True)
intro=src.split(b'signed_columns={}')[0]
# The optional external original-byte mirror stores only immutable commit/path
# blobs and the inherited receiver authenticates every one before use.
import os,subprocess
cache_arg=os.environ.get('R288_ORIGINAL_CACHE')
if cache_arg:
    anchor=b'c,arr,major,bounds,old,ids=O.original_inputs'
    a0,a1=intro.split(anchor)
    exec(compile(a0,str(owner),'exec'))
    cache=Path(cache_arg);cache.mkdir(parents=True,exist_ok=True)
    def original_bytes(options):
        def read(commit,path):
            key=sha256((commit+':'+path).encode()).hexdigest();f=cache/key
            if f.exists():return f.read_bytes()
            print('source',commit,path,flush=True)
            value=subprocess.check_output(['git','show',commit+':'+path],cwd=options.repo)
            f.write_bytes(value)
            return value
        c0,ar,mj,_,_,oo,ids0=O.receive(read)
        assert len(ids0)==112 and sha256(O.canonical(ids0)).hexdigest()==O.ORIGINAL
        return c0,ar,mj,O.original_majorants(read,ids0),oo,ids0
    O.original_inputs=original_bytes
    exec(compile(anchor+a1,str(owner),'exec'))
else:
    exec(compile(intro,str(owner),'exec'))
print('admitted 112 and true root scalar inverse',flush=True)
def box(x):
    return [str(F(int((x.lower()*2**88).floor().unique_fmpz()),2**88)),
            str(F(int((x.upper()*2**88).ceil().unique_fmpz()),2**88))]
ret={}
for j in range(97,101):
    n=arb(4*j);lo,hi=sign[str(j)][0][0]
    beta=exact(F(lo)).union(exact(F(hi)))
    Y,Yt=Ai+beta*Bi,Aip+beta*Bip
    aa,he,ni=n**exact(F(-2,3))*Y,n**-2*Yt,1/n
    w,J=O.bind_coefficients(w0,j0,j,j,1);b=w.b
    reduced=b.P(Column(ga.scale(he)))
    source=b.P(Column(da.scale(aa)+a1.scale(aa*ni)+dg.scale(he)-ga.scale(cc*v0*aa*ni**2)))
    source=b.add(source,b.scale(-1,b.T(nb0,Column(Field.scalar(aa)))),b.scale(-1,w.Bop(reduced)))
    pure=(cc*Yt+(ra0-ob0)*aa)*ni/acb(0,w.eta)
    source=b.add(source,b.scale(-1,w.L(Column(Field.scalar(pure)))))
    col=J._signed_formula(source)
    mscale=n**exact(F(11,6));stored=[];ust=[];vst=[];weak_tail=arb(0);tails={k:arb(0) for k in (128,192,256,512)}
    Vmax=768;val=arr['w1b'][0];assert val.lo+j>=-Vmax and val.lo+len(val.c)-1+j<=Vmax
    assert all(x.lo>=-128 and x.lo+len(x.p)-1<=128 for x in (col.oscillatory,col.physical))
    def ev(l):
        i=l-j-val.lo
        g=(val.c[i] if 0<=i<len(val.c) else 0)+(v0 if l==j else 0)
        return mscale*((aa if l==j else 0)+he*g)
    def od(l):
        return mscale*(as_ball(col,j,l)+(pure if l==j else 0))
    for l in range(97,Vmax+1):
        m=arb(4*l)
        u=-(od(l)-od(-l)).imag;vrow=(ev(l)+ev(-l)).real
        t=vrow-m**exact(F(1,3))*u
        if l<=192:
            stored.append(box(t));ust.append(box(u));vst.append(box(vrow))
        else:
            weak_tail+=(1+m**2)**exact(F(-2,3))*abs(u).upper()**2+abs(vrow).upper()**2/(1+m**2)
        for k in tails:
            if l>k:tails[k]+=m**exact(F(-1,3))*abs(t).upper()**2
    # Beyond 768 no represented field and no even term remains. The two true
    # branch remainders of the odd input are paid before their physical weight.
    ee=2*mscale*(col.oscillatory.error*(arb(j)/128).exp()+col.physical.error)
    start=Vmax+1
    # Squared stable contributes m^(1/3)|u|^2; its successive ratio is bounded.
    ratio=(arb(start+1)/start)**exact(F(1,3))*(-arb(1)/64).exp()
    rest=ee**2*(4*arb(start))**exact(F(1,3))*(-arb(start)/64).exp()/(1-ratio)
    tails={k:box((v+rest).upper().sqrt())[1] for k,v in tails.items()}
    weak_tail+=(4*arb(start))**exact(F(-4,3))*ee**2*(-arb(start)/64).exp()/(1-(-arb(1)/64).exp())
    ret[str(j)]={'t97_192':stored,'u97_192':ust,'v97_192':vst,'weak_hG_above192':box(weak_tail.upper().sqrt())[1],
                 'tail_T_above':tails,'odd_strip':box(ee)[1]}
    print(j,'t_j',stored[j-97], 'T tails', {k:float(F(x)) for k,x in tails.items()},flush=True)
payload=(json.dumps(ret,sort_keys=True,separators=(',',':'))+'\n').encode()
dest.write_bytes(payload);print(len(payload),sha256(payload).hexdigest(),flush=True)

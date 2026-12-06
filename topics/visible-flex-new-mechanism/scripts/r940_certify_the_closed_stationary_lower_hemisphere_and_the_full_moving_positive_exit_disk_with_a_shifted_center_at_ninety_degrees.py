"""All lower hemisphere offsets, rigid-motion marks and cross diameters from the certified disk data."""
from pathlib import Path
import json,sys
import numpy as np
from flint import arb
from iv import I,q,ar,sz,norm,PAIRS,up,down
L,H,S,SHIFT=map(q,[2.72,6.08,1.55,.62])
def stored_axis(path):
    h=json.loads(Path(path).read_text());l0=q(2.5198036025709607);h0=q(4.6029509614521595)
    def it(a):return I(a[0],a[1])
    def xyz(a,n):return L*(it(a[n])-(h0 if n==2 else 0))*(I(down(1/l0.h),up(1/l0.l)))+(H if n==2 else 0)
    a,b=h['initial_high_xyz'],h['initial_low_xyz']
    x,y=xyz(a,0),xyz(b,1);hi,lo=xyz(a,2),xyz(b,2)
    d=q(.45);A=hi-lo
    # The vertical ranges use the two opposite weak marks and the true bottom pole, or four upper marks.
    side=A+(1-d)*(lo+S)
    unit=2*A
    four=A*(1+d)+(1-d.sq()).sqrt()*x.min(y)
    assert y.l>SHIFT.h and (lo+S).l>0
    return float(side.min(unit).min(four).l)/2
def run(path,axis,out):
    lower=np.full(6,np.inf)
    centers=[4.6,4.9,5.2,5.5,5.8,6.1,6.4]
    diam_upper=np.zeros(len(centers));cross_d=0.;d0=np.full(4,-np.inf);d1=np.full(4,-np.inf)
    rtests=[.975,.980,.982,.985]
    with np.load(path) as data:
        scale=int(data['support_scale']);ii=data['polar_index'];n=int(data['angular_quadrant_count'])
        count=int(data['cut_count'][1]);V=data['scaled_local_xyz_n'][:,:count];E=data['scaled_radius_errors'][:,:count]
        pr=sz(data['price_radius'][:count],scale);half=ar(arb.pi()/(4*n))*pr
    ex=L*(sz(E[:,:,0],scale)+half);en=sz(E[:,:,1],scale)+q(2.415662)*half
    ph=[(arb(int(j))+arb(1)/2)*arb.pi()/(2*n) for j in ii]
    co=I(np.array([ar(x.cos()).l for x in ph])[:,None],np.array([ar(x.cos()).h for x in ph])[:,None])
    si=I(np.array([ar(x.sin()).l for x in ph])[:,None],np.array([ar(x.sin()).h for x in ph])[:,None])
    a,b,z,na,nb,nz=[sz(V[:,:,j],scale) for j in range(6)]
    X=[L*(co*a-si*b),L*(si*a+co*b),H-L*z];N=[-(co*na-si*nb),-(si*na+co*nb),nz]
    for i,j,m in PAIRS:
        lower[PAIRS.index((i,j,m))]=float(np.min((X[2]+i*nz-ex-abs(i)*en-m).l))
    for r in [1.]+rtests:
        R=q(r);err=ex+R*en
        x,y,z=[xx-R*nn for xx,nn in zip(X,N)]
        assert np.min((z-err).l)>0
        # The initial far direction from the upper center lies strictly on the lower hemisphere.
        initial=norm(x,y.abs()+SHIFT,z)+S+R
        terminal=norm(x.abs()+SHIFT,y,z)+S+R
        if r==1.:
            cross_d=float(np.max((initial+err).h))
            for j,zc in enumerate(centers):
                diam_upper[j]=float(np.max((2*(norm(x,y,z-q(zc))+err+1)).h))
        else:
            j=rtests.index(r)
            d0[j]=float(np.max((initial-err).l))
            d1[j]=float(np.max((terminal-err).l))
    out=Path(out);out.mkdir(exist_ok=True,parents=True)
    rec=dict(slab=int(ii[0]),boxes=int(len(ii)*count),lower_signed=lower.tolist(),
        upper_self=diam_upper.tolist(),candidate_axis_z=centers,upper_lower=cross_d,lower_self=float((2*S).h),
        radius_tests=rtests,initial_lower=d0.tolist(),terminal_lower=d1.tolist(),marked_lower=stored_axis(axis))
    (out/'whole-hemisphere.json').write_text(json.dumps(rec,separators=(',',':')))
    print('WHOLE_HEMISPHERE',json.dumps(rec,separators=(',',':')),flush=True)
if __name__=='__main__':run(*sys.argv[1:])

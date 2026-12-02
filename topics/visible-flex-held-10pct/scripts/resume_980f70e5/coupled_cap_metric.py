"""Bound all three perturbed Cartesian cap Gram components on the original physical metric."""
import argparse
from fractions import Fraction as F
import json
import math
from pathlib import Path

import numpy as np
import tensor_interval_geometry as I
from affine_macro_cartan import field_data
from affine_macro_polynomials import atoms, background, scalar_range
from annulus_lobatto import fl
from cartesian_band_domain import sha, read

def maximum(a): return np.maximum(abs(a[0]), abs(a[1]))
def take(a,k): return a[0][k],a[1][k]
def exacti(x):return I.dn(float(x)),I.up(float(x))

def subdivide(B, levels):
    for _ in range(levels):
        pieces=I.split_all(B)
        n=B[0].shape[2]
        B=tuple(np.stack([v[:,:,:n],v[:,:,n:]],axis=3).reshape(*v.shape[:2],2*n) for v in pieces)
    return np.min(B[0],axis=0),np.max(B[1],axis=0)

def field(a,b):
    # Enclose the real dot products by a midpoint-radius BLAS product.
    n=a[0].shape[0];gamma=8*n*2**-53
    def middle(x):
        mid=(x[0]+x[1])/2
        return mid,I.up(np.maximum(I.up(mid-x[0]),I.up(x[1]-mid)))
    am,ar=middle(a);bm,br=middle(b)
    p=lambda x,y:I.up((x.T@y)/(1-gamma)+n*np.nextafter(0.,1.))
    base=am.T@bm
    rad=I.up(p(abs(am),br)+p(ar,abs(bm)))
    rad=I.up(rad+p(ar,br));rad=I.up(rad+I.up(gamma*p(abs(am),abs(bm))+n*np.nextafter(0.,1.)))
    return I.dn(base-rad),I.up(base+rad)

def irvec(values):return tuple(np.array(z)[:,None] for z in zip(*values))

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ('trial','field','geometry','cap-directory','out'):
        ap.add_argument('--'+key,type=Path,required=True)
    ap.add_argument('--quarter',type=int,default=768);ap.add_argument('--levels',type=int,default=2)
    a=ap.parse_args();rec=read(a.trial.with_suffix('.json'));cap=read(a.cap_directory/'cap.json')
    assert sha(a.trial)==rec['arrays'] and rec['base_cap']==sha(a.cap_directory/'cap.json') and rec['base_field']==sha(a.field)==cap['field'] and cap['geometry']==sha(a.geometry)
    for name,key in [('curvature','curvature'),('cartan','cartan'),('repaired-first-span','splice')]:
        assert sha(a.cap_directory/(name+'.json'))==cap[key]
    curv=read(a.cap_directory/'curvature.json');cart=read(a.cap_directory/'cartan.json');splice=read(a.cap_directory/'repaired-first-span.json')
    z,_,controls,allr,jets,means,hsha=field_data(a.field,a.geometry)
    assert curv['physical_radius_height_jets_sha256']==cart['physical_radius_height_jets_sha256']==hsha
    with np.load(a.trial) as t:
        cr=t['cap_r'];C=t['cap_jets'];odd=t['cap_odd'];even=t['cap_even'];assert not np.any(C[:,:,0])
    idx=int(np.searchsorted(allr,cr[0]));assert np.array_equal(cr,allr[idx:]) and cr[0]>=1e-5
    levels=a.levels;nt=a.quarter;nr=(len(cr)-1)*2**levels
    if nt<8 or levels<0:raise ValueError('Invalid subdivision')
    cut=[]
    for lo,hi in zip(cr,cr[1:]):
        left,right=F(lo),F(hi)
        cut.extend(left+(right-left)*j/2**levels for j in range(2**levels))
    cut.append(F(cr[-1]))
    radius=irvec([(exacti(x)[0],exacti(y)[1]) for x,y in zip(cut,cut[1:])])
    radial=[]
    for x,y in zip(cut,cut[1:]):
        vals=[scalar_range(background(l,u,fl.K,F(cr[-1]),controls)[0]) for l,u in atoms(x,y)]
        radial.append((exacti(min(v[0] for v in vals))[0],exacti(max(v[1] for v in vals))[1]))
    w=irvec(radial);E=I.add(I.exact(1.),I.square(w));se=I.sqrt(E)
    # Each fixed Fourier coefficient is a true quintic with shared endpoint jets.
    H=np.stack([np.asarray(v[idx:]).T for v in jets])
    G0=subdivide(I.hermite_bernstein(cr,H,0),levels);G1=subdivide(I.hermite_bernstein(cr,H,1),levels)
    y,m=means[0][idx:],means[1][idx:];h=I.sub(I.exact(cr[1:]),I.exact(cr[:-1]))
    coeff=I.stack([I.exact(y[:-1]),I.add(I.exact(y[:-1]),I.div(I.mul(h,I.exact(m[:-1])),I.exact(3.))),
                  I.sub(I.exact(y[1:]),I.div(I.mul(h,I.exact(m[1:])),I.exact(3.))),I.exact(y[1:])])
    me=subdivide(tuple(v[:,None,:] for v in coeff),levels)
    me=tuple(v.T for v in me)
    D0=subdivide(I.hermite_bernstein(cr,C,0),levels);D1=subdivide(I.hermite_bernstein(cr,C,1),levels)
    m=len(odd);freq=sorted(set(odd.tolist()+even.tolist()+[1]));co,si=I.trig_intervals(freq,nt)
    indices={f:j for j,f in enumerate(freq)}
    tables=(co,si);best=-1.;bestpos=None;maxrows=np.zeros(3)
    for start in range(0,nt,96):
        co,si=[tuple(v[:,start:start+96] for v in table) for table in tables]
        def trig(table,fr):return take(table,[indices[v] for v in fr])
        c,s=trig(co,[1]),trig(si,[1])
        fr=2*np.arange(1,H.shape[1]+1)
        p=I.add(I.add(w,me),field(G1,trig(co,fr)))
        qr=I.div(field(G0,I.scale(trig(si,fr),-fr[:,None])),radius)
        A=I.sqrt(I.sub(E,I.square(p)))
        B=I.neg(I.div(I.mul(p,qr),A))
        D=I.sub(I.sub(I.exact(1.),I.div(I.square(p),E)),I.square(qr))
        V=I.div(I.sqrt(I.mul(E,D)),A)
        # Radial phase from the matched deep restart, followed by |omega_r| <= c*r.
        # Curvature's H is the Euclidean polar Hessian and therefore bounds |f_rr|.
        bound_Q=F(curv['ftheta_over_r2']);W=F(cart['max_abs_background_slope']);Dfloor=F(cart['lower_D'])
        phase0=F(splice['outer_common_frame']['phi_W2'])
        rate=[]
        for Hmax,Wp in zip(curv['micro_and_regular_hessian'],curv['max_abs_wprime']):
            pmax=W+F(curv['fr_correction_over_r'])*F(cr[-1])
            rate.append(bound_Q*(1+W*W/2)*(F(Hmax)+pmax*W*F(Wp))/Dfloor**3)
        # The first true macro knot is the first r >= fl.RO. All deeper intervals use the micro rate.
        micro=F(cr[0])
        phase=irvec([(-exacti(phase0+rate[0]*micro**2/2+rate[1]*r**2/2)[1],
                       exacti(phase0+rate[0]*micro**2/2+rate[1]*r**2/2)[1]) for r in cut[1:]])
        mag=maximum(phase);cp=(I.dn(1-I.up(mag**2/2)),np.ones_like(mag));sp=phase
        # In the radial rotating basis e_(theta+phase), the true angular projection
        # differs from (B,V) by the original measured normalized Gram defect.
        eps=F(cap['metric_upper'])
        Db=eps*(1+W*W/2)/Dfloor
        assert np.max(maximum(B))<1 and np.min(V[0])>.9
        Dv=(eps+2*Db+Db*Db)/F(9,10)
        B=I.add(B,(-exacti(Db)[1],exacti(Db)[1]));V=I.add(V,(-exacti(Dv)[1],exacti(Dv)[1]))
        R=[I.div(I.mul(A,cp),se),I.div(I.mul(A,sp),se),I.neg(I.div(p,se))]
        T=[I.sub(I.mul(B,cp),I.mul(V,sp)),I.add(I.mul(B,sp),I.mul(V,cp)),I.neg(qr)]
        def rotate(X,Y,Z):
            return [I.add(I.mul(X,c),I.mul(Y,s)),I.sub(I.mul(Y,c),I.mul(X,s)),Z]
        def parts(A,derivative):
            if derivative:
                b=(I.scale(trig(si,odd),-odd[:,None]),I.scale(trig(co,odd),odd[:,None]),I.scale(trig(si,even),-even[:,None]))
            else:b=(trig(co,odd),trig(si,odd),trig(co,even))
            slices=[slice(0,m),slice(m,2*m),slice(2*m,None)]
            return rotate(*[field(take(A,sel),basis) for sel,basis in zip(slices,b)])
        dr=[I.div(v,se) for v in parts(D1,False)];dt=[I.div(v,radius) for v in parts(D0,True)]
        def dot(x,y):
            return I.add(I.add(I.mul(x[0],y[0]),I.mul(x[1],y[1])),I.mul(x[2],y[2]))
        rr=I.add(I.scale(dot(R,dr),2.),dot(dr,dr));rt=I.add(I.add(dot(R,dt),dot(T,dr)),dot(dr,dt));tt=I.add(I.scale(dot(T,dt),2.),dot(dt,dt))
        bound=I.up(float(eps)+I.up(maximum(rt)+np.maximum(maximum(rr),maximum(tt))))
        rrmax=float(bound.max())
        if rrmax>best:
            rid,aid=np.unravel_index(np.argmax(bound),bound.shape)
            best=rrmax;bestpos=int(rid),start+int(aid)
        maxrows=np.maximum(maxrows,[maximum(v).max() for v in (rr,rt,tt)])
    rid,aid=bestpos
    out=dict(source=sha(Path(__file__)),candidate=sha(a.trial),cap=sha(a.cap_directory/'cap.json'),
             field=sha(a.field),metric=rec['same_global_metric'],quarters=nt,radial_boxes=nr,
             inner_cutoff=float(cr[0]),physical_baseline_upper=float(eps),phase_at_rim_upper=float(mag[-1,0]),
             corrected_cap_full_circle_Gram_upper=best,normalized_rows=maxrows.tolist(),
             worst_box=[int(rid),int(aid)],material_radius=[float(cut[rid]),float(cut[rid+1])],
             within_threshold=bool(best<1e-6),scope='Outward sum of the actual R193 base Gram and the finite Cartesian differential. The correction is constant below its first coefficient circle.')
    a.out.write_text(json.dumps(out,indent=2)+'\n');print(out['corrected_cap_full_circle_Gram_upper'],out['phase_at_rim_upper'])


if __name__=='__main__':
    main()

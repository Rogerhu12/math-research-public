"""Certify the marked-candidate cap radius, star support and curvatures from its explicit Fourier/Hermite functions."""
import argparse,json,math
from fractions import Fraction as F
from pathlib import Path
import numpy as np
import tensor_interval_geometry as I
from cartesian_band_domain import read,sha
from coupled_cap_metric import field,subdivide,irvec,take


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('cap','certificate','port','seed','out'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--quarter',type=int,default=384);p.add_argument('--levels',type=int,default=1)
    a=p.parse_args();rec=read(a.cap.with_suffix('.json'));cert=read(a.certificate)
    assert sha(a.cap)==cert['cap']==rec['arrays'] and sha(a.port)==cert['port']==rec['new_common_finite_port'] and sha(a.seed)==cert['seed'] and cert['exact_two_jets_at_both_interfaces']
    with np.load(a.cap) as z:
        k=z['knots'];J=z['jets'];odd=z['odd'];even=np.r_[0,z['even']];pole=z['pole'].item();m=len(odd)
        rs=F(z['rs'].item());k=k[13:];J=J[:,:,13:]
    with np.load(a.port) as z:
        assert rs==F(z['radius_s'].item()) and k[-1]==z['radius'] and np.array_equal(odd,z['odd']) and np.array_equal(even[1:],z['even'])
        end=z['jets']
    seed=read(a.seed)
    freq=list(odd)+list(odd)+list(even)
    # Uniform roundoff from representing the exact end correction by its stored float, including both derivatives.
    diff=[[abs(F(v)-F(w)) for v,w in zip(end[b],J[b,:,-1])] for b in range(3)]
    L=F(k[-1])-F(k[-2]);norms=[[sum((val*int(f)**q for val,f in zip(row,freq)),F(0)) for row in diff] for q in range(3)]
    # |H0^(i)|, |H1^(i)|, |H2^(i)| <= coefficient l1 of each exact quintic derivative.
    polys=[[0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,F(1,2),-1,F(1,2)]]
    def coeff_error(i,q):
        val=sum(sum(abs(c)*math.prod(range(n-i+1,n+1)) for n,c in enumerate(poly) if n>=i)*L**(b-i)*norms[q][b] for b,poly in enumerate(polys))
        return math.nextafter(float(val),math.inf)
    # Subtract the flat polar affine map exactly. Each data difference below is exact by Sterbenz if nonzero.
    bg=np.zeros_like(J);bg[0,0]=k;bg[0,m]=k;bg[0,2*m]=pole;bg[1,0]=1;bg[1,m]=1
    sel=bg!=0
    assert np.all(J[sel]/bg[sel]>=.5) and np.all(J[sel]/bg[sel]<=2)
    J=J-bg;deg=a.levels;N=a.quarter
    bern=[subdivide(I.hermite_bernstein(k,J,b),deg) for b in range(3)]
    cuts=[]
    for x,y in zip(k,k[1:]):
        lo,hi=F(x),F(y);cuts.extend(lo+(hi-lo)*j/2**deg for j in range(2**deg))
    cuts.append(F(k[-1]))
    r=irvec([(I.dn(float(x)),I.up(float(y))) for x,y in zip(cuts,cuts[1:])])
    ff=sorted(set(freq));co,si=I.trig_intervals(ff,N);lookup={v:i for i,v in enumerate(ff)}
    bounds={'K':3.2,'diag':math.inf,'det':math.inf,'support':math.inf,'radius':0.,'normal_z':math.inf,'area':math.inf}
    for start in range(0,N,64):
        def trig(basis,fr):
            return tuple(x[[lookup[v] for v in fr],start:start+64] for x in basis)
        cs,sn=trig(co,[1]),trig(si,[1])
        # Phi=(r*cos(theta),r*sin(theta),pole)+D, with D represented in the fixed lab frame.
        def readjet(rad,ang):
            mult=(1,-1,-1,1);v=[]
            for ax,(modes,sl) in enumerate(zip((odd,odd,even),(slice(0,m),slice(m,2*m),slice(2*m,None)))):
                par=(ang-int(ax==1))%4
                basis=I.scale(trig((co,si,co,si)[par],modes),mult[par]*(modes[:,None]**ang))
                data=field(take(bern[rad],sl),basis)
                eps=coeff_error(rad,ang)
                data[0][-2**deg:]=I.dn(data[0][-2**deg:]-eps);data[1][-2**deg:]=I.up(data[1][-2**deg:]+eps)
                v.append(data)
            return v
        X=readjet(0,0);dr=readjet(1,0);dt=readjet(0,1);drr=readjet(2,0);drt=readjet(1,1);dtt=readjet(0,2)
        vr=[I.add(dr[0],cs),I.add(dr[1],sn),dr[2]]
        ut=[I.div(t,r) for t in dt];vt=[I.sub(ut[0],sn),I.add(ut[1],cs),ut[2]]
        hrt=[I.div(I.sub(x,t),r) for x,t in zip(drt,ut)]
        htt=[I.div(I.add(I.div(x,r),v),r) for x,v in zip(dtt,dr)]
        X=[I.add(X[0],I.mul(r,cs)),I.add(X[1],I.mul(r,sn)),I.add(X[2],I.exact(pole))]
        dot=lambda x,y:I.add(I.add(I.mul(x[0],y[0]),I.mul(x[1],y[1])),I.mul(x[2],y[2]))
        cross=[I.sub(I.mul(vr[(i+1)%3],vt[(i+2)%3]),I.mul(vr[(i+2)%3],vt[(i+1)%3])) for i in range(3)]
        area=I.sqrt(I.add(I.add(I.square(cross[0]),I.square(cross[1])),I.square(cross[2])))
        normal=[I.div(x,area) for x in cross];E,Fx,G=dot(vr,vr),dot(vr,vt),dot(vt,vt)
        P,M,Q=dot(normal,drr),dot(normal,hrt),dot(normal,htt)
        for sign in (-1,1):
            aa=I.add(I.scale(E,bounds['K']),I.scale(P,sign));bb=I.add(I.scale(Fx,bounds['K']),I.scale(M,sign));cc=I.add(I.scale(G,bounds['K']),I.scale(Q,sign))
            det=I.sub(I.mul(aa,cc),I.square(bb));bounds['diag']=min(bounds['diag'],aa[0].min(),cc[0].min());bounds['det']=min(bounds['det'],det[0].min())
        bounds['support']=min(bounds['support'],dot(X,normal)[0].min());bounds['area']=min(bounds['area'],area[0].min())
        bounds['normal_z']=min(bounds['normal_z'],normal[2][0].min());bounds['radius']=max(bounds['radius'],I.sqrt(dot(X,X))[1].max())
    # Original R220 nonaxisymmetric fixed-cuff portion and thirteen actual macro intervals are included separately.
    assert bounds['K']>=max(seed['unmarked_inner_curvature'],seed['join_curvature']) and seed['marked_metric']==cert['marked_metric']
    bounds['support']=min(bounds['support'],seed['unmarked_inner_support'],seed['join_support'])
    bounds['radius']=max(bounds['radius'],seed['unmarked_inner_radius'],seed['join_radius'])
    # Inner Euclidean disk has upward normal, zero curvature, and exactly horizontal radius <=r0.
    bounds['support']=min(bounds['support'],pole);bounds['radius']=max(bounds['radius'],I.sqrt(I.add(I.square(I.exact(pole)),I.square(I.exact(k[0]))))[1])
    out=dict(source=sha(Path(__file__)),cap=sha(a.cap),certificate=sha(a.certificate),port=sha(a.port),seed=sha(a.seed),marked_metric=cert['marked_metric'],
             inner_area_via_metric=math.nextafter(1-cert['whole_continuous_cap_metric'],-math.inf),
             full_cap_area_lower=min(bounds['area'],math.nextafter(1-cert['whole_continuous_cap_metric'],-math.inf)),
             scope='Complete unmarked cap K/support/radius/area. The diagonal/determinant/normal_z entries below refer to the 339 outer spans. Inner core and join use their bound seed; the marked disk curvature is supplied by the fixed four-marker lemma.',
             shape_bounds={k:float(v) for k,v in bounds.items()},quarter=N,radial_subdivisions=2**deg,positive=bounds['diag']>0 and bounds['det']>0 and bounds['support']>0)
    out['positive']=bool(out['positive']);a.out.write_text(json.dumps(out,indent=2)+'\n');print(out['shape_bounds'])


if __name__=='__main__':main()

"""Certify the marked-candidate cap radius, star support and curvatures from its explicit Fourier/Hermite functions."""
import argparse,json,math
from fractions import Fraction as F
from pathlib import Path
import numpy as np
import tensor_interval_geometry as I
from cartesian_band_domain import read,sha
from coupled_cap_metric import field,subdivide,irvec,take
from variable_cap_edge import words
from variable_core_geometry import bound


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('cap','certificate','collar','inner','resolved','out'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--quarter',type=int,default=384);p.add_argument('--levels',type=int,default=1)
    a=p.parse_args();rec=read(a.cap.with_suffix('.json'));cert=read(a.certificate)
    inner=read(a.inner);solved=read(a.resolved)
    assert sha(a.cap)==cert['cap']==rec['arrays'] and sha(a.collar)==cert['collar']==solved['collar']
    assert sha(a.inner)==cert['inner']==rec['inner_port'] and sha(a.resolved)==cert['resolved'] and cert['exact_two_jets_at_both_interfaces']
    core=bound(inner,rec)
    with np.load(a.cap) as z,np.load(a.collar) as ct:
        k=z['knots'];J=z['jets'];odd=z['odd'];even=np.r_[0,z['even']];pole=z['pole'].item();m=len(odd);n=len(ct['knots'])
        assert np.array_equal(k[-n:],ct['knots']) and np.array_equal(J[:,:,-n:],ct['jets'])
        last=len(k)-n;k=k[:last+1];J=J[:,:,:last+1]
    freq=list(odd)+list(odd)+list(even)
    exact=words(inner['port'],odd,even[1:]);exact[0][2*m]+=F(rec['inner_height_shift']);L=F(k[1])-F(k[0])
    diff=[[abs(F(v)-F(w)) for v,w in zip(exact[b],J[b,:,0])] for b in range(3)]
    norms=[[sum((val*int(f)**q for val,f in zip(row,freq)),F(0)) for row in diff] for q in range(3)]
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
    bounds={'K':1.,'diag':math.inf,'det':math.inf,'support':math.inf,'radius':0.,'normal_z':math.inf,'area':math.inf}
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
                data[0][:2**deg]=I.dn(data[0][:2**deg]-eps);data[1][:2**deg]=I.up(data[1][:2**deg]+eps)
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
    midK=bounds['K'];bounds['K']=max(midK,core['macro_curvature'],core['deep_curvature'],solved['curvature'])
    bounds['support']=min(bounds['support'],core['support'],solved['origin_support'])
    bounds['radius']=max(bounds['radius'],core['radius'],solved['origin_radius'])
    bounds['normal_z']=min(bounds['normal_z'],core['normal_z'],solved['normal_z'])
    eps=np.nextafter(1-cert['whole_continuous_cap_metric'],-np.inf)
    out=dict(source=sha(Path(__file__)),cap=sha(a.cap),certificate=sha(a.certificate),inner=sha(a.inner),resolved=sha(a.resolved),marked_metric=cert['marked_metric'],
             inner_core=core,middle_curvature=midK,full_cap_area_lower=min(bounds['area'],eps),
             scope='Unmarked whole disk through the exact R224 rim. Four fixed markers use R212; the determinant and diagonal refer to the original middle Cartesian chart.',
             shape_bounds={k:float(v) for k,v in bounds.items()},quarter=N,radial_subdivisions=2**deg,positive=bounds['diag']>0 and bounds['det']>0 and bounds['support']>0 and bounds['normal_z']>0)
    out['positive']=bool(out['positive']);a.out.write_text(json.dumps(out,indent=2)+'\n');print(out['shape_bounds'])


if __name__=='__main__':main()

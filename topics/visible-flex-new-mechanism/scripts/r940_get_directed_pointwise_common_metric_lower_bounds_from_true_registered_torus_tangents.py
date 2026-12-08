"""Single material-direction interval evaluations. Any two times impose a
lower bound on every possible common positive definite metric at that label."""
import json,pathlib,itertools
import numpy as np
import r940_enclose_the_complete_focal_matrices_of_the_repaired_torus_in_the_original_spine_and_normal_angle as fc
from r940_bound_the_bishop_rotation_of_the_moving_spine_in_a_single_regular_spherical_chart import NorthBoundary
mark=fc.mark;A=mark.A;pi=mark.pi;proof=fc.proof;Q=mark.Q
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def join(seq):
    a=[proof.endpoints(v,Q) for v in seq];return mark.bx(min(v[0] for v in a),max(v[1] for v in a),Q)
def tangent_pair(src,cf,ss,u,lam):
    b=src.b;L=b.L
    bs=[];ds=[];du=[]
    for m,n,ph in mark.prev.MODES:
        a=2*pi*m*ss+n*u
        value,da=(a.sin(),a.cos()) if ph else (a.cos(),-a.sin())
        bs.append(value);ds.append(da*2*pi*m/L);du.append(da*n)
    k=len(bs);v=cf[39:39+k];w=cf[39+k:]
    material=((1+dot(ds,v),dot(ds,w)),(dot(du,v),1+dot(du,w)))
    frac=ss+dot(bs,v)/L;angle=u+dot(bs,w)
    sl,su=proof.endpoints(frac,Q);answers=[]
    for octant in range(8*sl//Q,8*su//Q+1):
        rev=octant%2;quarter=(octant%8)//2;a=max(0,8*sl-octant*Q);c=min(Q,8*su-octant*Q)
        if rev:a,c=Q-c,Q-a
        i,j=mark.section(b.arc,a*int(b.arc[-1,0])//Q,-(-c*int(b.arc[-1,1])//Q))
        def source(bank,flip):
            lo,hi,q=bank
            return mark.transform([mark.bx(l,h,q) for l,h in zip(lo[i:j].min(0),hi[i:j].max(0))],rev,quarter,flip)
        p0=source(src.src[0],False);T=source(src.src[1],True);K=source(src.src[2],False)
        N=b.north.frame(i,j,angle,octant%8);U=b.north.frame(i,j,angle+pi/2,octant%8)
        X=[a+c for a,c in zip(p0,N)];A1=1-dot(K,N)
        M=[[A(i==j)+cf[3*j+i]/4 for j in range(3)] for i in range(3)]
        widthsq=(A(21)/10)**2
        for z,amp in zip(b.centers,[cf[9+3*a:12+3*a] for a in range(10)]):
            d=[x-y for x,y in zip(X,z)];g=(-sum(x**2 for x in d)/(2*widthsq)).exp()
            for l in range(3):
                for m in range(3):M[l][m]-=amp[l]*g*d[m]/widthsq
        tangents=[]
        for i,j in material:
            base=[A1*i*t+j*uu for t,uu in zip(T,U)];tangents.append([lam*dot(row,base) for row in M])
        s0,u0=tangents;answers.append([dot(s0,s0),dot(s0,u0),dot(u0,u0)])
    return [join(row) for row in zip(*answers)]
def main():
    vbook=np.load(next(pathlib.Path('.').rglob('geometry-only-repaired-whole-torus.npz')))
    v=vbook['parent'];blend=mark.r(vbook['blend']);scale=[mark.r(i) for i in vbook['scale']]
    P=fc.pa.bsh.prep(384,12288);model=mark.mov.PeriodicMovie([fc.pa.RegularOracle(P,0.,0.,6)],24,12,P[3])
    # Only exact dyadic material labels and native clock values are used.
    loc=[(i,j) for i in range(1,64,2) for j in range(0,16,2)]
    direction=[(1,0),(0,1),(1,1),(1,-1),(1,2),(1,-2),(2,1),(2,-1),(3,1),(3,-1),(1,3),(1,-3)]
    q=np.array(direction,dtype=np.int64);st=[];n=2048
    for tick in range(9):
        x=A(tick)/8
        src=fc.Enclosure(tick,tick,8,n,v,blend,scale,model,boundary_type=NorthBoundary)
        cf=fc.geom.polynomial(model,v,x);c=1-blend*(1-x)**2;cf=[z*c if i<39 else z for i,z in enumerate(cf)]
        lam=dot(fc.rep.Hphi(x),scale);rows=[]
        for i,j in loc:
            e,f,g=tangent_pair(src,cf,A(i)/64,2*pi*j/16,lam)
            rows.append([proof.endpoints(a*a*e+2*a*b*f+b*b*g,Q) for a,b in direction])
        st.append(rows)
    table=np.asarray(st,dtype=np.int64)
    lo=table[:,:,:,0];hi=table[:,:,:,1]
    # Max lower and min upper concern exactly the same material direction.
    mins=hi.min(0);maxs=lo.max(0);assert np.min(mins)>0
    p,d=np.unravel_index(np.argmax(maxs/mins),mins.shape)
    ta=np.argmax(lo[:,p,d]);tb=np.argmin(hi[:,p,d])
    m=int(maxs[p,d]);l=int(mins[p,d]);error=A(m-l)/(m+l)
    out=dict(material=[*loc[p]],denominator=[64,16],time_X_over_point7=[int(ta),int(tb)],time_denominator=8,
             direction=direction[d],higher_energy_lower_units=m,lower_energy_upper_units=l,unit=Q,
             common_relative_gram_error_at_least=mark.show(error)[0],labels=len(loc),directions=len(direction),phase_count=9)
    np.savez_compressed('directed-registered-repaired-torus-common-metric-witnesses.npz',gram_direction=table,locations=loc,directions=direction)
    with open('directed-registered-repaired-torus-common-metric-witness.json','w') as fp:json.dump(out,fp)
    print('RESULT '+json.dumps(out,separators=(',',':')))
if __name__=='__main__':main()

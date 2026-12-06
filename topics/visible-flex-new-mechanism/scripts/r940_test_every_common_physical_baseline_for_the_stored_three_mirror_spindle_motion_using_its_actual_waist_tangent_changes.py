"""Eliminate the unknown initial tangent and initial diameter for a whole baseline class."""
import json
import sys
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import numpy as np
from flint import arb
import r940_certify_the_normal_tube_over_every_material_latitude_azimuth_and_time_of_the_actual_extended_capped_spindle_motion as u
import r940_enclose_the_unmarked_and_entire_marked_displacements_at_the_common_metric_prefix_endpoint_of_the_extended_spindle as geom

h=u.h;A=h.A


def polynomial(nodes,i,d):
    a=nodes[i];p=[Q(0)]*d+[1/a**d]
    for j,b in enumerate(nodes):
        if j==i:continue
        p=[((p[k-2] if 2<=k<len(p)+2 else 0)-(b*b*p[k] if k<len(p) else 0))/(a*a-b*b)
           for k in range(len(p)+2)]
    return p+[Q(0)]*(7-len(p))


def tangent(weights,trig):
    k=0;vr=arb(0);vt=weights[0]
    k=2
    for (n,(co,si)) in zip(u.MODES[1:],trig[1:]):
        a,b=weights[k:k+2];val=a+b;turn=b-a
        vr-=si*(n*val+turn)
        vt+=co*(val+n*turn)
        k+=3
    return (vr,vt)


def eval_time(P,t):
    def horner(data):
        v=data[-1]
        for c in data[-2::-1]:v=c+t*v
        return v
    return [horner(a) for a in zip(*P)]


def lower_ts(G,weights,eps):
    """Test exact rational real weights against all points in one spatial interval."""
    x=y=c=arb(0);M=Q(0)
    for (a,b),s in zip(G,weights):
        x+=A(s)*a;y+=A(s)*b;c+=A(s)*(a*a+b*b);M+=abs(s)
    cl=h.cert.lo(abs(c))
    if cl<=0 or not M:return 0.
    cn=A(Q(cl));ax=A(Q(h.cert.hi(abs(x))));ay=A(Q(h.cert.hi(abs(y))))
    B=(ax**2+ay**2).sqrt()
    return h.cert.lo(cn/(B+(B**2+eps*A(M)*cn).sqrt()))


def high(P,phi,eps):
    trig=[((n*phi).cos(),(n*phi).sin()) for n in u.MODES]
    G=[tangent(v,trig) for v in P]
    square=[sum((G[j][0]*G[i-j][0]+G[j][1]*G[i-j][1] for j in range(max(0,i-6),min(i,6)+1)),arb(0))
            for i in range(13)]
    co=[]
    for k in range(7,13):
        c=sum((square[j]*A(Q(2*comb(2*j,j-k),4**j)) for j in range(k,13)),arb(0))
        co.append(h.cert.lo(abs(c)))
    b=max(0.,max(co))
    return co,h.cert.lo((arb.pi()*A(Q(b))/(4*eps)).sqrt()) if b else 0.


def main(cfg,out):
    out.mkdir(exist_ok=True);K,C,_,_,_,_,_=u.read(cfg)
    with np.load(cfg['layer']) as data:nodes=list(map(lambda t:Q(float(t)),data['t']))
    E=geom.endpoint(K,C,nodes,Q(1))
    U,arg=h.cert.global_upper(K,E)
    M=Q(cfg['sectors']);assert M.denominator==1
    eps=A(2*Q(1,10**6)/(1-Q(1,10**6)))
    P=np.empty((7,len(u.FIELDS)),dtype=object)
    powers={(j,d):polynomial(nodes,j,d) for j in range(3) for d in (1,2)}
    for m in range(7):
        for k,(n,_) in enumerate(u.FIELDS):
            d=1 if n//2%2 else 2
            P[m,k]=sum((C[0,j,k]*A(powers[j,d][m]) for j in range(3)),arb(0))
    times=[Q(1,4),Q(1,2),Q(3,4),Q(1)]
    states=[eval_time(P,A(t)) for t in times]
    # Uniformly in the selected endpoint T, D_T/T has six degree-five
    # time controls. Each is an entire stored material field.
    gcoeff=[]
    for i in range(6):
        B=[]
        for j in range(3):
            B.append([A(h.polynomial_bernstein(powers[j,1 if n//2%2 else 2][1:],5)[i]) for n,_ in u.FIELDS])
        field=sum((C[:,j,:]*np.array(row,dtype=object) for j,row in enumerate(B)),np.zeros(C[:,0,:].shape,dtype=object))
        gcoeff.append(h.cert.global_upper(K,field)[0])
    U_all=max(gcoeff)
    # E(T h)/T is regular even at T=0 and fixes the original material labels.
    time_coeff=[]
    for t in times:
        slices=[]
        for k in range(P.shape[1]):
            pc=[P[j,k]*A(t**j) for j in range(1,7)]
            slices.append([sum((x*A(Q(comb(i,j),comb(5,j))) for j,x in enumerate(pc[:i+1])),arb(0)) for i in range(6)])
        time_coeff.append(slices)
    angles=[];immutable=[]
    for i in range(int(M)):
        a=arb.pi()*i/(2*int(M));b=arb.pi()*(i+1)/(2*int(M));whole=a.union(b);mid=(a+b)/2
        angles.append(([((n*whole).cos(),(n*whole).sin()) for n in u.MODES],
                       [((n*mid).cos(),(n*mid).sin()) for n in u.MODES]))
        co,b0=high(P,mid,eps);immutable.append([co,b0])
    T=cfg['time_slabs'];ledger=[];allbounds=[]
    for cut in range(T+1):
        l=A(Q(cut,T));r=A(Q(min(T,cut+1),T))
        S=[[h.restrict_bezier(cell,l,r) for cell in part] for part in time_coeff]
        bounds=[]
        for tv,tm in angles:
            G=[tangent(v,tv) for v in S];points=[tangent(v,tm) for v in S]
            best=(0.,[],[])
            for j in range(len(times)):
                for z in range(j+1,len(times)):
                    delta=[-times[z]/times[j]]
                    for g in range(2):
                        denominator=float(points[j][g].mid())
                        if abs(denominator)>1e-8:
                            w=-float(points[z][g].mid())/denominator
                            if np.isfinite(w) and abs(w)<1000:delta.append(Q(round(w*2**20),2**20))
                    for d in delta:
                        speed=lower_ts([G[j],G[z]],[d,Q(1)],eps)
                        if speed>best[0]:best=(speed,[j,z],[str(d),'1'])
            bounds.append(best)
        L=h.cert.lo(4*arb.pi()/(2*int(M))*sum((A(Q(v[0])) for v in bounds),arb(0)))
        ledger.append(L);allbounds.append(bounds)
    L=ledger[-1];Lall=min(ledger[:-1])
    def compare(L,U):
        Dl=h.cert.lo(A(Q(L))*A(Q(5,9))/arb.pi())
        Du=h.cert.hi(A(Q(U))*A(Q(10,3)))
        ratio=h.cert.hi(A(Q(U))/A(Q(Dl))) if Dl>0 else None
        return dict(waist_length_lower=L,diameter_lower_if_thick=Dl,diameter_upper_if_macroscopic=Du,
                    material_over_diameter_upper_if_thick=ratio,excluded=Dl>Du)
    result=dict(endpoint_field_upper=U,upper_box=arg,whole_normalized_field_upper=U_all,
                six_time_controls=gcoeff,terminal=compare(L,U),every_truncation=compare(Lall,U_all),
                sectors=int(M),time_slabs=T,length_per_time=ledger,four_times=list(map(str,times)),
                max_immutable=[max(v[0][i] for v in immutable) for i in range(6)],
                direct_immutable_speed_lower=max(v[1] for v in immutable))
    (out/'whole-baseline-test.json').write_text(json.dumps(result,indent=2)+'\n')
    (out/'each-normal-test.json').write_text(json.dumps(allbounds)+'\n')
    np.savez_compressed(out/'higher-temporal-coefficients.npz',coefficients=np.array([q[0] for q in immutable]))
    print('ANY_COMMON_BASELINE',json.dumps(result),flush=True)


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_bytes()),Path(sys.argv[2]))

"""Certify the entire .11 complex strip of the new signed finite normalized positive-annulus boundary."""
import argparse,json,math
from fractions import Fraction as Q
from pathlib import Path
from keep_codazzi_collar import sha,read,en,root
from keep_rim_laurent import L,dot,cross
from keep_wiener_rim import grid
from radial_exact_periodic_collar import I,CAP,ONE,TWO,Z

def algebra(raw,mu):
    hx=lambda s:Q(float.fromhex(s));R,W=(hx(raw[k]) for k in ('R_hex','W_hex'));E=1+W*W;zero=[Q(0)]*177
    def terms(k,v):
        z=zero.copy()
        for j,a in zip(k,v,strict=True):z[j]=hx(a)
        return z
    odd=raw['odd'];even=raw['even'];g=[L.trig(terms(odd,raw['x_odd_cos_hex']),zero),L.trig(zero,terms(odd,raw['y_odd_sin_hex'])),L.trig(terms([0]+even,[raw['z_mean_hex']]+raw['z_even_cos_hex']),zero)]
    d=[u.deriv() for u in g];dd=[u.deriv() for u in d];ddd=[u.deriv() for u in dd];P=dot(d,d);h=cross(d,dd);H=dot(h,h);J=dot(h,ddd);A=3*P.deriv()*H-P*H.deriv()
    return E,P,H,J,A,E*mu*mu*H-P*P*P

def expo(x):
    assert 0<x<1;term=total=Q(1)
    for k in range(1,42):term*=x/k;total+=term
    tail=term*x/42/(1-x/43);return I(I.exact(total).l,I.exact(total+tail).r)

def times(q,v):
    # Multiply the exact rational coefficient before rounding, even for high Laurent exponents.
    edges=[q.numerator*v.l,q.numerator*v.r];d=q.denominator;return I(min(edges)//d,-((-max(edges))//d))

def main(a):
    raw=read(a.raw); assert sha(a.raw)=='5b2249d6fbf1766905a940050af3993e78781f698698145f59b673695d192afa'
    R=Q(float.fromhex(raw['R_hex'])); E,P,H,J,A,_=algebra(raw,R)
    perturb=(1/(R*R))*P-1; one=[Q(1)]*(perturb.m+1); eta=perturb.norm(one); assert eta<Q(1,10000)
    coeff=1+Q(1,2)*perturb-Q(1,8)*(perturb*perturb)+Q(1,16)*(perturb*perturb*perturb)
    center=R*Q(int(coeff.r[coeff.m]),coeff.d);tail=R*eta**4/(1-eta)
    mu0,mu1=center-tail,center+tail;mid=center; D=E*mid*mid*H-P*P*P
    sig=Q(11,100);N=8192;C,S=grid(N);eg=expo(sig);ep=[ONE];cc=[ONE]
    for j in range(max(u.m for u in (P,H,A,J,D))):
        v=ep[-1]*eg;ep.append(v);cc.append((v+ONE/v)/TWO)
    weights=[Q(i.r,CAP) for i in ep];pv,hv,jv,av=(p.norm(weights) for p in (P,H,J,A));delta=E*max(abs(mu1*mu1-mid*mid),abs(mu0*mu0-mid*mid))*hv
    def boundary(p):
        assert all(int(x)==0 for x in p.i);data=[];der=Q(0)
        for k in range(1,p.m+1):
            coef=2*Q(int(p.r[p.m+k]),p.d);assert p.r[p.m-k]==p.r[p.m+k]
            if coef:
                u=times(coef,cc[k]);data.append((k,u));der+=k*Q(max(-u.l,u.r),CAP)
        cm=I.exact(Q(int(p.r[p.m]),p.d));low=cm.l
        # Evenness and pi periodicity reduce all real source phases to [0,pi/2].
        assert all(k%2==0 for k,_ in data)
        for j in range(N//4+1):
            lo=cm.l*CAP
            for k,z in data:
                t=C[(k*j)%N];lo+=min(z.l*t.l,z.l*t.r,z.r*t.l,z.r*t.r)
            low=min(low,lo//CAP)
        lower=Q(low,CAP)-Q(22,7*N)*der
        return lower,dict(real_part_sample_min=en(Q(low,CAP)),angular_derivative_bound=en(der),half_mesh_loss=en(Q(22,7*N)*der),continuous_lower=en(lower))
    pl,pt=boundary(P);hl,ht=boundary(H);dl,dt=boundary(D);dl-=delta
    assert min(pl,hl,dl)>0
    # Both complex-strip boundaries are conjugate and Re of every scalar is harmonic inside.
    bound_b=root(E,True)*pv*root(pv,True)/(16*root(dl));bound_v=E*mu1*pv*root(pv,True)/hl*(jv/root(dl)+av/(2*dl))
    pmean=Q(int(P.r[P.m]),P.d);nonconstant=(P-pmean).norm(weights);cmult=mu1/root(pmean-nonconstant)
    ans=dict(source=sha(Path(__file__)),raw=sha(a.raw),original_fixed_metric='c9ab14177a91a7cd49d5ba95f401032abee0d36fb0c2a9395ab4087d480a5159',mean_radius_square_perturbation=en(eta),strip=str(sig),angular_samples=N,mu_lower=str(mu0),mu_upper=str(mu1),P=pt,H=ht,D_at_mid_mean=dt,true_mean_perturbation=en(delta),true_D_real_lower=en(dl),b_holomorphic_sup=en(bound_b),v_holomorphic_sup=en(bound_v),c_Wiener=en(cmult))
    a.out.write_text(json.dumps(ans,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('raw','out'):p.add_argument('--'+k,type=Path,required=True)
    main(p.parse_args())

"""Refit the projective physical torus using the actual old normals in each spline cell and one held metric."""
from fractions import Fraction
from pathlib import Path
import json
import numpy as np
from scipy.ndimage import maximum_filter
import full_hull_projective_parent as projective

parent=projective.parent
DEN=projective.DEN
OUT='local_normal_cone_positive_projective_changes_of_the_certified_affine_torus.json'
PAR='actual_continuous_projective_poles_under_the_piecewise_normal_contact_gauge.npz'

def normal_cover(K,tk,den,t,A,nodes,basis,sub):
    """A geodesic-free cone of actual source normals in each raw material subrectangle."""
    i,h=parent.at(t,tk);raw=((1-h)*K[i]+h*K[i+1])/den
    L=projective.affine_at(nodes,A,t)
    raw=(raw-raw.mean(axis=(0,1)))@L
    jets=basis.jets(raw)
    normal=np.cross(jets[:,1],jets[:,2]);normal/=np.linalg.norm(normal,axis=1)[:,None]
    bounds=[]
    for axis in (0,1):
        diff=raw-np.roll(raw,1,axis=axis)
        mag=np.linalg.norm(diff,axis=2)
        # The quintic cardinal support and its first differences stay inside these eleven adjacent control rows.
        bound=maximum_filter(mag,size=(11,11),mode='wrap')
        bounds.append(np.repeat(np.repeat(bound,sub,axis=0),sub,axis=1).ravel())
    delta=(bounds[0]+bounds[1])/(2*sub)
    return jets[:,0],normal,delta,raw.reshape(-1,3)


def nearest_zero_square(lo,hi):
    return np.maximum(0.,np.maximum(lo,-hi))**2


def contact_scale(cones,c,r,detail=False):
    x,n,delta,V=cones;norm=np.linalg.norm(c)
    universal=projective.safe_scale(V,c)
    if norm==0:return (1.,1.,1.) if detail else 1.
    W=1+max(V@c);nc=n@c;xc=x@c;xn=np.sum(x*n,axis=1)
    length=np.linalg.norm(x,axis=1);osc=np.minimum(2.,delta/r)
    e0=np.maximum(-norm,nc-norm*osc);e1=np.minimum(norm,nc+norm*osc)
    fl=xn-(delta+length*osc);fh=xn+(delta+length*osc)
    rad=np.minimum(length+delta,np.max(np.linalg.norm(V,axis=1)))
    fl=np.maximum(fl,-rad);fh=np.minimum(fh,rad)
    ac0=np.maximum(xc-norm*delta,np.min(V@c));ac1=np.minimum(xc+norm*delta,np.max(V@c))
    wl=1+ac0;wu=1+ac1
    if np.min(wl)<=0:raise ArithmeticError('pole positivity lost')
    m=np.minimum.reduce([e0*fl,e0*fh,e1*fl,e1*fh])
    u2=1+2*m+norm**2*nearest_zero_square(fl,fh)
    bv=.5*(np.sqrt(4*wu+(rad*norm)**2)+rad*norm)
    ul=np.sqrt(np.maximum(u2,(wl/bv)**2))
    ordered=W*bv**2/ul
    balls=np.zeros(len(x))
    for sign in (-1,1):
        elo,ehi=(e0,e1) if sign==1 else (-e1,-e0)
        fhi=fh if sign==1 else -fl
        ko0,ko1=ac0+r*elo,ac1+r*ehi
        radius2=rad**2+2*r*fhi
        a=1+2*ko1+norm**2*radius2
        off2=np.maximum(0.,norm**2*(radius2+r*r)-nearest_zero_square(ko0,ko1))
        lam=.5*(a+1+np.hypot(a-1,2*np.sqrt(off2)))
        balls=np.maximum(balls,wu*lam/ul)
    mix=float(np.max(np.minimum(ordered,balls)))
    if detail:return universal,float(np.max(ordered)),float(np.max(balls))
    return min(universal,mix)


def enclose_foot_grid(K,sub):
    n,m=K.shape[1:3];u=(np.arange(n*sub)+.5)/(n*sub);v=(np.arange(m*sub)+.5)/(m*sub)
    q=np.stack(np.meshgrid(u,v,indexing='ij'),axis=-1).reshape(-1,2)
    return parent.core.parent.geom.Basis(q,n,m,1)


def mix(t):return min(1.,8*t,8*(1-t))


def floor_gauge(C,c,r,t):
    y=contact_scale(C,c,r);w=mix(t)
    return (1-w)*projective.safe_scale(C[-1],c)+w*y


def fit(cstart,x,Z,cones,t,r,target,limit):
    dirs=np.array([(a,b,c) for a in (-1,0,1) for b in (-1,0,1) for c in (-1,0,1) if (a,b,c)!=(0,0,0)],float)
    dirs/=np.linalg.norm(dirs,axis=1)[:,None]
    def evaluate(c):
        g=projective.push(x,Z,c);a,b=projective.extrema(g);f=floor_gauge(cones,c,r,t)
        s=max(f,np.sqrt(2*target/(a+b)))
        return max(1-s*s*a/target,s*s*b/target-1),s/f
    c=cstart.copy();score,h=evaluate(c)
    for a in [np.zeros(3)]:
        e,h0=evaluate(a)
        if e<score:c,score,h=a,e,h0
    for step in (.5,.25,.125,.0625,.03125):
        old=c.copy()
        for direction in dirs:
            x1=old+limit*step*direction
            if np.linalg.norm(x1)>limit:continue
            e,v=evaluate(x1)
            if e<score-2e-10:c,score,h=x1,e,v
    return c,h,score


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    from returned_certified_projective_world import RUN,HASH
    d=json.loads((p/projective.OUT).read_text())
    K,tk,den,ep,layers,tn,guards,at,A,affine,origin=projective.recover(p)
    if not d['finished'] or d['input']!=projective.AFFINE_RUN or d['input_zip']!=projective.AFFINE_ZIP or d['actual_affine_choice']!=affine:
        raise ValueError('different completed affine/projective physical world')
    selected=0 if d['selected'] is None else int(d['selected'])
    with np.load(p/projective.PAR,allow_pickle=False) as z:
        if int(z['source'])!=projective.AFFINE_RUN or int(z['physical_choice'])!=affine or int(z['denominator'])!=DEN:
            raise ValueError('different physical projective poles')
        knots=z['nodes'].copy();poles=z['pole'].copy();factors=z['factor'].copy()
    original=selected
    if not d['endpoint'][original]['valid'] or any(np.any(cp[0]) for cp in poles) or np.any(factors<DEN):
        raise ValueError('missing initial world or signed endpoint proof')
    target=d['b_denominator']/d['b_numerator'][original]
    cap=Fraction(*ep['D_rational']);r=float(cap/10)
    diam=[int(K[...,j].max())-int(K[...,j].min()) for j in range(3)]
    r2=sum(Fraction(v,den)**2 for v in diam)*max(sum(Fraction(int(v),parent.DEN)**2 for v in b.ravel()) for b in A)
    limit=.47/np.sqrt(float(r2))
    P=poles[original];H=factors[original]
    nonzero=[j for j in range(len(poles)) if np.any(poles[j]) and d['endpoint'][j]['valid']]
    if nonzero:
        extra=min(nonzero,key=lambda j:max(d['common_tensor'][j]))
    else:extra=original
    q=parent.core.parent.points
    Q=np.unique(np.vstack([q((37,43),.773),q((31,35),.251),*(np.asarray(g['q']) for g in guards),np.array([g['q'] for g in layers.patches])]),axis=0)
    _,z,_=projective.frame(K,tk,den,layers,tn,Q,0.,at,A)
    white=np.linalg.inv(np.linalg.cholesky(z@z.swapaxes(1,2)))
    sub=2;basis=enclose_foot_grid(K,sub);C=[P.copy(),P.copy(),P.copy(),P.copy(),P.copy()];S=[H.copy() for _ in C];hist=[]
    for i,t in enumerate(knots):
        if i==0 or i==len(knots)-1:continue
        x,T,V=projective.frame(K,tk,den,layers,tn,Q,t,at,A);Z=white@T
        cone=normal_cover(K,tk,den,t,A,at,basis,sub);c=P[i].astype(float)/DEN
        val=projective.push(x,Z,c);lo,hi=projective.extrema(val);f=floor_gauge(cone,c,r,t)
        S[2][i]=max(DEN,int(round(DEN*np.sqrt(2*target/(lo+hi))/f)))
        c0=poles[extra,i].astype(float)/DEN
        z,h,e=fit(c0,x,Z,cone,t,r,target,limit)
        C[3][i]=np.rint(DEN*z).astype(np.int64)
        C[4][i]=np.rint((C[3][i]+P[i])/2).astype(np.int64)
        for j in (3,4):
            v=C[j][i].astype(float)/DEN;g=projective.push(x,Z,v);lo,hi=projective.extrema(g);f=floor_gauge(cone,v,r,t)
            S[j][i]=max(DEN,int(round(DEN*np.sqrt(2*target/(lo+hi))/f)))
        hist.append([float(t),float(e),float(np.linalg.norm(z)),*contact_scale(cone,z,r,True),contact_scale(cone,z,r)])
    pole_product=r2*max(sum(Fraction(int(y),DEN)**2 for y in v) for cp in C for v in cp)
    if pole_product>=1:raise ArithmeticError('positive denominator proof failed')
    if not all(np.array_equal(v[[0,-1]],P[[0,-1]]) for v in C) or not all(np.array_equal(v[[0,-1]],H[[0,-1]]) for v in S):
        raise ArithmeticError('actual signed endpoint changed')
    np.savez_compressed(out/PAR,source=RUN,parent_trial=original,physical_affine=affine,denominator=DEN,nodes=knots,
                        poles=np.stack(C),factors=np.stack(S),contact_subdivisions=sub)
    th=2*np.pi*(np.arange(19)+.673)/19;u=np.c_[np.cos(th),np.sin(th)]
    Qf=np.unique(np.vstack([Q,q((63,67),.217),q((61,63),.817),
                   *((np.asarray(a['q'])+h*a['radius']*u)%1 for a in layers.patches for h in (.28,.58,.83))]),axis=0)
    ts=np.unique(np.r_[knots,tk,(tk[1:]+tk[:-1])/2,(np.arange(151)+.573)/151,(np.arange(119)+.339)/119])
    _,Z,_=projective.frame(K,tk,den,layers,tn,Qf,0.,at,A);W=np.linalg.inv(np.linalg.cholesky(Z@Z.swapaxes(1,2)))
    lo=np.full(len(C),np.inf);hi=-lo.copy();E0=d['endpoint'][original]
    D=dict(finished=False,source=RUN,source_zip=HASH,projective_trial=original,static_reference_multiplier=[d['b_denominator'],d['b_numerator'][original]],
           material_grid=[len(ts),len(Qf)],raw_foot_grid=[sub*K.shape[1],sub*K.shape[2]],guaranteed_radius=[cap.numerator,10*cap.denominator],
           invariant_endpoints=E0,original_initial_D=ep['D_rational'],pole_domain_squared=[pole_product.numerator,pole_product.denominator],local_cone_training=hist)
    def save():(out/OUT).write_text(json.dumps(D))
    probes=set(ks for ks in np.unique(np.r_[knots[::4],1.]))
    pp=q((37,41),.429);laws=[[] for _ in C]
    for h,t in enumerate(ts):
        x,Z,V=projective.frame(K,tk,den,layers,tn,Qf,t,at,A);Z=W@Z
        cone=normal_cover(K,tk,den,t,A,at,basis,sub);i,g=parent.at(t,knots)
        if t in probes:xp,zp,_=projective.frame(K,tk,den,layers,tn,pp,t,at,A)
        for j,(cp,hs) in enumerate(zip(C,S)):
            c=((1-g)*cp[i]+g*cp[i+1])/DEN;factor=((1-g)*hs[i]+g*hs[i+1])/DEN
            floor=projective.safe_scale(V,c) if j==0 else floor_gauge(cone,c,r,t)
            scale=factor*floor;low,high=projective.extrema(projective.push(x,Z,c));lo[j]=min(lo[j],scale**2*low/target);hi[j]=max(hi[j],scale**2*high/target)
            if t in probes:
                T=scale*projective.push(xp,zp,c);law=parent.PeriodicForms(T.reshape(37,41,2,3))
                laws[j].append([float(t),float(law.area),*law.H.ravel().tolist()])
        if (h+1)%160==0:D.update(priced=h+1,lower=lo.tolist(),upper=hi.tolist());save()
    peak=np.maximum(1-lo,hi-1);good=[j for j in range(1,len(C)) if peak[j]+1.e-8<peak[0]]
    chosen=min(good,key=lambda j:peak[j],default=None)
    D.update(finished=True,selected=chosen,lower=lo.tolist(),upper=hi.tolist(),marked_periods_and_area=laws);save()
    print('physical localized projective torus prices',original,chosen,D['material_grid'],D['raw_foot_grid'],target,
        lo,hi,[(z[0],z[1]/z[2]) for z in E0['signed']],E0['image'],flush=True)


if __name__=='__main__':main()

"""Certified ordered ball separation between a whole displaced spherical cap and an exact nonround cylindrical band."""
from fractions import Fraction as F
import numpy as np
from flint import arb,acb
import r938_bound_the_distances_between_all_marked_hard_rim_pairs_through_an_exact_nonround_cylindrical_band as cover
a=cover.a
S=cover.SCALE


def directed_normal(e,t,u):
    u=u-e.beta
    x=t.sin()*u.cos();v=t.sin()*u.sin()
    y=e.c*v+e.s*t.cos();z=e.c*t.cos()-e.s*v
    d=(1-e.h**2*y**2).sqrt();w=(x/z).atan()/e.h
    x,y,z=d*w.sin(),e.h*y,d*w.cos()
    y,z=e.cn*y-e.sn*z,e.sn*y+e.cn*z
    x,y=e.cy*x-e.sy*y,e.sy*x+e.cy*y
    w=[e.pc*x-e.ps*y,e.ps*x+e.pc*y,z]
    return [sum(v*f for v,f in zip(row,w)) for row in e.R]


def cap_cells(cp,k,n):
    e=cover.hard.Exact(cp)
    cut=a(float(cp.cut))
    rho=e.S*e.h*(cut+abs(a(float(cp.eta)))).cos()/(1-e.h**2*(cut+abs(a(float(cp.eta)))).sin()**2).sqrt()
    if not rho>0:raise ArithmeticError('Cap longitude or curvature domain')
    x=[];nu=[];err=[]
    for j in range(k):
        t=cut*(2*j+1)/(2*k)
        de=e.S*(cut/(2*k)+(cut*(j+1)/k).sin()*arb.pi()/n)
        for l in range(n):
            u=2*arb.pi()*l/n
            x.append(e.point(t,u));nu.append(directed_normal(e,t,u));err.append(de)
    return x,nu,err,rho


def to_local(points,c,mirror):
    mat=[[a(v) for v in row] for row in c.matrix]
    pos=[a(float(v)) for v in c.center]
    out=[]
    for h in points:
        d=[(x if i<2 or not mirror else -x)-p for i,(x,p) in enumerate(zip(h,pos))]
        out.append([sum(mat[i][j]*d[i] for i in range(3)) for j in range(3)])
    return out


def balls(c,pre,m,r,complementary=False):
    x,nu,er,rho=pre
    rr=a(float(r));e,P=a(float(c.e)),a(float(c.P))
    ell=a(float(c.v))*(a(float(c.s1))-a(float(c.s0)))
    def up(v):
        n=int(np.ceil(float(v.upper())*S))+2
        if not v<a(F(n,S)):raise ArithmeticError('Directed geometric radius')
        return n
    def bound(p,rad):
        z,ep=cover.covered(p,[arb(0)]*len(p))
        return z,ep,np.array([up(v) for v in rad],dtype=np.int64)
    cyl=[[],[],[]]
    turn=(1+3*e)/(1-e);zero=arb(0)
    for j in range(m):
        angle=2*arb.pi()*j/m+a(float(c.phase));w=acb(angle.cos(),angle.sin())
        g=P*(e/w+(1-e**2)*(w*e.sqrt()).atanh()/e.sqrt())
        normal=w*(1-e/(w*w))/(1-e*w*w)
        for arr,sg in zip(cyl,(0,-1,1)):
            h=g+sg*rr*normal
            arr.append([h.real,h.imag,zero])
    store=[bound(points,[(P+abs(sg)*rr*turn)*arb.pi()/m]*m) for points,sg in zip(cyl,(0,-1,1))]
    test=2*rr if complementary else rr
    half=up(ell/2);r_upper=up(test);r_lower=int(np.floor(float(test.lower())*S))-2
    if not a(F(r_lower,S))<test:raise ArithmeticError('Lower unit of the tested radius')
    if not a(F(half-5,S))<ell/2:raise ArithmeticError('Axial upper-distance allowance')
    def pair(v,vv):
        lhs,ce,cell=v;rhs,de,patch=vv
        near=10*S;hit=10*S;witness=None
        for i in range(0,len(lhs),32):
            H=lhs[i:i+32];Q=H[:,None,:2]-rhs[None,:,:2]
            # A larger containing vertical segment decreases distance, sufficing for the lower test.
            Z=np.maximum(abs(H[:,2])-half,0)
            d2=(Q*Q).sum(axis=-1)+Z[:,None]**2
            root=np.sqrt(d2).astype(np.int64)
            root-=root*root>d2;root+=(root+1)*(root+1)<=d2
            if np.any(root*root>d2) or np.any((root+1)*(root+1)<=d2):raise ArithmeticError('Integer square root')
            base=ce[i:i+32,None]+de[None]
            near=min(near,int((root-base-cell[i:i+32,None]-patch[None]).min()))
            # Shrinking the enlarged segment by 5 fixed units brings its endpoints inside the true interval.
            high=root+1+base+5
            j,k=np.unravel_index(int(high.argmin()),high.shape)
            if int(high[j,k])<hit:
                hit=int(high[j,k]);witness=[i+int(j),int(k)]
        return dict(whole_distance_lower=str(F(max(0,near),S)),point_distance_upper=str(F(hit,S)),
                    all_clear=bool(near>r_upper),strict_intrusion=bool(hit<r_lower),closest_indices=witness)
    groups=[]
    for mirror in (False,True):
        target=bound(to_local(x,c,mirror),er)
        for j,sg in enumerate((-1,1)):
            p=[[v+sg*rr*k for v,k in zip(pt,normal)] for pt,normal in zip(x,nu)]
            source=bound(to_local(p,c,mirror),[z*(1+rr/rho) for z in er])
            if complementary:
                # The interiors of global inside and outside tangent balls belong to different components.
                groups.append(dict(reflection=mirror,sign=sg,aligned_normals=pair(source,store[2-j]),
                                   reversed_normals=pair(source,store[j+1])))
            else:
                groups.append(dict(reflection=mirror,sign=sg,band_source=pair(target,store[j+1]),cap_source=pair(source,store[0])))
    if complementary:
        return dict(whole_cap_angular_cells=len(x),band_angular_cells=m,radius=r,groups=groups,
                    align_clear=all(q['aligned_normals']['all_clear'] for q in groups),
                    align_excluded=any(q['aligned_normals']['strict_intrusion'] for q in groups),
                    reverse_excluded=any(q['reversed_normals']['strict_intrusion'] for q in groups))
    return dict(whole_cap_angular_cells=len(x),band_angular_cells=m,radius=r,groups=groups,
                both_orders_clear=all(s[k]['all_clear'] for s in groups for k in ('band_source','cap_source')),
                some_intersection=any(s[k]['strict_intrusion'] for s in groups for k in ('band_source','cap_source')))

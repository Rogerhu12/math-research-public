"""Certify true physical coordinates of all marked witnesses and moving convex anchors by interval inversion, then evaluate the signed orthogonal Procrustes bound without displacement-transfer loss."""
from pathlib import Path
import json
import numpy as np
from math import comb
from fractions import Fraction
from scipy.spatial.transform import Rotation
from flint import arb,ctx
from directed_terminal_point import J,a,layer,spline,offset,dot,mob,returned
from canonical_joint_normal import report
from verify_genuine_eight_steps import Field
from coordinate_accepted_torus import shear,inverse_map,trigjet
from harmonic_world import pull


def frac(x):
    return arb(x.numerator)/x.denominator


def vnorm(x):return sum(q*q for q in x).sqrt()
def sumabs(x):return sum(q.abs_upper() for q in x)


def inverse(fun,target,init,name):
    """Interval Krawczyk inclusion for the true two-coordinate inverse near the numerical seed."""
    mid=[a(x) for x in init]
    def pre(v):return [sum(a(R[i,j])*v[j] for j in range(2)) for i in range(2)]
    for central in range(3):
        D0=[]
        for i in range(2):
            f=fun([J(x,int(i==k)) for k,x in enumerate(mid)])
            D0.append([float(u.d.mid()) for u in f])
        R=np.linalg.inv(np.array(D0).T)
        err=pre([v.x-s for v,s in zip(f,target)])
        if central<2:mid=[(m-d).mid() for m,d in zip(mid,err)]
    # First re-center the approximate inverse at high precision. The directed
    # truncated-power spline overestimates interval derivatives on wide boxes.
    radius=max(a(1)/2**40,8*max(x.abs_upper() for x in err))
    E=[(-radius).union(radius)]*2
    for it in range(5):
        f=fun([J(x) for x in mid]);delta=pre([v.x-s for v,s in zip(f,target)])
        cols=[]
        for i in range(2):
            p=fun([J(x+e,int(i==k)) for k,(x,e) in enumerate(zip(mid,E))])
            h=pre([xx.d for xx in p]);cols.append([a(int(i==k))-h[k] for k in range(2)])
        if it==0 and any(sumabs([cols[j][i] for j in range(2)])>=1 for i in range(2)):
            raise ArithmeticError(('uncontracted two-coordinate lift',name,str(radius),[str(sumabs([cols[j][i] for j in range(2)])) for i in range(2)]))
        K=[-delta[i]+sum(cols[j][i]*E[j] for j in range(2)) for i in range(2)]
        if it==0 and any(q.abs_upper()>=radius for q in K):raise ArithmeticError(('uncertified chart root',name))
        E=K
    return [J(x+v) for x,v in zip(mid,E)]


def exact_rotation(U):
    q=np.rint(Rotation.from_matrix(U).as_quat()*2**36).astype(np.int64)
    x,y,z,w=map(int,q);n=x*x+y*y+z*z+w*w
    data=[[n-2*(y*y+z*z),2*(x*y-w*z),2*(x*z+w*y)], [2*(x*y+w*z),n-2*(x*x+z*z),2*(y*z-w*x)],
          [2*(x*z-w*y),2*(y*z+w*x),n-2*(x*x+y*y)]]
    return np.array([[arb(v)/n for v in row] for row in data],dtype=object)


def motion(X,Y,rec):
    i=np.asarray(rec['labels']);w=[a(q) for q in rec['weights']];total=sum(w);w=[v/total for v in w]
    xx=np.array(X,dtype=object)[i];yy=np.array(Y,dtype=object)[i]
    xx-=np.array(w,dtype=object)@xx;yy-=np.array(w,dtype=object)@yy
    cov=xx.T@(np.array(w,dtype=object)[:,None]*yy)
    mid=np.array([[float(x.mid()) for x in row] for row in cov])
    U,_,Vt=np.linalg.svd(mid);V=Vt.T.copy()
    if np.linalg.det(U)<0:U[:,2]*=-1
    if np.linalg.det(V)<0:V[:,2]*=-1
    D=exact_rotation(U).T@cov@exact_rotation(V)
    if not (D[0,0]>D[1,1] and D[1,1]>abs(D[2,2])):raise ArithmeticError('unresolved diagonal singular order')
    co=D[0,0]+D[1,1]+int(rec['sign'])*D[2,2]+sum(D[i,j].abs_upper() for i in range(3) for j in range(3) if i!=j)
    norm=sum(w[k]*sum(z*z for z in list(xx[k])+list(yy[k])) for k in range(len(w)))
    r=(norm-2*co).sqrt()
    return r


class Endpoint:
    def __init__(self,p,t):
        self.f=Field(p);self.e=self.f.F.coefficients(float(t));self.j=0 if t==0 else -1
        self.t=t;self.patch=np.load(p/'physical-terminal-focal-patch-for-the-eight-step-torus.npz')
    def layers(self,y):
        z=y
        for k,c in self.f.layers:z=layer(z,k,c)
        return z
    def actual(self,y,z=None):
        # y lies in the original registered atlas, z in the forward nineteen-layer atlas.
        e=self.e
        if z is None:z=self.layers(y)
        q=list(y);cc=e['material_shear'].reshape(2,13)
        for j in range(2):q[j]=q[j]+offset(q,cc[j])
        Q=[v.x for v in q];seed,_=pull(e['chart'],np.array([[float(v.mid()) for v in Q]])-e['shift'])
        def physical_chart(x):return [v+b+s for v,b,s in zip(x,spline(x,e['chart']),e['shift'])]
        x=inverse(physical_chart,Q,seed[0],'physical')
        Y=mob(spline(x,e['core']),list(map(a,e['first_mobius'])))
        Y=[u+v for u,v in zip(Y,spline(x,e['normal_field']))]
        Y=[dot(Y,e['right_matrix'][:,k]) for k in range(3)]
        Y=returned([u+v for u,v in zip(Y,spline(q,e['outer']))],e['parent_return'])
        Y=returned([u+v*a(self.f.F.h) for u,v in zip(Y,spline(q,self.f.F.direction['xyz'][self.j]))],e['return'])
        Y=[u+v for u,v in zip(Y,spline(z,self.f.P[self.j]))]
        if self.t:
            for ctr,width,coef,N in zip(self.patch['centers'],self.patch['widths'],self.patch['coefficients'],self.patch['normals']):
                d=[j.x-a(c) for j,c in zip(z,ctr)]
                d=[x-int(np.floor(float(x.mid())+.5)) for x in d]
                if not all(x.abs_upper()<a(.5) for x in d):raise ArithmeticError('support lift on periodic seam')
                h=1-sum(v*v for v in d)/a(width)**2
                if h<=0:continue
                if not h>0:h=a(0).union(h.abs_upper())
                for i in range(3):Y[i]=Y[i]+J(h**4*a(coef)*a(N[i]))
        return [v.x for v in Y],z

    def anchor(self,z):
        seed=self.f.charts(z[None,:])[0][0]
        y=inverse(self.layers,list(map(a,z)),seed,'nineteen-layer anchor')
        return self.actual(y,[J(v) for v in z])[0]


def apply(P,Y,z,A,shape):
    coeff=P.reshape(*shape,len(A))
    u=spline(z,coeff);delta=[a(0) for i in range(3)]
    for w,pt in zip(u,A):
        d=[p-y for p,y in zip(pt,Y)]
        r=(1+sum(v*v for v in d)).sqrt()
        for i in range(3):delta[i]+=w.x*d[i]/r
    return [x+v for x,v in zip(Y,delta)]


def sqrt_affine(c):
    from affine_seven_step import ACTIONS
    E=np.array([[sum(a(k)*a(mat[i,j]) for k,mat in zip(c,ACTIONS)) for j in range(3)] for i in range(3)],dtype=object)
    m=max(sumabs(row) for row in E);one=arb(1)
    if not m<arb(1)/10:raise ArithmeticError('affine series bound')
    R=np.array([[a(int(i==j)) for j in range(3)] for i in range(3)],dtype=object);term=R.copy();s=Fraction(1)
    for j in range(1,25):
        term=term@E;s*=Fraction(3-2*j,2*j);R+=term*frac(s)
    err=m**25/(1-m);rad=(-err).union(err)
    return np.array([[v+rad for v in row] for row in R],dtype=object)


def main():
    ctx.prec=192;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    inp=json.loads((p/'two-stronger-registered-witnesses-on-the-actual-canonical-physical-parent.json').read_text())
    shape_names=['two-ended-saturated-convex-material-secant-torus-physical-controls.npz',
                 'wider-convex-secant-torus-with-individually-protected-true-material-witnesses.npz']
    shapes=[np.load(p/n) for n in shape_names];n=len(inp['material_sites'])
    worlds=[[None,None],[None,None]];worst=0.
    for t in (0,1):
        model=Endpoint(p,t);initial=shapes[0]['anchor_labels']
        if np.max(abs(initial-shapes[1]['anchor_labels']))>0:raise ArithmeticError('incompatible raw anchors')
        anchors=[model.anchor(z) for z in initial]
        data=[model.actual([J(x) for x in y]) for y in inp['material_sites']]
        for j,sh in enumerate(shapes):
            c=sh['coefficients'][0 if t==0 else -1]
            worlds[j][t]=[apply(c,y,z,anchors,sh['spatial_shape']) for y,z in data]
        worst=max(worst,max(float(u.rad()) for run in worlds for yy in [run[t]] for row in yy for u in row))
    cap=arb(2634864521179)/10**12
    aff=np.load(p/'continuously-evaluated-affine-period-and-area-return-with-true-shape-kernel-controls.npz')
    orig=np.load(p/'area-and-period-affine-correction-of-the-current-two-ended-physical-torus.npz')
    rows=[]
    for name,(X,Y),S in [(shape_names[0],worlds[0],None),(shape_names[1],worlds[1],None),
        ('unconstrained-period-correction',worlds[0],sqrt_affine(orig['strain'][-1])),
        ('returned-affine-shape-kernel',worlds[0],sqrt_affine(aff['actual_physical_strain'][-1]))]:
        yp=Y if S is None else (np.array(Y,dtype=object)@S).tolist()
        rm=[motion(X,yp,r) for r in inp['measures']]
        rows.append(dict(family=name,signed_abs=[str(v) for v in rm],signed_conservative_ratio=[float((v/cap).lower()) for v in rm]))
    result=dict(rigid_motion=rows,number_of_marked_points=n,actual_world_coordinate_radius=worst,
        diameter_upper=2.634864521179,krawczyk_inversions='full 19-layer anchor and both physical endpoint material chart inverses')
    report(out,'directly-certified-full-world-positions-and-signed-rigid-motion-of-the-released-torus-endpoints.json',result)
    print('directed true assembled marked positions and rigid-motion bounds for both endpoint-changing tori',result,flush=True)


if __name__=='__main__':main()

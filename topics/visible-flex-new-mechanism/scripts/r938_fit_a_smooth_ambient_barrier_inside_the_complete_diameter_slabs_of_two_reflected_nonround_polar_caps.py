"""A globally one-to-one ambient map preserves both open hard donors and enforces a directed diameter."""
from fractions import Fraction as F
from itertools import product
import numpy as np
from flint import arb
import r938_control_finite_cartesian_shape_changes_with_the_actual_covariant_accelerations_and_two_moving_normal_ball_tests as spatial


def a(x):
    q=F(x)
    return arb(q.numerator)/q.denominator


def upper(x,scale=2**36):
    q=int(np.ceil(float(arb(x).upper())*scale))+2
    if not arb(x)<a(F(q,scale)):raise ValueError('Failed directed upper rounding')
    return F(q,scale)


def dyadic_floor(v,scale):
    return F((v*scale).__floor__(),scale)


def sphere_rows(radial,angular):
    if radial%2 or angular%4:raise ValueError('Sphere grid requires polar and azimuthal reflections')
    scale=2**24
    normals=set()
    margin=F(1,2**18)
    for i in range(radial//2+1):
        t=arb.pi()*i/radial
        for j in range(angular//4+1):
            phi=2*arb.pi()*j/angular
            v=(t.sin()*phi.cos(),t.sin()*phi.sin(),t.cos())
            z=tuple(int(round(float(x.mid())*(scale-16))) for x in v)
            if sum(q*q for q in z)>scale**2:raise ArithmeticError('Normal longer than one')
            if not sum((x-a(F(q,scale)))**2 for x,q in zip(v,z))<a(margin)**2:
                raise ArithmeticError('Sphere net lacks a verified angle enclosure')
            for sign in product((-1,1),repeat=3):
                normals.add(tuple(c*s for c,s in zip(z,sign)))
    coverage=((arb.pi()/(2*radial)).cos()+(arb.pi()/angular).cos()-1-a(margin)).lower()
    return [tuple(F(q,scale) for q in z) for z in sorted(normals)],coverage


class Polytope:
    def __init__(self,cert,paid,center,free,padding,opt):
        if not (cert['cap_ball']['strict'] and paid['complete_cap_and_open_collar']['strict']):
            raise ValueError('Both independent whole-cap enclosures are needed')
        qs,cover=sphere_rows(*opt['net'])
        self.c=np.asarray(center)
        c=list(map(lambda v:F(float(v)),center))
        d=list(map(lambda v:F(float(v)),cert['cap_center']))
        R=F(float(free));rp=upper(paid['complete_cap_and_open_collar']['radius_upper'])
        rd=upper(cert['cap_ball']['radius_upper']);rs=upper(cert['lower_inside'])
        e,delta=F(float(opt['erosion'])),F(float(padding))
        alpha=F(float(opt['width_fraction']));bound=F(float(opt['width_max']))
        if not (0<alpha<1 and min(R-rs,delta)>e):raise ValueError('Hard pieces exhaust the slab margin')
        U={};B={}
        for q in qs:
            fc=sum(v*w for v,w in zip(q,c))
            dc=sum(v*w for v,w in zip(q,d))
            caps=min(fc+rp,dc+rd)
            hard=max(fc+rs,caps)
            support=max(fc+R,caps+delta)-e
            U[q]=-dyadic_floor(-support,2**36)
            B[q]=dyadic_floor(min(bound,alpha*(U[q]-hard)),2**36)
            if B[q]<=0 or not U[q]-B[q]>hard:raise ArithmeticError('Missing open hard margin')
        width=max(U[q]+U[tuple(-v for v in q)] for q in qs)
        diam=(a(width)/cover).upper()
        if not diam<a(F(float(opt['diameter']))):raise ValueError('Wide polytope diameter not certified')
        self.q=np.asarray(qs,dtype=float);self.u=np.asarray([float(U[q]) for q in qs]);self.b=np.asarray([float(B[q]) for q in qs])
        self.deep=R-e-max(B.values())
        self.safe=R-e
        self.cert=dict(rows=len(qs),direction_cover=str(cover),width=str(width),diameter=str(diam),
                       minimum_width=float(min(B.values())),maximum_width=float(max(B.values())),
                       radius_of_inactive_ball=str(self.deep),radius_of_unconstrained_ball=str(self.safe),
                       maximum_point_displacement=str(a(max(F(0),F(float(opt['parent_radius']))-self.deep))),
                       minimum_cap_slack=str(delta-e),minimum_shoulder_slack=str(R-rs-e))
        if not self.deep>0:raise ValueError('Empty hard identity core')


def functions(t):
    z=np.maximum(t,0.);k=1-z
    if np.any(k<=0):raise ArithmeticError('Barrier outside its open domain')
    s=z/k
    v=z**4*s**2
    first=z**3*s**2*(6+2*s)
    second=z**2*s**2*(30+24*s+6*s**2)
    third=z*s**2*(120+180*s+108*s**2+24*s**3)
    return v,first,second,third


class Barrier:
    def __init__(self,body,alpha):
        self.body=body
        self.alpha=alpha

    def chunk(self,W):
        x=W[0];P=self.body
        radius=float(P.deep)-2e-12
        r=np.linalg.norm(x-P.c,axis=1)
        d=np.maximum(r-radius,0.)
        use=np.any((x-P.c)@P.q.T+P.c@P.q.T+d[:,None]+3e-11>=P.u-P.b,axis=0)
        if not use.any():
            return W.copy(),dict(count=len(x),moved=0,steps=0,residual=0.,displacement=0.,sigma=1.,
                                 barrier_second=0.,exact_shape_difference=0.)
        q=P.q[use];u=P.u[use];b=P.b[use]
        inside=np.all(x@q.T<=u-b,axis=1)
        y=P.c+(x-P.c)*np.minimum(1.,radius/np.maximum(r,1e-14))[:,None]
        y[inside]=x[inside]
        identity=np.broadcast_to(np.eye(3),(len(x),3,3))
        def evaluate(y):
            t=1.+(y@q.T-u)/b
            v,g,h,j=functions(t)
            f=.5*np.sum((y-x)**2,axis=1)+self.alpha*(v@(b*b))
            residual=y-x+self.alpha*(g*b)@q
            H=identity+self.alpha*np.einsum('ij,jk,jl->ikl',h,q,q,optimize=True)
            return f,residual,H,j
        for step in range(80):
            cost,res,H,j=evaluate(y)
            norm=np.linalg.norm(res,axis=1)
            live=norm>1.2e-11
            if not live.any():break
            dy=-np.linalg.solve(H,res[...,None])[...,0]
            dy[~live]=0
            slope=np.sum(res*dy,axis=1)
            movement=dy@q.T
            slack=u-y@q.T
            admissible=np.where(movement>0.,.97*slack/np.maximum(movement,1e-300),np.inf)
            rate=np.minimum(1.,admissible.min(axis=1))
            for _ in range(48):
                trial=y+rate[:,None]*dy
                nextcost,nextres,_,_=evaluate(trial)
                improved=(nextcost<=cost+1e-4*rate*slope+1e-22)|(np.linalg.norm(nextres,axis=1)<.92*norm)
                bad=live&~improved
                if not bad.any():break
                rate[bad]*=.5
            else:raise ArithmeticError('Line search did not find a positive feasible Newton step')
            y[live]=trial[live]
        else:raise ArithmeticError('Strictly convex ambient equation failed to close, residual '+str(float(norm.max())))
        Wnew=W.copy();Wnew[0]=y
        J=np.linalg.inv(H)
        Wnew[1:3]=np.einsum('nij,anj->ani',J,W[1:3])
        pulls=np.einsum('nij,kj->nki',J,q)
        third=self.alpha*j/b
        for i,l,k in ((1,1,3),(1,2,4),(2,2,5)):
            correction=(third*(Wnew[i]@q.T)*(Wnew[l]@q.T))@q
            Wnew[k]=np.einsum('nij,nj->ni',J,W[k]-correction)
        # Source normal and curvature agree with the independent twice-implicit chart.
        oldn=spatial.surface(W)[1]
        hnormal=np.einsum('nij,nj->ni',H,oldn)
        factor=np.linalg.norm(hnormal,axis=1)
        direct=np.cross(Wnew[2],Wnew[1]);direct/=np.linalg.norm(direct,axis=1)[:,None]
        gap=0.
        for i,l,k in ((1,1,3),(1,2,4),(2,2,5)):
            nII=(np.sum(W[k]*oldn,axis=1)-np.sum(third*(oldn@q.T)*(Wnew[i]@q.T)*(Wnew[l]@q.T),axis=1))/factor
            gap=max(gap,float(np.max(abs(nII-np.sum(direct*Wnew[k],axis=1)))))
        # Rank-one expression for the ambient second derivative from the same factors.
        tensor=-np.einsum('nk,nki,nkj,nkl->nijl',third,pulls,pulls,pulls,optimize=True)
        Wnew[:,inside]=W[:,inside]
        return Wnew,dict(count=len(x),moved=int((~inside).sum()),steps=step,residual=float(norm.max()),
                         displacement=float(np.linalg.norm(x-y,axis=1).max()),sigma=float(np.linalg.eigvalsh(J).min()),
                         barrier_second=float(np.linalg.norm(tensor.reshape(len(x),-1),axis=1).max()),
                         exact_shape_difference=gap)

    def apply(self,W):
        flat=W.reshape(6,-1,3);rows=[];changed=[]
        for i in range(0,flat.shape[1],56):
            out,rec=self.chunk(flat[:,i:i+56]);changed.append(out);rows.append(rec)
        report={k:max(row[k] for row in rows) for k in rows[0]}
        report['sigma']=min(row['sigma'] for row in rows)
        for k in ('count','moved'):
            report[k]=sum(row[k] for row in rows)
        return np.concatenate(changed,axis=1).reshape(W.shape),report

"""Change one clamped Cartesian annulus using the distances from both complete boundary rings.

The finite directed polygon costs are a design objective. Rigorous separating-circle
lower bounds and smooth-path upper bounds are independent of this exchange problem.
"""
from math import comb, factorial, pi, sqrt
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, hstack, vstack, eye
from scipy.spatial.distance import cdist

import r938_fit_full_cartesian_wide_harmonics_by_both_moving_normal_contacts_and_a_global_graph_budget as body
import r938_enclose_the_complete_two_rim_green_position_and_its_two_angular_graph_determinants as field


def space(Y, fractions, frequency):
    interior=np.unique([np.argmin(abs(Y.x-f)) for f in fractions])
    if len(interior)!=len(fractions) or np.any((interior==0)|(interior==len(Y.x)-1)):
        raise ValueError('Repeated free radial knot')
    return body.Basis(Y,interior,frequency)


class BoundaryDistances:
    def __init__(self, Y, radial, angular):
        self.Y=Y
        self.x=np.unique(np.r_[Y.x[0],Y.x[-1],np.linspace(0.,1.,radial+1)])
        self.u=np.linspace(0.,pi/2,angular+1)
        points=Y.field(self.x,self.u)[0]
        cost=np.stack([cdist(a,b) for a,b in zip(points[:-1],points[1:],strict=True)])
        self.points=points
        self.records=[]
        for rev in (False,True):
            c=(cost[::-1].transpose(0,2,1) if rev else cost)
            current=np.zeros(len(self.u));pred=[]
            for a in c[::-1]:
                b=a+current[None,:];j=np.argmin(b,axis=1);pred.append(j)
                current=b[np.arange(len(j)),j]
            routes=[np.arange(len(self.u))]
            for j in pred[::-1]:routes.append(j[routes[-1]])
            nodes=np.array(routes[::-1] if rev else routes).T
            self.records.append((current,nodes))
    def values(self):
        return np.concatenate([v for v,_ in self.records])
    def summary(self):
        return [dict(source=tag,shortest=float(v.min()),longest=float(v.max()),
                     shortest_angle=float(self.u[v.argmin()]),longest_angle=float(self.u[v.argmax()]),
                     distances=v.tolist()) for tag,(v,_) in zip(('left','right'),self.records,strict=True)]
    def derivative(self,space):
        R=space.R(self.x);rr=np.arange(len(self.x))[None,:]
        jac=[]
        for expected,ix in self.records:
            p=self.points[rr,ix];du=self.u[ix]
            d=np.diff(p,axis=1);h=np.linalg.norm(d,axis=-1)
            if h.min()<1e-12 or np.max(abs(h.sum(axis=1)-expected))>2e-11:
                raise ArithmeticError('Unresolved or misregistered chord path')
            v=d/h[:,:,None]
            J=[]
            for dim,k,j in space.terms:
                trig=np.sin if dim==1 else np.cos
                q=R[None,:,j]*trig(k*du)
                J.append(np.sum(v[:,:,dim]*np.diff(q,axis=1),axis=1))
            jac.append(np.array(J).T)
        return np.vstack(jac)


def derivative_controls(spline,left,right,i,L):
    """Radial Bernstein coefficients of the i-th physical derivative on one knot span."""
    m=(left+right)/2;h=right-left;n=5-i
    c=np.zeros((n+1,spline.c.shape[1]))
    for k in range(n+1):
        v=spline(m,nu=i+k)*h**k/(float(L)**i*factorial(k))
        for j in range(k+1):c[j]+=comb(k,j)*(-.5)**(k-j)*v
    return np.stack([sum(c[j]*comb(b,j)/comb(n,j) for j in range(b+1)) for b in range(n+1)])


def trust(space,limits,samples):
    # At a true absolute angular maximum the first derivative vanishes.
    # Bernstein's trigonometric inequality bounds the second derivative by k^2 sup.
    if samples<=pi*space.freq or min(limits)<=0:raise ValueError('Angular trust grid too small')
    factor=1-.5*(pi*space.freq/samples)**2
    knots=np.unique(space.R.t);out=[]
    us=2*pi*np.arange(samples//4+1)/samples
    if samples%4:raise ValueError('A complete mirrored period is required')
    for (i,j),limit in zip(field.ORD,limits,strict=True):
        for a,b in zip(knots[:-1],knots[1:],strict=True):
            C=derivative_controls(space.R,a,b,i,space.X.L)
            for d in range(3):
                trig=np.sin if d==1 else np.cos
                sel=[l for l,(dim,k,n) in enumerate(space.terms) if dim==d]
                v=np.stack([C[:,space.terms[l][2],None]*space.terms[l][1]**j*
                    trig(space.terms[l][1]*us[None,:]+j*pi/2) for l in sel],axis=-1)
                block=np.zeros((v.shape[0]*v.shape[1],len(space.terms)));block[:,sel]=v.reshape(-1,len(sel))
                out.append(csr_matrix(block*sqrt(3)/(limit*factor)))
    return vstack(out,format='csr')


def propose(space,network,systems,limits,weights,opts):
    n=len(space.terms);rows=[];bound=[];ng=5
    # Each source distance shares the same optimized scalar proper width.
    sz=n+1+ng
    def add(mat,rhs,group,denom,side=1.,clock=0):
        D=np.zeros((len(rhs),sz));D[:,:n]=side*mat/denom;D[:,n]=clock/denom
        D[:,n+1+group]=-1;rows.append(csr_matrix(D));bound.extend(np.asarray(rhs).tolist())
    travel=network.values();mid=.5*(travel.min()+travel.max());J=network.derivative(space)
    for sign in (-1.,1.):add(J,-sign*(travel-mid)/opts['distance_unit'],0,opts['distance_unit'],sign,-sign)
    for mat,old,kind,_ in systems:
        for k in (0,1,2):
            ix=kind==k
            if ix.any():
                for sign in (-1.,1.):add(mat[ix],-sign*old[ix],4,1.,sign)
        for k,gr in ((3,1),(4,1),(9,2),(10,3)):
            ix=kind==k
            if ix.any():add(mat[ix],-old[ix],gr,1.)
    T=trust(space,limits,opts['trust_angular']);extra=csr_matrix((T.shape[0],1+ng))
    rows.extend((hstack((T,extra)),hstack((-T,extra))));bound.extend(np.ones(2*T.shape[0]))
    A=vstack(rows,format='csr')
    obj=np.r_[np.zeros(n+1),weights]
    res=linprog(obj,A_ub=A,b_ub=bound,bounds=[(-opts['control_limit'],opts['control_limit'])]*n+
            [(-opts['clock_adjustment'],opts['clock_adjustment'])]+[(0,None)]*ng,
            method='highs',options={'time_limit':opts['network_lp_seconds']})
    report=dict(success=bool(res.success),message=res.message,ncontrols=n,inequalities=len(bound),
                jet_trust_rows=T.shape[0],width_mid=float(mid))
    if not res.success:return None,report
    v=res.x[:n];mx=float(np.max(abs(T@v)))
    scale=min(1.,1/max(mx,1e-16));v=v*scale
    report.update(fraction_from_linear_trust=scale,epigraph=res.x[n+1:].tolist(),
        optimum_proper_width=float(mid+res.x[n]),linear_trust=float(np.max(abs(T@v))),
        distance_slopes=(J@v).tolist(),objective=float(res.fun))
    return v,report

"""Construct the common interior control analytically and keep every Bernstein guard on each finite step."""
import numpy as np
from scipy.optimize import linprog
from r938_bound_the_normal_differential_by_full_finite_matrix_cones_on_a_global_registered_longitude_density import dispersed,lmi,ray_gradient


class Chart:
    def __init__(self,G,y,floor,cap):
        self.G=G;self.hh=G.profiles(y)[2];self.t=G.raw_clock(y)[0]
        self.table=G.h.bb.reshape(-1,len(G.h.scale));self.floor=floor;self.cap=cap

    def values(self,x):
        G=self.G;C=G.fixed+G.map@x
        return 1+C@self.table.T,self.t[:,None]+(G.start+self.hh@C)@self.table.T

    def measure(self,x):
        j,z=self.values(x)
        return float(j.min()),float(np.max(abs(z)))

    def maximum_step(self,x,dx):
        G=self.G;j,z=self.values(x)
        a=j-self.floor;b=self.cap-z;c=self.cap+z
        if min(a.min(),b.min(),c.min())<=0:raise ValueError("Line must start strictly inside all chart guards")
        d=G.map@dx;dj=d@self.table.T;dz=(self.hh@d)@self.table.T
        rate=max(0.,float(np.max(-dj/a)),float(np.max(dz/b)),float(np.max(-dz/c)))
        return min(1.,.985/rate) if rate else 1.


def anchor(G,left,right):
    nodes=np.array([np.mean(G.B.t[i+1:i+4])/G.T for i in range(G.nr)])
    def weight(x):
        v=np.clip(x,0,1);return (1-v)**3*(1+3*v+6*v*v)
    a=weight(nodes/left);b=weight((1-nodes)/right)
    a[:2]=1;a[-2:]=0;b[:2]=0;b[-2:]=1
    c=1-a-b
    if np.min(c)<-1e-12:raise ValueError("Overlapping control blends")
    E=np.zeros_like(G.fixed);E[1]=G.fixed[1]-G.fixed[0];E[-2]=G.fixed[-2]-G.fixed[-1]
    C=E+a[:,None]*G.fixed[0]+b[:,None]*G.fixed[-1]
    d=G.moment@c
    if abs(d)<1e-8:return None,None
    center=(G.end-G.start-G.moment@C)/d
    C+=c[:,None]*center
    x=C[G.free].copy()
    error=float(np.max(abs(C-G.fixed-G.map@x)))
    if error>2e-8:raise ArithmeticError("Moment-eliminated radial controls changed")
    return x,dict(effective_interior_mass=float(d),hull_minimum=float(np.min(1+G.h.bb@center)),eliminated_control_error=error)


def operator_rays(mesh,x,options):
    v=mesh.values(x);norm,cols=mesh.normal(v)
    exc=norm-norm.max()*options['ray_floor']
    iy,it=dispersed(exc,options['worst_rows'],options['buckets'])
    if not len(iy):return np.zeros((0,x.size)),np.zeros(0)
    z,q,j,w=v[iy,it].T;P=mesh.P[iy];ty=mesh.ty[iy]
    b=np.sqrt(1-z*z);a,d,g,h=[s[iy,it] for s in cols]
    D=np.stack((a,g,d,h),axis=1).reshape(-1,2,2)/P[:,None,None]
    U,S,Vh=np.linalg.svd(D,full_matrices=False)
    # Weight four physical matrix entries by the two true extremal singular vectors.
    W=U[:,:,0,None]*Vh[:,0,None,:]/P[:,None,None]
    aj=W[:,0,0]-w*W[:,0,1];dj=W[:,1,0]-w*W[:,1,1]
    zrow=aj*(-z/(b*j))+dj*d*z/b**2+W[:,1,1]*ty*j*z/b**3
    qrow=dj/(b*j)
    jrow=-aj*a/j-dj*d/j+W[:,1,1]*ty/b
    wrow=-W[:,0,1]*a-W[:,1,1]*d
    coeff=np.stack((zrow,qrow,jrow,wrow),axis=1)
    return mesh.rows(iy,it,coeff),S[:,0]


def fit_direction(G,meshes,chart,x,o,write_direction,save):
    n=x.size;orig=[m.values(x) for m in meshes]
    old=max(np.max(m.normal(v)[0]) for m,v in zip(meshes,orig,strict=True));B=max(4.1,old*o['protected_ratio'])
    points=[operator_rays(m,x,o) for m in meshes]
    AA=np.vstack([w[0] for w in points]);yy=np.hstack([w[1] for w in points]);scale=max(1.,old)
    blocks=[np.c_[AA/scale,-np.ones(len(AA)),np.zeros(len(AA))]];rhs=[-yy/scale]
    ident=np.eye(n);blocks.extend((np.c_[ident,np.zeros(n),-np.ones(n)],np.c_[-ident,np.zeros(n),-np.ones(n)]));rhs.extend((np.zeros(n),np.zeros(n)))
    obj=np.r_[np.zeros(n),1.,o['direction_penalty']]
    trust=o['trust'];bd=[(-trust,trust)]*n+[(0,None),(0,None)]
    base_rows=len(AA);history=[];best=None;last=None
    for k in range(o['exchange_rounds']):
        res=linprog(obj,A_ub=np.vstack(blocks),b_ub=np.concatenate(rhs),bounds=bd,method='highs',
                    options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
        row=dict(exchange=k,status=int(res.status),working_rows=sum(len(v) for v in rhs),normal_rows=base_rows);history.append(row)
        if not res.success:row['message']=res.message;save(history);break
        dx=res.x[:n].reshape(x.shape)
        if last is not None and np.max(abs(last-dx))<1e-10:
            row['same_physical_direction']=True;save(history);break
        last=dx.copy();row['direction']=write_direction(k,dx);alpha=chart.maximum_step(x,dx)
        row.update(objective=float(res.fun),chart_step=alpha,trials=[]);save(history)
        # A full chart line is evaluated even when the unconstrained LP step crosses the sphere.
        newrows=0
        for f in o['fractions']:
            step=f*alpha;xx=x+step*dx;lo,hi=chart.measure(xx)
            if lo<=chart.floor or hi>=chart.cap:raise ArithmeticError("Finite chart guard lost")
            maxnorm=0.;violation=-np.inf
            for m,v0 in zip(meshes,orig,strict=True):
                val=m.values(xx);K=lmi(val,v0,m.P,m.ty,B)
                eig,V=np.linalg.eigh(K);defect=-eig[:,:,0]
                maxnorm=max(maxnorm,float(m.normal(val)[0].max()));violation=max(violation,float(defect.max()))
                if f==max(o['fractions']):
                    ids=dispersed(defect,o['worst_rows'],o['buckets'])
                    if len(ids[0]):
                        w=ray_gradient(v0,m,ids,V[ids[0],ids[1],:,0],B)
                        A=m.rows(*ids,w)
                        blocks.append(np.c_[-A,np.zeros((len(A),2))]);rhs.append(-defect[ids]-A@(step*dx.ravel()))
                        newrows+=len(A)
            row['trials'].append([step,lo,hi,maxnorm,violation])
            if maxnorm<old*(1-o['gain']) and violation<=o['matrix_tolerance'] and (best is None or maxnorm<best[0]):
                best=(maxnorm,xx.copy(),step,k)
        row['new_matrix_rows']=newrows;save(history)
        if not newrows:break
    return best,history,B

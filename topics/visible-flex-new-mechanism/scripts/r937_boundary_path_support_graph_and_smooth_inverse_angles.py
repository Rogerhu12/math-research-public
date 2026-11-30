"""Approximate the oriented boundary-path angular problem on the actual R937 shell."""
import numpy as np
from scipy.interpolate import BSpline
from scipy import sparse
from scipy.optimize import linprog
from r937_positive_meridian_arclength_maps_on_the_actual_material_labels import Family,angular
from r937_positive_triangular_coordinates_from_full_normal_circles import NormalMap
from r937_two_positive_material_maps_and_their_full_frozen_metric_variations import LEFT,RIGHT,SPAN,mesh


def measure(space,C,radial,M,y,p):
    T=Family(space,C,radial).field(y,p)[:,1:3];V=T[:,1];G=np.einsum('ni,ni->n',V,V)
    v=np.sqrt(G);mu=np.linalg.norm(np.cross(T[:,0],V),axis=1)/v
    target=M.matrix(y,True)[0];D=np.sqrt(target[:,1,1]);m=np.sqrt(np.linalg.det(target))/D
    b=-np.einsum('ni,ni->n',T[:,0],V)/G;c=target[:,0,1]/D**2
    if not np.isfinite([m,D,mu,v,b,c]).all() or np.min(mu*m*v*D)<=0:raise ArithmeticError('bad tangent in support graph')
    return np.stack((m/ mu,v/D,mu/D,b,c),axis=1)


def support(points,T,P,eta):
    k,v,u,b,c=points.T
    a=1/(1+eta);d=1/(1-eta);k2=k*k
    if np.min(k2)<a or np.max(k2)>d:return None
    M=v*(P-b*T);N=np.abs(u*T)
    L=np.sqrt(a);H=np.sqrt(d);mid=L*H/k
    c1=np.sqrt(np.maximum(0.,(k2-a)/a));c2=np.sqrt(np.maximum(0.,(d-k2)/d))
    height=np.sqrt(np.maximum(0.,(k2-a)*(d-k2)/k2))
    out=np.maximum.reduce((M*L,M*H,M*mid+N*height))
    use=M<-(N*c1)
    if np.any(use):
        denom=np.sqrt((M[use]-N[use]*c1[use])*(M[use]+N[use]*c1[use]))
        coord=-L*M[use]/denom;valid=(coord>=L)&(coord<=mid[use])
        out[use]=np.where(valid,np.maximum(out[use],-L*denom),out[use])
    use=M>0
    if np.any(use):
        denom=np.hypot(M[use],N[use]*c2[use]);coord=H*M[use]/denom
        valid=(coord>=mid[use])&(coord<=H)
        out[use]=np.where(valid,np.maximum(out[use],H*denom),out[use])
    return out-P-c*T


class Graph:
    def __init__(self,S,C,radial,M,rings,count):
        self.n=count;self.p=2*np.pi*np.arange(count)/count
        self.t=np.unique(np.r_[np.linspace(LEFT,RIGHT,rings),.048424479166666666,.051875,.05712711027298851,
                             .3005013020833333,.34772668087121206,.41106209590517245,
                             [float(t) for t in mesh() if LEFT<float(t)<RIGHT]])
        self.t=np.r_[self.t[0],self.t[1:-1][(np.diff(self.t)[:-1]>1.e-10)&(self.t[-1]-self.t[1:-1]>1.e-10)],self.t[-1]]
        nr=len(self.t);n=nr*count
        t2=np.empty(2*nr-1);t2[::2]=self.t;t2[1::2]=(self.t[:-1]+self.t[1:])/2
        p2=np.pi*np.arange(2*count)/count
        tt,pp=np.broadcast_arrays(t2[:,None],p2[None,:])
        self.metry=measure(S,C,radial,M,tt.ravel(),pp.ravel()).reshape(len(t2),2*count,5)
        ids=np.arange(n).reshape(nr,count);I=[];J=[];D=[];E=[];P=[];Q=[];R=[]
        j=np.arange(count)[None,:]
        for di,dj in [(0,-1),(0,1)]+[(di,dj) for di in (-1,1) for dj in (-4,-2,-1,0,1,2,4)]:
            i=np.arange(max(0,-di),min(nr,nr-di))[:,None]
            i,jj=np.broadcast_arrays(i,j);k=i+di;l=(jj+dj)%count
            I.extend(ids[i,jj].ravel());J.extend(ids[k,l].ravel())
            D.extend((self.t[k]-self.t[i]).ravel());E.extend(np.full(i.size,2*np.pi*dj/count))
            P.append(self.metry[2*i,2*jj].reshape(-1,5))
            Q.append(self.metry[i+k,(2*jj+dj)%(2*count)].reshape(-1,5))
            R.append(self.metry[2*k,2*l].reshape(-1,5))
        self.I,self.J=np.asarray(I),np.asarray(J);self.dt,self.dp=np.array(D),np.array(E)
        self.P,self.Q,self.R=np.concatenate(P),np.concatenate(Q),np.concatenate(R)
        m=len(I);ix=np.arange(m)
        self.length=np.hypot(self.dt/SPAN,self.dp)
        self.inc=sparse.coo_matrix((np.r_[-np.ones(m),np.ones(m),-self.length],
               (np.tile(ix,3),np.r_[self.I,self.J,np.full(m,n)])),shape=(m,n+1)).tocsr()
        self.bound=float(np.max(abs(self.metry[:,:,0]**-2-1)))
        self.node_count=n

    def solve(self,eta,n=0):
        val=[support(data,self.dt,self.dp,eta) for data in (self.P,self.Q,self.R)]
        if any(q is None for q in val):return None,dict(eta=eta,schur_rejection_on_measured_mesh=True)
        cost=(val[0]+4*val[1]+val[2])/6
        bounds=[(None,None)]*(self.node_count+1)
        for j in range(self.n):
            bounds[j]=(0.,0.);bounds[self.node_count-self.n+j]=(2*np.pi*n,2*np.pi*n)
        obj=np.zeros(self.node_count+1);obj[-1]=1.
        lp=linprog(obj,A_ub=self.inc,b_ub=cost,bounds=bounds,method='highs')
        rec=dict(eta=eta,integer=n,converged=bool(lp.success),status=int(lp.status),directed_edges=len(cost),continuum_verdict=None)
        if not lp.success:return None,rec
        z=lp.x[:-1];debt=(z[self.J]-z[self.I]-cost)/self.length
        idx=int(np.argmax(debt));rec.update(max_edge_cost_slack=float(lp.x[-1]),replayed_slack=float(debt[idx]),
                    worst_from=int(self.I[idx]),worst_to=int(self.J[idx]),worst_cost=float(cost[idx]))
        if lp.x[-1]>1.e-7:return None,rec
        return z.reshape(len(self.t),self.n),rec


class AngularInverse:
    def __init__(self,chart):
        self.chart=chart;self.left=chart.left;self.right=chart.right;self.span=chart.span
        top=1+sum(int(k)*max(abs(chart.ac[:,i])) for i,k in enumerate(chart.radial.freq))
        self.floor=1/float(top)
    def at(self,t,p):
        t,p=np.broadcast_arrays(t,p);t,p=t.ravel(),p.ravel()
        tr=self.chart;u=np.clip((t-tr.left)/tr.span,0,1);weights=tr.sp(u)
        active=(t>tr.left)&(t<tr.right);weights[~active]=0.
        amp=np.sum(abs(weights),axis=1);l=p-amp-1.e-12;r=p+amp+1.e-12
        x=p.copy();fr=tr.radial.freq;sg=tr.radial.sine
        for _ in range(32):
            f=x+np.einsum('ij,ij->i',weights,angular(x,fr,sg,0))-p
            if np.max(abs(f))<2.e-13:break
            der=1+np.einsum('ij,ij->i',weights,angular(x,fr,sg,1))
            l=np.where(f<0,x,l);r=np.where(f>=0,x,r);candidate=x-f/der
            x=np.where((candidate>=l)&(candidate<=r),candidate,(l+r)/2)
        dst=np.column_stack((t,x));back,J,H=tr.at(t,x);B=np.linalg.inv(J)
        if np.max(abs(back[:,1]-p))>1.e-9:raise ArithmeticError('angle cone inverse failed label replay')
        HH=-np.einsum('nia,nabc,nbj,nck->nijk',B,H,B,B,optimize=True)
        return dst,B,HH


def smooth(graph,table,modes=6):
    x=(graph.t-LEFT)/SPAN
    breaks=np.unique(np.r_[np.linspace(0.,1.,29),.0015,.004,.009,.016,.026,.04,.064,.1,.15,.22,.88,.94,.975,.99,.997])
    knots=np.r_[[0.]*3,breaks,[1.]*3];cols=BSpline(knots,np.eye(len(knots)-4)[:,4:-4],3)
    f=np.r_[0,np.repeat(np.arange(1,modes+1),2)];s=np.r_[False,np.tile([False,True],modes)]
    harmonics=np.linalg.lstsq(angular(graph.p,f,s,0),table.T,rcond=1.e-10)[0].T
    A=cols(x);d2=cols(np.linspace(.001,.999,90),nu=2)
    for bend in (.00003,.00018):
        co=np.linalg.lstsq(np.vstack((A,bend*d2)),np.vstack((harmonics,np.zeros((len(d2),len(f))))),rcond=1.e-9)[0]
        for scale in (1.,.65,.36,.18,.07):
            try:c=NormalMap(LEFT,RIGHT,knots,np.zeros_like(co),scale*co)
            except ValueError:continue
            yield AngularInverse(c),dict(inverse_scale=scale,fit_bending=bend,degree=modes)

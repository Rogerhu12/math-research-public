"""Move the angular curvature of a closed wide turning field using one positive reciprocal-radius graph."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
import r938_choose_the_actual_nonround_cap_height_and_cut_from_bounded_turning_fields_on_an_earlier_wide_shoulder as parent
from r938_bound_the_complete_wide_surface_by_an_origin_ball_with_a_positive_horizontal_radius_and_two_unchanged_hard_rims import Controls,cartesian,cylindrical,product,inverse

def grid_knots(k):
    k=np.asarray(k,dtype=float)
    if np.any(np.diff(k)<=0) or k[0]!=0 or k[-1]!=1:
        raise ValueError('Invalid positive averaging partition')
    return np.r_[np.repeat(k[0],5),k,np.repeat(k[-1],5)]

class Average:
    """Nonnegative Fejer and radial B-spline weights average the reciprocal radius."""
    def __init__(self,world,options):
        self.world=world
        self.controls=Controls(options['free_knots'],options['angular_degree'])
        self.spec=options['targets'];self.count=len(self.spec);self.size=self.controls.size*self.count
        self.xbasis=grid_knots(options['averaging_knots'])
        n=len(self.xbasis)-6
        greville=np.array([self.xbasis[i+1:i+6].mean() for i in range(n)])
        M=options['averaging_angles'];phi=np.arange(M)*2*np.pi/M
        radius=np.stack([cylindrical(world.evaluated(np.full(M,t),phi),phi)[0][0] for t in greville])
        if np.min(radius)<=0 or max(p[0] for p in self.spec)>=M/2:raise ValueError('Angular averaging inputs out of range')
        q=1/radius
        # The discrete Fejer kernel sums to one at every angle, including between the source labels.
        coefficients=np.fft.rfft(q,axis=1)/M
        self.bank=[]
        for degree,scale in self.spec:
            if int(degree)!=degree or degree<0 or scale<=0:raise ValueError('A positive angular target is required')
            k=np.arange(int(degree)+1);f=coefficients[:,:len(k)]*scale*(1-k/(degree+1))
            f[:,1:]*=2
            self.bank.append((k,BSpline(self.xbasis,f,5,extrapolate=False)))
        self.raw_min=float(q.min());self.raw_max=float(q.max())
    def prepare(self,x,phi,cols=True):
        # Each paired call uses the same underlying mathematical surface at all six derivative orders.
        x,phi=np.broadcast_arrays(x,phi);f=self.world.evaluated(x,phi)
        r,z,er,et=cylindrical(f,phi);source=inverse(r)
        B=self.controls.columns(x,phi)
        targets=[]
        for k,spline in self.bank:
            wave=np.exp(1j*phi[:,None]*k)
            Q=np.stack([np.sum(spline(x,nu=i)*wave*(1j*k)**j,axis=1).real
                        for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])
            targets.append(np.moveaxis(product((Q-source)[:,None,:],np.moveaxis(B,1,0)),0,1))
        return source,np.concatenate(targets),z,er,et
    def evaluate(self,data,c,der=False):
        source,G,z,er,et=data
        c=np.asarray(c);simplex=c.reshape(self.count,-1)
        if np.min(c)<-2e-12 or np.max(simplex.sum(axis=0))>1+2e-12:raise ValueError('A positive angular mixing simplex was crossed')
        q=source+np.tensordot(c,G,axes=1)
        if np.any(q[0]<=0):raise ValueError('The physical reciprocal radius became nonpositive')
        R=inverse(q);X=cartesian(R,er,et);X[:,:,2]=z
        if not der:return X
        dR=np.moveaxis(product(-product(R,R)[:,None,:],np.moveaxis(G,1,0)),0,1)
        return X,cartesian(dR,er,et)
    def out(self,x,phi,c):
        return self.evaluate(self.prepare(x,phi),c)

class Site:
    def __init__(self,fit,x,u,material=False):
        self.fit=fit;self.ts=x;self.angles=u;self.maps=[];self.parts=[];self._c=None;self._basis=None
        for i in x:
            t=np.full_like(u,i)
            if material:
                a,b=parent.build.material_coordinates(fit.world,t,u);self.maps.append((a,b));self.parts.append(fit.prepare(a[0],b[0]))
            else:self.parts.append(fit.prepare(t,u))
    def field(self,c):
        if self._c is None or not np.array_equal(c,self._c):
            self._c=np.array(c);self._basis=None
        F=[]
        for j,part in enumerate(self.parts):
            f=self.fit.evaluate(part,c)
            F.append(parent.pull(f,*self.maps[j]) if self.maps else f)
        return np.stack(F,axis=1)
    @property
    def basis(self):
        if self._basis is None:
            rows=[]
            for j,part in enumerate(self.parts):
                _,v=self.fit.evaluate(part,self._c,True)
                if self.maps:v=np.stack([parent.pull(a,*self.maps[j]) for a in v])
                rows.append(v)
            self._basis=np.stack(rows,axis=2)
        return self._basis
    def jacobian(self):
        a,b=np.moveaxis(np.asarray(self.maps),1,0)
        return float(np.min(a[:,1]*b[:,2]-a[:,2]*b[:,1]))

def horizontal_rows(f,g,radius,dr):
    # Hold world height fixed as the azimuth changes. The height curve has physical tangent U+hT.
    T,U,tt,tu,uu=f[1:];h=-U[:,2]/T[:,2]
    V=U+h[:,None]*T;S=uu+2*h[:,None]*tu+h[:,None]**2*tt
    A=np.cross(U,T);area=np.linalg.norm(A,axis=1);N=A/area[:,None];speed2=np.einsum('ni,ni->n',V,V)
    k=np.einsum('ni,ni->n',N,S)/speed2
    if g is None:return k,None
    dT,dU,dtt,dtu,duu=np.moveaxis(g[:,1:],0,1)
    dA=np.cross(dU,T)+np.cross(U,dT)
    dN=(dA-N*np.einsum('cni,ni->cn',dA,N)[:,:,None])/area[None,:,None]
    dV=dU+h[:,None]*dT;dS=duu+2*h[:,None]*dtu+h[:,None]**2*dtt
    dk=(np.einsum('cni,ni->cn',dN,S)+np.einsum('cni,ni->cn',dS,N)-2*k*np.einsum('cni,ni->cn',dV,V))/speed2
    return k,radius*dk+dr[:,None]*k

def direction(c,site,mark,hard,k0,profile,state,opts):
    old=parent.old;w,sp=old.stats(site,c,hard,k0,True);_,mr=old.metric(mark,c,profile,state,True)
    f,g,rows,balls,rad=sp;bd=parent.diam.Budget(f,g,hard,0)
    k,dk=horizontal_rows(f,g,rad,bd.dr)
    for sign in (-1,1):
        ids=np.argsort(-sign*k)[:120]
        rows.extend((rad*k[i]*sign,sign*dk[:,i]) for i in ids)
    e,J=mr;n=len(c);p=n+3;A=[];b=[]
    def add(vals,d,i):
        B=np.zeros((len(vals),p));B[:,:n]=d;B[:,n+i]=-1;A.append(B);b.append(-np.asarray(vals))
    v,d=zip(*rows);add(v,np.stack(d),0)
    if balls:
        v,d=zip(*balls);add(1+6*np.asarray(v),6*np.stack(d),1)
    for sign in (-1,1):
        v=e.ravel()*sign;ix=np.argsort(-v)[:480];add(v[ix],sign*J.reshape(-1,n)[ix],2)
    trust=parent.diam.trust_rows(f,g,opts['trust'],opts['trust_rows'])
    A.extend((np.pad(trust,((0,0),(0,3))),np.pad(-trust,((0,0),(0,3)))));b.extend((np.ones(len(trust)),np.ones(len(trust))))
    size=site.fit.controls.size;I=np.tile(np.eye(size),(1,site.fit.count))
    A.append(np.pad(I,((0,0),(0,3))));b.append(1-I@c)
    limit=opts['limit'];bounds=[(max(-limit,-float(t)),min(limit,1-float(t))) for t in c]+[(0,None),(1,None),(0,None)]
    sol=linprog(np.r_[np.zeros(n),opts['weights']],A_ub=np.vstack(A),b_ub=np.concatenate(b),bounds=bounds,method='highs')
    if not sol.success:raise ArithmeticError(sol.message)
    ds=sol.x[:n];jet,frac=parent.diam.fit.trust(f,np.tensordot(ds,g,axes=1),opts['trust'])
    return ds*frac,dict(rows=sum(map(len,b)),columns=n,epigraph=sol.x[n:].tolist(),jet=jet,trust_scale=float(frac),
                        horizontal_peak=float(abs(k).max()),simplex_margin=float(np.min(1-I@(c+ds*frac))))

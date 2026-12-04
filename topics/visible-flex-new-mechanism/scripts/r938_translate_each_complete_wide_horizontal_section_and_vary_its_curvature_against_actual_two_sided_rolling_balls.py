"""Translate entire horizontal sections while varying their curvature radii independently inside the same clamped support."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.spatial import cKDTree
from scipy.spatial.distance import cdist
from scipy.optimize import linprog
import r938_build_an_entire_wide_support_from_positive_horizontal_curvature_controls_and_the_original_donor_jets as green
import r938_minimize_the_actual_wide_support_bends_inside_positive_horizontal_curvature_controls as bending
import r938_develop_one_wide_surface_from_a_horizontal_support_under_both_principal_curvature_cones_and_intermediate_rim_distances as spatial

class Translated:
    def __init__(self,primitive,shift,knots,angles):
        self.p=primitive;self.shift=np.asarray(shift);self.mfull=primitive.m
        self.lo=type('Edge',(),{'z':primitive.lo})();self.hi=type('Edge',(),{'z':primitive.hi})()
        self.span=primitive.hi-primitive.lo;self.t=np.r_[np.zeros(6),knots,np.ones(6)]
        self.b=BSpline(self.t,np.eye(len(self.t)-6)[:,3:-3],5)
        self.opt=np.zeros((len(knots),angles+2));self.n=self.opt.size
        self.F=np.zeros((angles+2,len(self.mfull)),complex);self.F[0,1]=1;self.F[1,1]=-1j
        # The first angular harmonic translates the complete level. The remaining columns modify rho.
        self.F[2:,0]=1/angles
        for k in range(1,angles):
            self.F[2:,2*k]=2*(1-k/angles)*np.exp(-2j*np.pi*k*np.arange(angles)/angles)/(angles*(1-4*k*k))
        self.ref=self.opt@self.F
    def radial(self,z,d):
        x=(z-self.lo.z)/self.span
        return self.b(x,d)/self.span**d
    def centered(self,z,d):
        z=np.asarray(z);x=(z-self.lo.z)/self.span
        A=self.p.coefficients_at(z)[d].copy()
        f=(x**3*(10+x*(-15+6*x)),30*(x*(1-x))**2,60*x*(1-x)*(1-2*x))[d]/self.span**d
        A[:,1]+=f*(self.shift[0]-1j*self.shift[1]);return A
    def radial_coefficients(self,z,d):return self.centered(z,d)+self.radial(z,d)@self.ref
    def freeze(self,c):
        self.opt=np.array(c).reshape(self.opt.shape);self.ref=self.opt@self.F
    def field(self,z,phi,c=None,paired=False):
        A=[self.radial_coefficients(z,i) for i in range(3)]
        W=[green.waves(self.mfull,phi,i) for i in range(3)]
        if paired:return np.array([np.einsum('im,mi->i',A[d],W[j]).real for d,j in spatial.jets])
        return np.array([(A[d]@W[j]).real for d,j in spatial.jets])
    def table(self,z,u):
        W=[green.waves(self.mfull,u,i) for i in range(3)];B=[self.radial(z,i) for i in range(3)]
        X=[self.centered(z,i) for i in range(3)]
        base=np.array([(X[d]@W[j]).real for d,j in spatial.jets])
        D=np.array([np.einsum('zr,uf->zurf',B[d],(self.F@W[j]).real.T).reshape(len(z),len(u),self.n) for d,j in spatial.jets])
        return base,D

def chain(rings,r):
    hist=[];cost=np.zeros(len(rings[0]))
    for a,b in zip(rings,rings[1:]):
        d=cdist(a,b)/(2*r);t=np.where(d<1,2*r*np.arcsin(np.minimum(d,1)),np.inf)+cost[:,None]
        ids=np.argmin(t,axis=0);cost=t[ids,np.arange(len(b))];hist.append(ids)
    j=int(cost.argmin());path=[j]
    if not np.isfinite(cost[j]):return None,[]
    for row in hist[::-1]:path.append(int(row[path[-1]]))
    return float(cost[j]),path[::-1]

def optimize(model,ends,fixed,L,H,floor,opt):
    n=model.n;r=H/5;nr=opt['z'];na=opt['angles'];off=.271
    base_axis=np.linspace(0,1,nr);z=model.lo.z+model.span*base_axis
    u=2*np.pi*(np.arange(na)+off)/na;base,D=model.table(z,u)
    er=np.column_stack((np.cos(u),np.sin(u),np.zeros(na)));et=np.column_stack((-np.sin(u),np.cos(u),np.zeros(na)))
    cols=(D[0][...,None]*er[None,:,None,:]+D[2][...,None]*et[None,:,None,:]).reshape(-1,n,3)
    cut=opt['active'];rv=opt['trust']
    move=min(.105,max(.0,(floor-np.linalg.norm(model.shift)-.007)/2.5))
    if move<.001:raise ValueError('The positive horizontal support budget is too narrow for the proposed translations')
    limits=np.full(model.opt.shape,min(.105,move));limits[:,:2]=min(.082,move)
    limits=limits.ravel();cur=np.zeros(n)
    levels=np.unique(np.round(np.linspace(0,nr-1,opt['path_layers'])).astype(int))
    mirror=np.array([1.,1.,-1.]);sc=fixed[0];sn=fixed[1]
    def grade(c,with_der=False):
        hh=base+D@c;g,X,N=spatial.measures(hh,u,z,r);peaks=bending.bend(hh,D if with_der else None)
        v=hh[1];aa=np.hypot(1.,v);flat=X.reshape(-1,3);normal=N.reshape(-1,3);nm=len(flat)
        WX=np.vstack((flat,sc));WN=np.vstack((normal,sn));ns=len(WX);WX=np.vstack((WX,WX*mirror));WN=np.vstack((WN,WN*mirror))
        tree=cKDTree(WX);rows=[];bals=[]
        if with_der:
            wz=er[None]*v[...,None];wz[:,:,2]=1
            dN=(-wz[:,:,None,:]*D[1][...,None]/aa[:,:,None,None]**3).reshape(-1,n,3)
        def column(arr,i):
            k=i%ns
            if k>=nm:return np.zeros((n,3))
            return arr[k]*(mirror if i>=ns else 1.)
        for sg in (-1,1):
            cen=WX+sg*r*WN;dist,ids=tree.query(cen,k=2);nodes=np.arange(len(WX));ix=np.where(ids[:,0]==nodes,1,0)
            dt=dist[nodes,ix];near=ids[nodes,ix];q=1-dt/r;bals.append(float(q.max()))
            if with_der:
                used=set()
                for i in np.argsort(q)[::-1]:
                    j=near[i];key=(i%ns,j%ns,i//ns==j//ns)
                    if key in used or dt[i]<1e-10 or (i%ns>=nm and j%ns>=nm):continue
                    used.add(key);dr=(WX[j]-cen[i])/dt[i]
                    a=(column(cols,i)-column(cols,j)+sg*r*column(dN,i))@dr/r
                    rows.append((a,q[i],2)); 
                    if len(used)>=cut:break
        seq=[ends[0],*[X[k] for k in levels],ends[1]];length,path=chain(seq,r);short=0 if length is None else max(0.,L-length)
        if with_der:
            for K,J in peaks:
                ix=np.argsort(abs(K).ravel())[-cut:]
                for j in ix:rows.append((np.sign(K.ravel()[j])*r*J.reshape(-1,n)[j],abs(K.ravel()[j])*r-1,0))
            norms=np.linalg.norm(flat,axis=1)
            for j in np.argsort(norms)[-cut:]:rows.append((cols[j]@(flat[j]/norms[j]),norms[j]-5*r,3))
            if length is not None:
                grad=np.zeros(n)
                for k in range(len(seq)-1):
                    ix,iy=path[k:k+2];sep=seq[k+1][iy]-seq[k][ix];d=np.linalg.norm(sep)
                    if d<1e-13:continue
                    du=sep/d/np.sqrt(1-(d/(2*r))**2)
                    if k<len(levels):grad+=cols[levels[k]*na+iy]@du
                    if k>0:grad-=cols[levels[k-1]*na+ix]@du
                rows.append((-grad,L-length,1))
        score=np.log1p(r*g['k'])+opt['length_weight']*short+opt['ball_weight']*max(0.,*bals)+4*max(0.,g['radius']-5*r)
        report=dict(k=g['k'],rho=g['rho_min'],R=g['radius'],tested_radius=r,ball_violation=bals,short_chain=length,
                    short_chain_points=[] if not path else [seq[i][j].tolist() for i,j in enumerate(path)],score=score)
        return rows,report
    _,before=grade(cur);trace=[]
    for step,weights in enumerate(opt['schedule']):
        rows,at=grade(cur,True);A=np.zeros((len(rows),n+4));rhs=np.empty(len(rows))
        for k,(grad,val,grp) in enumerate(rows):A[k,:n]=grad;A[k,n+grp]=-1;rhs[k]=-val
        trust=rv*(1 if step%2==0 else .70);lb=np.maximum(-trust,-limits-cur);ub=np.minimum(trust,limits-cur)
        lp=linprog(np.r_[np.zeros(n),weights],A_ub=A,b_ub=rhs,bounds=list(zip(lb,ub))+[(0,None)]*4,method='highs')
        if not lp.success:trace.append(dict(step=step,issue=lp.message));continue
        trials=[]
        for amp in opt['amplitudes']:
            y=cur+amp*lp.x[:n];_,m=grade(y);trials.append((m['score'],amp,y,m))
        best=min(trials,key=lambda t:t[0]);accepted=best[0]<at['score']-1e-9
        if accepted:cur=best[2]
        trace.append(dict(step=step,accepted=bool(accepted),amp=best[1],obj=float(lp.fun),trials=[x[3] for x in trials]))
    return cur,dict(initial=before,final=grade(cur)[1],steps=trace,free_control_limit=float(move),columns=n)

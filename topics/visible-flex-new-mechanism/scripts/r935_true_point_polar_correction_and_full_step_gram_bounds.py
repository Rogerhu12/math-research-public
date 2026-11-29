"""Finite full-step Gram bounds for Cartesian shape and exact local point-polar correction."""
import numpy as np
from scipy.optimize import linprog
from r935_postregistered_shell_and_clamped_spatial_jets import AXES,scalars,column,bound
from r885_complete_named_scientific_operands import aid

def dot(A,B):return np.einsum('nik,njk->nij',A,B,optimize=True)


class Grid:
    def __init__(self,S,O,phases):
        self.observer=O
        angles=np.unique(np.remainder(np.concatenate([O.p+b for b in phases]),2*np.pi))
        ys,ps=np.meshgrid(O.y,angles,indexing='ij')
        self.y=ys.ravel();self.p=ps.ravel();self.shape=ys.shape
        self.phases=list(map(float,phases))
        self.phase_columns=[np.searchsorted(angles,np.remainder(O.p+b,2*np.pi)) for b in phases]
        self.angular_weights=(np.remainder(np.roll(angles,-1)-angles,2*np.pi)+
                              np.remainder(angles-np.roll(angles,1),2*np.pi))/(4*np.pi)
        src=S.orbit(ys,ps,0.)['six'].reshape(-1,6,3)
        self.actual=src[:,1:3,:]
        ref=S.base.reference(O.y)['M']
        self.L=np.repeat(np.linalg.cholesky(ref),len(angles),axis=0)
        self.mass=np.sqrt(np.linalg.det(ref));self.radial_weights=O.wy
        self.B=np.linalg.solve(self.L,self.actual)
        if not np.isfinite(self.B).all():raise ArithmeticError('nonfinite measured tangent')
        self.key=[S.base.tag(),O.id,list(phases)]
        self.book=S.book

    def collect(self,labels):
        def one(l):
            def make():
                a=column(l,self.y,self.p)[:,1:3,:]
                return np.linalg.solve(self.L,a)
            return self.book.unit('clamped_registered_shape_column_in_the_one_frozen_metric',[self.key,l],make)
        return np.stack([one(l) for l in labels],axis=-1)

    def report(self,B=None):
        if B is None:B=self.B
        C=dot(B,B)
        eig=np.linalg.eigvalsh(C)
        err=eig-1.;ix=np.unravel_index(np.abs(err).argmax(),err.shape);i=int(ix[0])
        relative_area=np.sqrt(np.maximum(0.,eig[:,0]*eig[:,1])).reshape(self.shape)
        physical_mass=self.mass*self.radial_weights
        numerator=float(np.sum((physical_mass[:,None]*relative_area)*self.angular_weights[None,:]))
        denominator=float(np.sum(physical_mass))
        per_phase=[]
        for beta,phase_index in zip(self.phases,self.phase_columns,strict=True):
            values=err.reshape(*self.shape,2)[:,phase_index]
            ii,jj,ss=np.unravel_index(abs(values).argmax(),values.shape)
            point=ii*self.shape[1]+phase_index[jj]
            per_phase.append(dict(beta=beta,eta=float(abs(values[ii,jj,ss])),
                y=float(self.y[point]),actual_orbit_angle=float(self.p[point])))
        at=self.L[i]@C[i]@self.L[i].T;material=self.L[i]@self.L[i].T
        loc_matrix=dict(G=at.tolist(),M=material.tolist(),relative_spectrum=eig[i].tolist())
        C[:,0,0]-=1.;C[:,1,1]-=1.
        return dict(phase_maxima=per_phase,relative_area_range=[float(relative_area.min()),float(relative_area.max())],
                    measured_area_ratio=numerator/denominator,physical_at_worst=loc_matrix,eta=float(abs(err[ix])),signed_peak=float(err[ix]),minimum=float(eig[:,0].min()),
                    linewidth=float(np.sqrt(np.mean(np.sum(C*C,axis=(1,2))))),
                    location=[float(self.y[i]),float(self.p[i])],samples=len(self.y))


def choose_centers(grids,maxpoints,sy,sp,normal=True):
    rows=[]
    for G in grids:
        vals=np.linalg.eigvalsh(dot(G.B,G.B))
        cap=np.maximum(abs(vals[:,0]-1),abs(vals[:,1]-1))
        rows.extend((float(cap[j]),G,int(j)) for j in np.argsort(cap)[::-1][:min(len(cap),360)])
    rows.sort(key=lambda r:-r[0])
    labels=[];coeff=[];points=[]
    for error,G,j in rows:
        y,p=float(G.y[j]),float(G.p[j])
        w=min(sy,.8*y,.8*(1.-y))
        if w<1e-7:continue
        if any(abs(y-c['y'])<w+c['width_y'] and abs(np.arctan2(np.sin(p-c['p']),np.cos(p-c['p'])))<sp+c['width_p'] for c in points):
            continue
        B=G.B[j];ev,U=np.linalg.eigh(B@B.T)
        if ev[0]<=0:continue
        target=G.L[j]@((U*(1./np.sqrt(ev)))@U.T)@B
        delta=target-G.actual[j]
        normal_dir=np.cross(*G.actual[j]);normal_dir=normal_dir/np.linalg.norm(normal_dir)
        prefix=('patch',y,p,w,sp)
        for i,k in enumerate(('y','a')):
            for j0,axis in enumerate(AXES):
                labels.append((*prefix,k,axis));coeff.append(float(delta[i,j0]))
        if normal:
            for kind in ('normal','yy','ya','aa'):
                labels.append((*prefix,kind,tuple(map(float,normal_dir))));coeff.append(0.)
        points.append(dict(y=y,p=p,width_y=w,width_p=sp,parent_relative_spectrum=ev.tolist(),
                           true_polar_change=delta.tolist(),error=error))
        if len(points)>=maxpoints:break
    return labels,np.asarray(coeff),points


def evaluate(B,U,v):
    change=np.einsum('nijk,k->nij',U,v,optimize=True)
    D=B+change
    base=dot(B,B);mixed=dot(B,change)
    low=base+mixed+mixed.swapaxes(1,2)
    high=dot(D,D)
    upper,up=np.linalg.eigh(high);lower,down=np.linalg.eigh(low)
    actual=np.linalg.eigvalsh(high)
    return dict(upper=upper[:,1]-1,lower=1.-lower[:,0],up=up[:,:,1],down=down[:,:,0],
                actual=float(np.max(abs(actual-1.))),mse=float(np.mean((actual-1.)**2)),
                feasible=float(max(np.max(upper[:,1]-1),np.max(1.-lower[:,0]))),D=D)


def cuts(B,U,v,data,index,sign):
    z=data['up' if sign==1 else 'down'][index]
    tangent=data['D'][index] if sign==1 else B[index]
    left=np.einsum('ni,nij->nj',z,tangent)
    cols=2*sign*np.einsum('nj,ni,nijk->nk',left,z,U[index],optimize=True)
    error=data['upper' if sign==1 else 'lower'][index]
    return np.column_stack((cols,-np.ones(len(index)))),cols@v-error


def bundle(B,U,widths,iterations,batch,tolerance,stop):
    if not np.isfinite(U).all() or not np.isfinite(widths).all() or min(widths)<=0:
        raise ArithmeticError('invalid complete shape model')
    columns=U*widths[None,None,None,:];n=U.shape[-1];v=np.zeros(n)
    readings=evaluate(B,columns,v)
    before=readings['feasible'];best_v=v.copy();best=before
    best_true=v.copy();best_metric=readings['actual']
    rows=[];rhs=[];history=[];lower=0.
    for iteration in range(iterations):
        for sign in (1,-1):
            scores=readings['upper' if sign==1 else 'lower']
            active=np.flatnonzero(scores>lower+tolerance) if iteration else np.arange(len(scores))
            if not len(active):continue
            if len(active)>batch:
                chosen=np.argpartition(scores[active],-batch)[-batch:];active=active[chosen]
            A,b=cuts(B,columns,v,readings,active,sign)
            rows.append(A);rhs.append(b)
        if not rows:break
        res=linprog(np.r_[np.zeros(n),1.],A_ub=np.concatenate(rows),b_ub=np.concatenate(rhs),
                    bounds=[(-1.,1.)]*n+[(0.,before+max(tolerance,1e-12))],method='highs')
        if not res.success:
            history.append(dict(iteration=iteration,message=str(res.message)));break
        v=res.x[:-1];lower=float(res.x[-1]);readings=evaluate(B,columns,v)
        eta=readings['feasible'];actual=readings['actual']
        if eta<best:best_v,best=v.copy(),eta
        if actual<best_metric:best_true,best_metric=v.copy(),actual
        history.append(dict(iteration=iteration,relaxed_lower=lower,majorant_upper=eta,
                            actual_full_step=actual,best_majorant=best,cut_count=sum(map(len,rhs))))
        if best-lower<=tolerance or stop():break
    return [(best_v*widths,'convex-majorant'),(best_true*widths,'measured-true-Gram')],history


def conditioned_widths(U,nominal,limit):
    # Independent trust widths bound the linear tangent increment contributed
    # by each single spatial column at the actual points of both grids.
    peak=np.sqrt(np.sum(U*U,axis=(1,2))).max(axis=0)
    return np.minimum(nominal,limit/np.maximum(peak,1e-14))


def damped(B,U,w):
    g=dot(B,B);g[:,0,0]-=1;g[:,1,1]-=1
    C=np.einsum('nix,njxk->nijk',B,U,optimize=True)
    D=C+C.swapaxes(1,2)
    J=np.stack((D[:,0,0],np.sqrt(2.)*D[:,0,1],D[:,1,1]),axis=1).reshape(-1,U.shape[-1])
    r=np.column_stack((g[:,0,0],np.sqrt(2.)*g[:,0,1],g[:,1,1])).ravel()
    left,s,right=np.linalg.svd(J*w,full_matrices=False)
    if not len(s) or s[0]<=0:raise ArithmeticError('rank zero true Gram derivative')
    ridge=.002*s[0];v=-right.T@((s/(s*s+ridge**2))*(left.T@r))
    return w*v/max(1.,float(np.max(abs(v)))),s,J,r

"""Locate the raw rolling-ball peaks and evaluate small physical chords by integrating the true world derivatives."""
from pathlib import Path
import json
import sys
import numpy as np
from scipy.spatial import cKDTree
from r940_change_the_actual_initial_cap_and_every_time_by_spatially_integrable_common_rotated_loads_and_remeasure_the_new_induced_metric import Bank,Registered,report
from r940_repair_the_between_time_curvature_extremum_of_the_actual_forward_cap_with_compact_gauss_product_balanced_normal_hessians import time_weight,field
from r940_evaluate_the_actual_six_registered_position_derivatives_after_connecting_both_macro_cap_world_segments import hessian,disk_jets,normalized
from r940_install_the_actual_initial_third_waist_jet_on_every_phase_of_the_same_frozen_metric_cap_movie import raw,HALF,TAU

def dots(a,b):return np.einsum('...i,...i->...',a,b)

class Patched:
    def __init__(self,reg,aux):
        self.reg=reg
        self.loads=report(aux,'actual-local-curvature-repair-of-the-registered-forward-cap.json')['loads']
        self.begin=reg.S.T
        self.scale=None
    def value(self,t,y,u,patched):
        r=self.reg;X=r.evaluate(t,y,u)
        if not patched or t<=self.begin:return X
        z,B,g=r.Z.ch.fields(y,u);c=r.scale*r.Z.coeff(t);v=B@c
        Y=np.maximum(0,y-2*dots(z,v)-dots(v,v))
        U=u+np.arctan2(z[:,0]*v[:,1]-z[:,1]*v[:,0],dots(z,z+v))
        site=r.Z.sample(Y,U);inc=np.zeros_like(X)
        for h in self.loads:inc+=time_weight(t,self.begin,h['t'],h['fall'])*field(site,h)
        ds,T,H=site.Q.disk(inc);J=np.eye(2)+g@c;A=hessian(r.Z.ch,y,z)@c
        Hnew=np.einsum('nai,nijk,nbj->nabk',J,H,J,optimize=True)+np.einsum('nabj,njk->nabk',A,T)
        P=r.S.patch(y,u)
        _,p,q,xx,xy,yy=disk_jets(P.sites,r.S.world.d,slice(None))
        return X+normalized(ds,J@T,Hnew,np.stack((p,q),axis=1),np.stack((xx,xy,yy),axis=1))
    def seam(self,t):
        u=np.linspace(0.,TAU,12,endpoint=False);y=np.zeros_like(u)
        q=self.reg.S.patch(y,u)
        X=raw(q.sites.w,self.reg.evaluate(t,y,u))
        a=X[0,1,2]
        if a<=0 or abs(X[:,1]-np.array([0.,0.,a])).max()>2e-10:raise ArithmeticError(('true waist axial tangent',t,a,X[:,1]))
        return a
    def directional(self,t,l,u,dl,du,patched,scale):
        X1=np.zeros((len(u),3));X2=X1.copy()
        for sign in (-1,0,1):
            if sign==0:ids=np.flatnonzero(abs(l)<=HALF)
            else:ids=np.flatnonzero(sign*l>HALF)
            if not len(ids):continue
            y=np.zeros(len(ids)) if sign==0 else (sign*l[ids]-HALF)/scale
            q=self.reg.S.patch(y,u[ids])
            X=raw(q.sites.w,self.value(t,y,u[ids],patched))
            if sign==0:
                qdu=du[ids,None]
                X1[ids]=qdu*X[:,2];X1[ids,2]=dl[ids];X2[ids]=qdu*qdu*X[:,5];X2[ids,2]=0
            else:
                dy=sign*dl[ids,None]/scale;qdu=du[ids,None]
                mirror=np.array([1,1,sign])
                X1[ids]=(dy*X[:,1]+qdu*X[:,2])*mirror
                X2[ids]=(dy**2*X[:,3]+2*dy*qdu*X[:,4]+qdu**2*X[:,5])*mirror
        return X1,X2

def pointset(z,y,u,scale):
    X=z[:,0];N=np.cross(z[:,1],z[:,2]);N/=np.linalg.norm(N,axis=1)[:,None]
    if np.median(dots(X,N))<0:N*=-1
    ids=np.arange(0,len(z),4);P=X[ids];n=N[ids];rim=np.flatnonzero(abs(X[:,2]-HALF)<1e-12)
    points=[P,P*np.array([1,1,-1])];normals=[n,n*[1,1,-1]]
    l=HALF+scale*y[ids];sites=[np.column_stack((l,u[ids])),np.column_stack((-l,u[ids]))]
    for depth in np.linspace(-HALF,HALF,9):
        points.append(np.column_stack((X[rim,:2],np.full(len(rim),depth))))
        normals.append(N[rim]);sites.append(np.column_stack((np.full(len(rim),depth),u[rim])))
    return np.concatenate(points),np.concatenate(normals),np.concatenate(sites)

def integrals(P,t,start,finish,N,sign,patched,scale,order):
    dl=finish[:,0]-start[:,0];du=finish[:,1]-start[:,1]
    du=np.where(du>np.pi,du-TAU,np.where(du<-np.pi,du+TAU,du))
    g,w=np.polynomial.legendre.leggauss(order)
    h=np.r_[np.zeros(len(dl)),np.ones(len(dl))].reshape(2,-1).T
    for k in (-HALF,HALF):
        cut=np.divide(k-start[:,0],dl,out=np.zeros_like(dl),where=dl!=0)
        h=np.column_stack((h,np.clip(cut,0,1)))
    cuts=np.sort(h,axis=1);d=np.zeros((len(dl),3));heights=np.zeros(len(dl))
    for a,b in zip(cuts[:,:-1].T,cuts[:,1:].T):
        ix=np.flatnonzero(b>a)
        for i in range(0,len(ix),max(1,144//order)):
            q=ix[i:i+max(1,144//order)]
            time=((a[q]+b[q])[:,None]+(b[q]-a[q])[:,None]*g)/2
            weights=(b[q]-a[q])[:,None]*w/2
            t1,t2=P.directional(t,(start[q,0,None]+dl[q,None]*time).ravel(),
                (start[q,1,None]+du[q,None]*time).ravel(),np.repeat(dl[q],order),np.repeat(du[q],order),patched,scale)
            shape=(len(q),order,3)
            d[q]+=np.einsum('nk,nki->ni',weights,t1.reshape(shape))
            heights[q]+=np.einsum('nk,nki,ni->n',weights*(1-time),t2.reshape(shape),N[q])
    norm=dots(d,d)
    return np.divide(2*(P.reg.S.world.D/10)*sign*heights,norm,out=np.zeros(len(dl)),where=norm>0)

def scan(P,t,z,y,u,scale,patched):
    X,N,q=pointset(z,y,u,scale);r=P.reg.S.world.D/10;tree=cKDTree(X)
    best=0.;far=0.;fixed=0.;pairs=0;identical=0;limit=0.;top=[]
    for sign in (-1,1):
        _,ids=tree.query(X+sign*r*N,k=10)
        d=X[ids]-X[:,None]
        dd=dots(d,d);ratio=2*r*sign*np.einsum('nki,ni->nk',d,N)/np.maximum(dd,1e-24)
        far_mask=dd>(7e-5)**2
        far=max(far,float(np.max(ratio,where=far_mask,initial=0.)))
        # Resolve every distinct near candidate, including raw ratios below the reporting threshold.
        rows,cols=np.nonzero(~far_mask);ends=ids[rows,cols]
        same=(q[rows,0]==q[ends,0])&((q[rows,1]-q[ends,1])%TAU==0)
        stable=np.zeros(len(rows));identical+=int(same.sum())
        active=np.flatnonzero(~same)
        if len(active):
            key=np.unique(np.column_stack((rows[active],ends[active])),axis=0,return_inverse=True)
            left,right=key[0].T
            coeff=[integrals(P,t,q[left],q[right],N[left],sign,patched,scale,n) for n in (4,8)]
            stable[active]=coeff[1][key[1]];pairs+=len(left)
            limit=max(limit,abs(coeff[1]-coeff[0]).max());fixed=max(fixed,float(stable.max()))
        corrected=ratio.copy();corrected[rows,cols]=stable
        for matrix in (ratio,corrected):
            i,j=np.unravel_index(np.argmax(matrix),matrix.shape);end=ids[i,j]
            top.append([float(ratio[i,j]),float(corrected[i,j]),float(np.sqrt(dd[i,j])),int(sign),q[i].tolist(),q[end].tolist()])
        best=max(best,float(ratio.max()))
    return dict(t=t,raw=float(best),far=float(far),stable=float(max(far,fixed)),small=pairs,
                coincident=identical,integration_change=float(limit),top=top)

def main(root,aux,out):
    out.mkdir(exist_ok=True)
    reg=Registered(root,aux);P=Patched(reg,aux);B=Bank(reg,49,67,19)
    raw_grid=[]
    for j,t in enumerate(B.ts):
        scale=P.seam(t);X,N,q=pointset(B.base[j],B.y,B.u,scale);tree=cKDTree(X);best=0.
        for sign in (-1,1):
            _,ids=tree.query(X+sign*(reg.S.world.D/10)*N,k=10);diff=X[ids]-X[:,None]
            ratio=2*(reg.S.world.D/10)*sign*np.einsum('nki,ni->nk',diff,N)/np.maximum(dots(diff,diff),1e-24)
            best=max(best,float(ratio.max()))
        raw_grid.append(best)
    print('ALL ORIGINAL REGISTERED BALL TABLE PEAKS',json.dumps(list(zip(B.ts.tolist(),raw_grid))),flush=True)
    worst=int(np.argmax(raw_grid))
    if abs(raw_grid[worst]-2.1512396138671512)>1e-7:raise ArithmeticError(('registered parent mismatch',raw_grid[worst]))
    output=[]
    choices=list(dict.fromkeys([worst,*np.argsort(raw_grid)[-4:][::-1].tolist(),len(B.ts)-1,int(np.argmin(abs(B.ts-.160194809375))),0]))
    for j in choices:
        t=B.ts[j];factor=P.seam(t)
        for patched in ((False,True) if t>reg.S.T else (False,)):
            if patched:
                X=np.concatenate([P.value(t,B.y[k:k+112],B.u[k:k+112],True) for k in range(0,len(B.y),112)])
            else:X=B.base[j]
            row=scan(P,float(t),X,B.y,B.u,factor,patched);row['patched']=patched
            output.append(row)
            print('LOCATED REGISTERED ROLLING CHORD',json.dumps(row),flush=True)
            (out/'actual-located-registered-spherical-ball-feet.json').write_text(json.dumps(output))
    print('WORST REGISTERED CHORD',json.dumps(max(output,key=lambda a:a['raw'])),flush=True)
    print('WORST RESOLVED CHORD',json.dumps(max(output,key=lambda a:a['stable'])),flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))

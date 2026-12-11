"""Whole closed-sphere spectra of outer parallel approximations, plus actual radial shape derivatives."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull,HalfspaceIntersection
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
from numba import njit
from r940_test_a_joint_area_and_mean_curvature_closure_with_the_true_retimed_material_roll import (
    Price,normal_bank,ClosedCarrier,load_single,bank_material)
from r940_enclose_the_actual_anisotropic_steiner_controls_on_finite_rolling_phase_intervals import Boundary
from r940_carry_the_full_rolling_material_two_frame_and_invert_resistant_rays_by_a_convex_kernel_and_ball_program import marked_direction


def unit(x):
    return x/np.linalg.norm(x,axis=-1)[...,None]


def sphere(level):
    a=(1+np.sqrt(5))/2;z=[]
    for i in (-1.,1.):
        for j in (-a,a):
            z.extend(([0,i,j],[j,0,i],[i,j,0]))
    v=unit(np.asarray(z));f=ConvexHull(v).simplices
    for _ in range(level):
        n=len(f);edges=np.concatenate((f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]))
        e,inv=np.unique(np.sort(edges,axis=1),axis=0,return_inverse=True)
        i,j,k=(inv+len(v)).reshape(3,n);x,y,z=f.T
        f=np.vstack((np.column_stack((x,i,k)),np.column_stack((i,y,j)),np.column_stack((k,j,z)),np.column_stack((i,j,k))))
        v=np.vstack((v,unit(v[e[:,0]]+v[e[:,1]])))
    out=np.einsum('ij,ij->i',np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]),v[f[:,0]])>0
    f[~out]=f[~out][:,[0,2,1]]
    return v,f


def raw_hull(B,P,h,y):
    a=P.cyl[:,:3];c=B.contour(np.arange(16384)*B.period/16384)[0]
    n=P.ns;dH=np.sqrt(h*h*(n[:,0]**2+n[:,2]**2)+y*y*n[:,1]**2)
    ns=np.vstack((a,n));hs=np.r_[np.max(c@a[:,[0,2]].T,axis=0)+B.period/32768+1e-7,np.minimum(P.sphere,P.hp+dH)]
    center=B.C3
    assert np.max(ns@center-hs)<-.001
    v=HalfspaceIntersection(np.c_[ns,-hs],center).intersections
    f=ConvexHull(v);p,q,z=v[f.simplices].transpose(1,0,2);s=np.cross(q-p,z-p);nrm=np.maximum((s*s).sum(axis=1)[:,None],1e-200)
    dual1=np.cross(z-p,s)/nrm;dual2=np.cross(s,q-p)/nrm
    ed=np.unique(np.sort(np.concatenate((f.simplices[:,[0,1]],f.simplices[:,[1,2]],f.simplices[:,[2,0]])),axis=1),axis=0)
    ev=v[ed[:,0]];dx=v[ed[:,1]]-ev;ll=(dx*dx).sum(axis=1);ok=ll>1e-23
    regular=nrm[:,0]>1e-20
    return tuple(np.ascontiguousarray(a) for a in [ns,hs,p[regular],dual1[regular],dual2[regular],f.equations[regular,:3],-f.equations[regular,3],ev[ok],dx[ok],ll[ok]])


@njit
def near(x,p,A,B,n,h,ed,v,ll):
    best=1e300;w=np.zeros(3)
    for i in range(len(h)):
        z=n[i,0]*x[0]+n[i,1]*x[1]+n[i,2]*x[2]-h[i]
        if z<0:continue
        a0=x[0]-p[i,0];a1=x[1]-p[i,1];a2=x[2]-p[i,2]
        u=a0*A[i,0]+a1*A[i,1]+a2*A[i,2];v0=a0*B[i,0]+a1*B[i,1]+a2*B[i,2]
        if u>=-1e-12 and v0>=-1e-12 and u+v0<=1+1e-12:
            return z*n[i]
    for i in range(len(ll)):
        d0=x[0]-ed[i,0];d1=x[1]-ed[i,1];d2=x[2]-ed[i,2]
        f=(d0*v[i,0]+d1*v[i,1]+d2*v[i,2])/ll[i];f=min(1.,max(0.,f))
        d0-=f*v[i,0];d1-=f*v[i,1];d2-=f*v[i,2];dd=d0*d0+d1*d1+d2*d2
        if dd<best:
            best=dd;w[0]=d0;w[1]=d1;w[2]=d2
    return w


@njit
def radial(arr,C,s,R,n0,h0,p,A,B,n,h,ed,v,ll):
    output=np.zeros(len(arr));worst=0.
    for i in range(len(arr)):
        u=arr[i];l=1e100;beta=0.
        for j in range(len(h0)):
            vj=n0[j,0]*u[0]+n0[j,1]*u[1]+n0[j,2]*u[2]
            if vj>0:
                cut=(h0[j]-n0[j,0]*C[0]-n0[j,1]*C[1]-n0[j,2]*C[2])/vj
                if cut<l:l=cut;beta=vj
        low=l;high=l+(R/s)/beta+1e-7;t=l+R/s
        for it in range(40):
            dx=near(C+t*u,p,A,B,n,h,ed,v,ll);d=np.sqrt(dx@dx);err=d-R/s
            if abs(err)<1e-10:break
            if err>0:high=t
            else:low=t
            angle=dx@u/max(d,1e-100);nxt=t-err/max(angle,1e-9)
            t=nxt if low<nxt<high else (low+high)/2
        if abs(err)>worst:worst=abs(err)
        output[i]=s*t
    return output,worst


def finite(x,u,f,k=6):
    n=len(x);a,b,c=x[f].transpose(1,0,2)
    raw=np.cross(b-a,c-a);norm=np.linalg.norm(raw,axis=1);A=norm/2;nn=raw/norm[:,None]
    assert np.all(np.einsum('ij,ij->i',nn,u[f[:,0]])>.02)
    grad=np.stack((np.cross(nn,c-b),np.cross(nn,a-c),np.cross(nn,b-a)),axis=1)/norm[:,None,None]
    rows=np.broadcast_to(f[:,:,None],(len(f),3,3)).ravel()
    cols=np.broadcast_to(f[:,None,:],(len(f),3,3)).ravel()
    K=coo_matrix(((A[:,None,None]*(grad@grad.transpose(0,2,1))).ravel(),(rows,cols)),shape=(n,n)).tocsr()
    M=coo_matrix(((A[:,None,None]*(np.ones((3,3))+np.eye(3))/12).ravel(),(rows,cols)),shape=(n,n)).tocsr()
    ev,U=eigsh(K,k=k+1,M=M,sigma=-.001,which='LM',v0=np.linspace(1,2,n),tol=4e-10)
    ind=np.argsort(ev)[1:];ev=ev[ind];U=U[:,ind];vol=A.sum();gA=np.zeros((n,3));D=np.zeros((k,n))
    for j in range(3):np.add.at(gA,f[:,j],A[:,None]*grad[:,j,:])
    AR=np.einsum('ij,ij->i',gA,u)
    for t,e in enumerate(ev):
        phi=U[:,t][f];v=np.einsum('ni,nij->nj',phi,grad);vv=(v*v).sum(axis=1)
        avg=((phi*phi).sum(axis=1)+phi[:,0]*phi[:,1]+phi[:,1]*phi[:,2]+phi[:,2]*phi[:,0])/6
        for j in range(3):
            zj=grad[:,j,:];g=A[:,None]*((vv-e*avg)[:,None]*zj-2*(zj*v).sum(axis=1)[:,None]*v)
            np.add.at(D[t],f[:,j],np.einsum('ij,ij->i',g,u[f[:,j]]))
    D=D/ev[:,None]+AR/vol
    fl=np.repeat(np.arange(len(f)),3);edges=f[:,[0,1,1,2,2,0]].reshape(-1,2)
    sort=np.argsort(np.min(edges,axis=1)*n+np.max(edges,axis=1));ev0=edges[sort[::2]];ev1=edges[sort[1::2]]
    assert np.all(ev0==ev1[:,::-1])
    i,j=ev0.T;d=x[j]-x[i];length=np.linalg.norm(d,axis=1);edge=d/length[:,None]
    a=nn[fl[sort[::2]]];b=nn[fl[sort[1::2]]];ang=np.arctan2(np.einsum('ij,ij->i',edge,np.cross(a,b)),np.einsum('ij,ij->i',a,b))
    mean=float(ang@length/2);gm=np.zeros((n,3))
    np.add.at(gm,i,-ang[:,None]*edge/2);np.add.at(gm,j,ang[:,None]*edge/2)
    return np.log(ev*vol),D,vol,mean,AR,np.einsum('ij,ij->i',u,gm)


def bump(p,c,r):
    return np.clip((p@c-np.cos(r))/(1-np.cos(r)),0.,1.)**4


def read_extra(d,j,v):
    if not d:return np.zeros(len(v))
    part=np.load(d[j]);c=part['center'];r=float(part['rad']);A=part['quadratic']
    h=.5*np.einsum('ni,ij,nj->n',v,A,v)*bump(v,c,r)
    for c,r,b in zip(part['other_centers'],part['other_radii'],part['coeff']):h+=b*bump(v,c,r)
    return h


def main():
    q=json.loads(Path(sys.argv[1]).read_text());geo=json.loads(Path(sys.argv[2]).read_text());ws=json.loads(Path(sys.argv[3]).read_text())['waists'];pg=load_single(sys.argv[4]);out=Path(sys.argv[5]);out.mkdir(parents=True,exist_ok=True)
    parent=Path(sys.argv[6]);extra=sorted(parent.rglob('physical-nonconvex-*.npz'))
    assert len(extra)==3, 'three physical nonconvex parents required'
    pg_files=sorted(parent.rglob('phase-*-complete-material-rays.npz'));assert len(pg_files)==3
    poly,_=bank_material(geo);curve=q['curve'];ori=np.array(Boundary(ws[pg['waist']],pg).waist['k'])
    pg['zero_based_curvature_changes']={str(i):float(v*curve[0]) for i,v in enumerate(ori)}
    pg.update(r=.955,rolling_background=dict(left=[curve[1]]*2,right=[curve[2]]*2,corner=[.00008,.00008]))
    B=ClosedCarrier(ws[pg['waist']],pg,0.);data=[];P0=None;rows=[]
    for res in q['meshes']:
        nd,lev=res;n=unit(normal_bank(nd).astype(float));u,face=sphere(lev);pbank=unit(normal_bank(42).astype(float));parts=[]
        for j,t in enumerate([0.,.5,1.]):
            phi=.86*(1-t);P=Price(B,poly,n,phi,3.77);h,y=q['axes'][j];A,M,E=P.moments(h,y)
            # Keep the original physical scales: only the approximation of the
            # inner kernel changes between the independent mesh resolutions.
            world=np.load(pg_files[j]);s=float(world['scale']);R=float(world['parallel']);assert np.allclose(world['center'],s*B.C3)
            raw=raw_hull(B,P,h,y);rho,miss=radial(u,B.C3,s,R,*raw);delta=read_extra(extra,j,u);rho+=delta
            X=s*B.C3+rho[:,None]*u
            ev,D,area,mean,ga,gm=finite(X,u,face)
            marks=np.vstack((world['p'][-len(q['marks']):],np.load(extra[j])['center']))
            centers=[];radii=[];col=[]
            for z in pbank:
                rad=min(.72,.74*np.arccos(np.clip(marks@z,-1.,1.)).min())
                if rad<.24:continue
                centers.append(z);radii.append(rad);col.append(bump(u,z,rad))
            cols=np.array(col).T;parts.append([X,ev,D,area,mean,ga,gm,cols,centers,radii])
            rec=dict(mesh=res,phase=t,node_count=len(u),min_radius=float(rho.min()),area=area,mean=mean,
                     scaled_eigenvalues=np.exp(ev).tolist(),radial_residual=miss,nonconvex=bool(extra))
            rows.append(rec);print('CLOSED SPECTRUM',json.dumps(rec),flush=True)
        if res!=q['meshes'][-1]:continue
        for j in [1,2]:
            X,ev,D,area,mean,ga,gm,cols,centers,radii=parts[j];goal=parts[0][1];old=ev-goal;J=D@cols
            # Preserve both actual polyhedral moments to first order while changing the physical shape.
            M=np.stack((ga@cols,gm@cols));w=len(centers);bound=q['step']
            A=np.vstack((J,-J));b=np.r_[-old,old]
            LP=np.vstack((np.c_[A,-A,-np.ones(len(A))],np.r_[np.ones(2*w),0.]))
            limits=np.r_[b,bound]
            if j==2:
                # A point can move inward by at most the sum of all negative coefficients.
                LP=np.vstack((LP,np.r_[np.zeros(w),np.ones(w),0.]));limits=np.r_[limits,.003]
            fit=linprog(np.r_[np.ones(2*w)*1e-6,1.],A_ub=LP,b_ub=limits,A_eq=np.c_[M,-M,np.zeros(2)],b_eq=[0.,0.],
                         bounds=[(0,bound)]*(2*w)+[(0,None)],method='highs')
            if not fit.success:continue
            d=fit.x[:w]-fit.x[w:2*w];tr=[]
            for h in [1.,.5,.25]:
                x=X+(h*cols@d)[:,None]*u;E,G,Ar,Mc,_,_=finite(x,u,face);tr.append([h,float(max(abs(E-goal))),Ar-area,Mc-mean])
            # Check one actual derivative using the full assembled tensors.
            h=2e-4;pp=finite(X+(h*cols@d)[:,None]*u,u,face)[0];mm=finite(X-(h*cols@d)[:,None]*u,u,face)[0]
            fd=float(np.max(abs((pp-mm)/(2*h)-J@d)))
            result=dict(phase=j/2,start=float(max(abs(old))),individual=old.tolist(),trial=tr,gradient_error=fd,step_l1=float(abs(d).sum()))
            print('CLOSED PHYSICAL SPECTRAL STEP',json.dumps(result),flush=True)
            np.savez_compressed(out/f'physical-spectral-step-{j}.npz',centers=centers,radii=radii,coeff=d,lambda_start=np.exp(ev),target=np.exp(goal),trial=tr)
    (out/'actual-curvature-kernel-sphere-spectral-refinements.json').write_text(json.dumps(rows,indent=2))
if __name__=='__main__':main()

"""Solve the original physical annulus on its nodal graph with all outer physical heights free."""
import hashlib,json
from pathlib import Path
import numpy as np
from scipy.linalg import qr,solve_triangular
from annulus_lobatto import R,W,assemble,interpolated,physical
from annulus_node_nullspace import free_coordinates
from fixed_native_reduced_annulus import system,blocks,graph_jacobian,CHUNK


def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def word(z):return hashlib.sha256(np.ascontiguousarray(z,dtype='<f8').tobytes()).hexdigest()
def norm(z):return float(np.max(abs(z)))
def read(p):return json.loads(p.read_bytes())
def write(p,z):p.write_text(json.dumps(z,indent=2,allow_nan=False)+'\n')


def frame(model,t,y,v,zero,H0):
    """The original inner/midpoint rows leave m orthogonal coordinates at the outer end."""
    n,k=y.shape;m=model.M;freq=2.*np.arange(1,m+1);units=np.r_[1/freq**2,1.,1/freq]
    jl,jr=model.bc_jac(y[0],y[-1]);bc=model.bc(y[0],y[-1])
    assert not np.any(jl[:m]) and not np.any(jr[m:]) and np.array_equal(jr[:m,:m],np.eye(m))
    co=np.empty((n,k,m));pt=np.empty((n,k));back=np.empty((n-1,m,m));shift=np.empty((n-1,m))
    co[0],p,rmin=free_coordinates(jl[m:]*units[None,:],bc[m:,None]);pt[0]=p[:,0]
    for i,end,L,U,rhs,_,_ in blocks(model,t,y,v,1.,zero,None):
        L*=units[None,None,:];U*=units[None,None,:]
        for j in range(i,end):
            a=j-i;A=L[a]@co[j];r=rhs[a,:,0]-L[a]@pt[j]
            Q,T,piv=qr(A,mode='full',pivoting=True,check_finite=False)
            diag=abs(np.diag(T[:m]));d=float(diag.min()/diag.max()) if diag.max()>0 else 0.
            if not np.isfinite(d) or d<=0:raise np.linalg.LinAlgError('Free-height radial rank loss')
            b=Q.T@np.column_stack((r,U[a]));co[j+1],p1,ratio=free_coordinates(b[m:,1:],b[m:,:1])
            pt[j+1]=p1[:,0];rmin=min(rmin,ratio,d);op=b[:m,1:]
            zz=solve_triangular(T[:m],np.column_stack((b[:m,0]-op@pt[j+1],op@co[j+1])),check_finite=False)
            shift[j,piv]=zz[:,0];back[j,piv]=zz[:,1:]
    # Minimize the angular-second-derivative weighted drift from the reference
    # physical H plus a scalar penalty on the last orthogonal-frame coordinate.
    normal=co[-1,:m];target=freq**2*(y[-1,:m]-H0/(R*W))-pt[-1,:m]
    u,s,vh=np.linalg.svd(normal,full_matrices=False);assert s[0]>0
    def recover(rel):
        reg=rel*s[0];c=vh.T@((s/(s*s+reg*reg))*(u.T@target))
        z=np.empty_like(y)
        for j in range(n-1,-1,-1):
            z[j]=units*(pt[j]+co[j]@c)
            if j:c=shift[j-1]-back[j-1]@c
        return z
    return recover,dict(radial_min_scaled_qr=float(rmin),outer_free_singular_values=s.tolist())


def differential(model,t,y,v,z,zero):
    n,k=y.shape;m=model.M;h=np.diff(t);mid=(t[:-1]+t[1:])/2
    zp=np.empty_like(z)
    for i in range(0,n,CHUNK):
        sl=slice(i,i+CHUNK);G,_=graph_jacobian(model,t[sl],y[sl],v[sl],zero[sl,:k]);zp[sl]=(G@z[sl,:,None])[:,:,0]
    ym,vm=interpolated(y,v,h,.5);zm,zmp=interpolated(z,zp,h,.5);audit={}
    for name,tt,yy,vv,zz,dv in [('node',t,y,v,z,zp),('midpoint',mid,ym,vm,zm,zmp)]:
        peak=0.;den=0.
        for i in range(0,len(tt),CHUNK):
            end=min(i+CHUNK,len(tt));sl=slice(i,end);f,_,J,K=physical(model,tt[sl],yy[sl],vv[sl],True)
            err=(J@zz[sl,:,None]+K@dv[sl,:,None])[:,:,0]-f
            if name=='midpoint':
                d=h[sl,None,None];rt=slice(i+1,end+1);mag=(abs(J/2-1.5*K/d)@abs(z[sl,:,None])+abs(J/2+1.5*K/d)@abs(z[rt,:,None])+abs(d*J/8-K/4)@abs(zp[sl,:,None])+abs(-d*J/8-K/4)@abs(zp[rt,:,None]))[:,:,0]
            else:mag=(abs(J)@abs(zz[sl,:,None])+abs(K)@abs(dv[sl,:,None]))[:,:,0]
            peak=max(peak,norm(err));den=max(den,norm(mag+abs(f)))
        audit[name]=[peak,peak/max(den,1e-300)]
    jl,jr=model.bc_jac(y[0],y[-1]);b=model.bc(y[0],y[-1]);dH=R*W*z[-1,:m]
    l=jl@z[0];r=jr@z[-1];ext=np.r_[dH/(R*W),np.zeros(m+1)]
    e=norm(l+r-ext-b);den=norm(abs(jl)@abs(z[0])+abs(jr)@abs(z[-1])+abs(ext)+abs(b))
    audit['boundary_with_actual_H']=[e,e/max(den,1e-300)]
    if not np.isfinite(np.asarray(list(audit.values()))).all() or max(q[1] for q in audit.values())>3e-8:
        raise ArithmeticError(f'Free-height original differential rows fail: {audit}')
    return audit


def solve(model,t,source_dir,out,field,geometry,metric,cut,complete,H0,tol):
    m=model.M;k=2*m+1;source=read(source_dir/'source.json');tr=read(source_dir/'direct-unit-newton.json')
    assert source['field']==sha(field) and source['metric']==metric and source['native_cut']==sha(cut) and source['complete_native']==sha(complete)
    assert source['prescribed_H_hex']==[float(h).hex() for h in H0] and source['original_angle_samples']==model.n==512
    old=source_dir/'last-unforced-iterate.npz'
    with np.load(old) as q:
        assert q['metric'].item()==metric and q['native_cut'].item()==sha(cut) and np.array_equal(t,q['x'])
        assert float(q['tau'])==1 and q['kind'].item()=='unit Newton trial'
        y=q['y'].T.copy();vorig=q['dy'].T.copy()
    zero=np.zeros((len(t),2*k));oldF,oldD=assemble(model,t,np.c_[y,vorig],1.)
    assert oldD>0 and abs(norm(oldF)-tr[-1]['retained_original'])<max(1e-12,1e-9*norm(oldF))
    out.mkdir(exist_ok=False,parents=True)
    write(out/'source.json',dict(geometry=sha(geometry),field=sha(field),metric=metric,complete_native=sha(complete),cut=sha(cut),
              improved_unit_state=sha(old),improved_unit_history=sha(source_dir/'direct-unit-newton.json'),reduced_source=sha(source_dir/'source.json'),
              original_fixed_H_hex=[float(h).hex() for h in H0],original_fixed_H_residual=norm(oldF),original_cut_normalized_J=word(model.J0)))
    def evaluate(a):
        vv,res,domain,node=system(model,t,a,1.,zero);bt=res[-1].copy()
        # The last m outer H are independent physical unknowns: set their exact
        # current normalized target and retain all inner native constraints.
        physical_H=(R*W)*a[-1,:m]
        rr=np.r_[res[:-1].ravel(),bt[m:]]
        if not np.isfinite(rr).all():raise FloatingPointError('Nonfinite original retained rows')
        return vv,rr,physical_H,domain,node
    freq=2*np.arange(1,m+1);hist=[];v,r,H,D,node=evaluate(y)
    def checkpoint(updates):
        np.savez_compressed(out/'latest.npz',x=t,y=y.T,dy=v.T,Hphysical=H,metric=metric,actual_native_cut=sha(cut),
                            source_field=sha(field),reference_H=H0,iteration=updates)
    checkpoint(0)
    while True:
        it=len(hist)
        model.H[:]=H;full,Dfull=assemble(model,t,np.c_[y,v],1.)
        peak=norm(full);assert Dfull>0 and abs(peak-max(norm(r),node))<max(1e-12,1e-10*peak)
        row=dict(it=it,original_all_rows=peak,original_inner_midpoint_rows=norm(r),node_graph=node,D=Dfull,
                 H_absolute_drift=norm(H-H0),H_second_theta_drift=norm(freq*freq*(H-H0)))
        hist.append(row);write(out/'history.json',hist)
        if peak<tol:return np.c_[y,v],H.copy(),dict(history=sha(out/'history.json'),source=sha(out/'source.json'))
        try:recover,info=frame(model,t,y,v,zero,H0)
        except (ArithmeticError,FloatingPointError,np.linalg.LinAlgError) as exc:
            row['stop']='original radial derivative or internal row rank failure';row['detail']=str(exc);write(out/'history.json',hist);raise
        row['actual_frame']=info
        best=None;merit=float(r@r)
        # The physical objective in the Newton line search is the actual original
        # internal residual. Regularization selects a right inverse, never drops equations.
        for reg in (.0001,.01,.3,2.):
            z=recover(reg)
            for back in range(13):
                amp=2.**-back;zy=y-amp*z
                try:zv,zr,zh,zd,zn=evaluate(zy)
                except (ArithmeticError,FloatingPointError,np.linalg.LinAlgError):continue
                value=float(zr@zr)
                if zd>0 and value<(1-1e-5*amp)*merit:
                    drift=norm(freq*freq*(zh-H0))
                    if best is None or value<.98*best[0] or (value<=1.02*best[0] and drift<best[1]):
                        best=(value,drift,zy,zv,zr,zh,zd,zn,z,reg,amp)
                    break
        if best is None:
            row['status']='no accepted original-row decrease';write(out/'history.json',hist)
            raise ArithmeticError('Free-height original equations reached line-search limit')
        _,_,zy,zv,zr,zh,zd,zn,z,reg,amp=best
        try:check=differential(model,t,y,v,z,zero)
        except (ArithmeticError,FloatingPointError,np.linalg.LinAlgError) as exc:
            row['stop']='new free-height tangent failed original row reinsertion';row['detail']=str(exc);write(out/'history.json',hist);raise
        row.update(selected_regularizer=reg,selected_damping=amp,original_linear_recheck=check)
        write(out/'history.json',hist)
        y,v,r,H,D,node=zy,zv,zr,zh,zd,zn
        checkpoint(it+1)

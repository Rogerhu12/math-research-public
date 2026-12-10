"""Use the envelope derivative along every fixed spatial ray to vary the real cap. Differentiate the two harmonic disk coordinates, twelve boundary energies and all ordinary registered Gram eigenvalues."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from scipy.sparse.linalg import splu
from scipy.optimize import linprog
from scipy.interpolate import BSpline
from r940_register_the_actual_equal_length_convex_caps_by_one_monotone_oblique_support_projection_per_normal_meridian import develop,position
from r940_price_all_spatial_meridians_and_the_harmonic_disk_on_the_real_equal_axis_length_convex_cap import Actual,stiffness
from r940_match_the_actual_two_full_convex_meridian_lengths_by_global_support_controls_on_the_new_reflected_elliptic_cap import length,mesh,table

def positive_coordinates(X,tri,n,bd,WX=None):
    """Positive one-ring mean-value coordinates and their physical variation."""
    from scipy.sparse import coo_matrix
    nt=len(tri);nv=len(X);rows=[];cols=[];values=[];parts=[]
    for k in range(3):
        i,j,l=tri[:,k],tri[:,(k+1)%3],tri[:,(k+2)%3]
        a=X[j]-X[i];b=X[l]-X[i];la=np.linalg.norm(a,axis=1);lb=np.linalg.norm(b,axis=1)
        cr=np.cross(a,b);area=np.linalg.norm(cr,axis=1);dot=np.sum(a*b,axis=1);prod=la*lb;large=prod+abs(dot)
        tan=np.where(dot>=0,area/large,large/area)
        if WX is not None:
            da=WX[j]-WX[i];db=WX[l]-WX[i];dela=np.einsum('ta,tak->tk',a,da)/(la**2)[:,None];delb=np.einsum('ta,tak->tk',b,db)/(lb**2)[:,None]
            unit=cr/area[:,None]
            logarea=(np.einsum('ta,tak->tk',np.cross(b,unit),da)+np.einsum('ta,tak->tk',np.cross(unit,a),db))/area[:,None]
            dprod=prod[:,None]*(dela+delb)
            ddot=np.einsum('ta,tak->tk',b,da)+np.einsum('ta,tak->tk',a,db)
            ld=np.where((dot>=0)[:,None],logarea-(dprod+ddot)/large[:,None],(dprod-ddot)/large[:,None]-logarea)
        for dest,L,idx in [(j,la,0),(l,lb,1)]:
            v=tan/L;rows.extend((i,i));cols.extend((i,dest));values.extend((v,-v))
            if WX is not None:parts.append((i,dest,v[:,None]*(ld-(dela if idx==0 else delb))))
    K=coo_matrix((np.concatenate(values),(np.concatenate(rows),np.concatenate(cols))),shape=(nv,nv)).tocsc()
    lu=splu(K[n:,n:]);ans=np.vstack((bd,lu.solve(-(K[n:,:n]@bd))));ds=None
    if WX is not None:
        right=np.zeros((nv,2,WX.shape[2]))
        for i,j,v in parts:np.add.at(right,i,(ans[j]-ans[i])[:,:,None]*v[:,None,:])
        ds=np.zeros_like(right);ds[n:]=lu.solve(right[n:].reshape(nv-n,-1)).reshape(nv-n,2,-1)
    return ans,ds

def setup(X,tri,n,m,WX=None,beta=None):
    u=2*np.pi*np.arange(n)/n
    modes=np.concatenate([np.stack((np.cos(j*u),np.sin(j*u)),axis=1) for j in range(1,7)],1)
    def extension(K):
        lu=splu(K[n:,n:])
        return np.vstack([modes,lu.solve(-(K[n:,:n]@modes))]),lu
    K,g,area=stiffness(X,tri);gi=g[:,::-1,::-1].copy()/(4*area[:,None,None]**2);gi[:,0,1]*=-1;gi[:,1,0]*=-1;U,lu=extension(K);E=U.T@(K@U)
    flat=np.vstack([np.stack((np.cos(u),np.sin(u)),1)*(1-i/m) for i in range(m)]+[np.zeros((1,2))])
    K0=stiffness(flat,tri)[0];W=np.linalg.inv(np.linalg.cholesky(extension(K0)[0].T@(K0@extension(K0)[0])))
    energy,basis=np.linalg.eigh(W@E@W.T)
    def jac(z):
        zz=z[tri];return np.stack((zz[:,1]-zz[:,0],zz[:,2]-zz[:,0]),axis=2)
    base_det=np.linalg.det(jac(flat));assert base_det.min()>0
    true=U[:,:2];pos,dpos=positive_coordinates(X,tri,n,modes[:,:2],WX)
    defect=np.linalg.det(jac(pos));positive_min=float(np.min(defect/base_det));assert positive_min>0
    if beta is None:
        beta=next(t for t in [.9,.7,.5,.3,.15,.08,.04,.02,.005,0.] if np.min(np.linalg.det(jac(t*true+(1-t)*pos))/defect)>.30)
    uv=beta*true+(1-beta)*pos;uv0=uv[tri];H=jac(uv);ratio=np.linalg.det(H)/base_det
    if np.min(np.linalg.det(H)/defect)<.12:raise ValueError('the selected material blend lost its positive Jacobian reserve')
    iv=np.linalg.inv(H);GG=iv.transpose(0,2,1)@g@iv
    ew,V=np.linalg.eigh(GG);logs=np.log(ew);w=iv@V
    centers=uv0.mean(axis=1);rad=np.minimum((centers**2).sum(1),1.)
    knots=np.r_[[0]*3,np.linspace(0,1,15),[1]*3];spl=BSpline(knots,np.eye(len(knots)-4),3);B=spl(rad)
    one=-np.ones((len(rad),1));sol=linprog(np.r_[np.zeros(B.shape[1]),1.],A_ub=np.vstack([np.c_[-B,one],np.c_[B,one]]),b_ub=np.r_[-logs[:,1],logs[:,0]],bounds=[(None,None)]*B.shape[1]+[(0,None)],method='highs')
    if not sol.success:raise ValueError(sol.message)
    c=sol.x[:-1];res=logs-(B@c)[:,None];tv=sol.x[-1]
    rep=dict(blend=beta,positive_coordinate_min=positive_min,lower_jacobian=float(ratio.min()),true_harmonic_reversed=int(np.sum(np.linalg.det(jac(true))<=0)),energy=[energy[0],energy[-1]],harmonic_log_peak=tv,harmonic_epsilon=float(np.tanh(tv)),max_energy_error=float(np.max(abs(energy-1))),area=float(area.sum()))
    if WX is None:return rep
    M=WX.shape[2];dx=X[tri[:,1:]]-X[tri[:,0,None]];dd=WX[tri[:,1:]]-WX[tri[:,0,None]]
    dg=np.einsum('tai,tbik->tabk',dx,dd);dg+=np.transpose(dg,(0,2,1,3)).copy()
    ar=.5*np.einsum('tab,tbak->tk',gi,dg)
    ds=area[:,None,None,None]*(gi[:,:,:,None]*ar[:,None,None,:]-np.einsum('tab,tbck,tcd->tadk',gi,dg,gi))
    P=np.array([[-1.,-1.],[1,0],[0,1]]);dk=np.einsum('ia,tabk,jb->tijk',P,ds,P)
    right=np.zeros((len(X),2,M));f=np.einsum('tijk,tja->tiak',dk,true[tri])
    for j in range(3):np.add.at(right,tri[:,j],f[:,j])
    dU=np.zeros_like(right);dU[n:]=lu.solve(-right[n:].reshape(len(X)-n,2*M)).reshape(-1,2,M);dU=beta*dU+(1-beta)*dpos
    dh=np.stack((dU[tri[:,1]]-dU[tri[:,0]],dU[tri[:,2]]-dU[tri[:,0]]),axis=2)
    dl=np.einsum('tai,tabk,tbi->tik',w,dg,w)/ew[:,:,None]-2*np.einsum('tai,tabk,tbi->tik',V,dh,w)
    dr=2*np.einsum('ta,tak->tk',centers,dU[tri].mean(axis=1));dl-=(spl(rad,1)@c)[:,None,None]*dr[:,None,:]
    final=U@(W.T@basis);grad=final[tri[:,1:]]-final[tri[:,0,None]]
    de=np.einsum('tai,tabk,tbi->ik',grad,ds,grad)
    return rep,dict(B=B,res=res,dl=dl,energy=energy,de=de,c=c,centers=centers)
def spatial_columns(W,N,n):
    ph=np.arctan2(N[:,1],N[:,0]);la=np.arctan2(N[:,2],np.hypot(N[:,0],N[:,1]))
    out=np.zeros((len(N),3,W.C.n))
    for i in range(n,len(N)-1,160):
        sl=slice(i,min(i+160,len(N)-1));phi=ph[sl];lat=la[sl];u,e=W.S.rim(phi);mid=(e['b'][:,0]+np.pi/2)*.5
        _,H,nu,E,V=position(W,phi,lat,u,e);v=W.C.data(phi,lat,e);_,_,axis=sphere(phi,mid)
        free=nu[:,:,None]*v[:,0,None,:]+E[:,:,None]*v[:,1,None,:]+V[:,:,None]*v[:,2,None,:]
        tangent=H[:,4,None]*E+H[:,5,None]*V;vel=H[:,5]*np.cos(lat-mid)
        out[sl]=free-tangent[:,:,None]*np.einsum('ta,tak->tk',axis,free)[:,None,:]/vel[:,None,None]
    return out
def propose(Q,H,D,W,dc,rho,B,trust,weight):
    m=W.C.n;b=Q['B'].shape[1];nn=m+b+2;ar=[];br=[]
    def add(x,y):ar.append(x);br.append(y)
    phase=np.arctan2(Q['centers'][:,1],Q['centers'][:,0]);rad=np.linalg.norm(Q['centers'],axis=1)
    for i,sg in [(0,-1),(1,1)]:
        hot=set(np.argsort(sg*Q['res'][:,i])[-200:].tolist())
        for sl in range(12):
            for ang in range(20):
                ix=np.flatnonzero((np.floor(rad*12)==sl)&(np.floor((phase+np.pi)*20/(2*np.pi))==ang))
                if len(ix):hot.add(int(ix[np.argmax(sg*Q['res'][ix,i])]))
        idx=np.array(sorted(hot));x=np.zeros((len(idx),nn));x[:,:m]=sg*Q['dl'][idx,i];x[:,m:m+b]=-sg*Q['B'][idx];x[:,-2]=-1;add(x,-sg*Q['res'][idx,i])
    for sg in [-1,1]:
        x=np.zeros((len(Q['energy']),nn));x[:,:m]=sg*Q['de'];x[:,-1]=-1;add(x,sg*(1-Q['energy']))
    eig,V=np.linalg.eigh(table(H));nrm=np.linalg.norm(H[:,:3],axis=1)
    for angle in [None,0,.4,.8,1.2,1.6,2.,2.4,2.8]:
        if angle is None:v,w=V[:,0,0],V[:,1,0]
        else:v,w=np.full(len(H),np.cos(angle)),np.full(len(H),np.sin(angle))
        a=H[:,3]*v*v+2*H[:,4]*v*w+H[:,5]*w*w;idx=np.argsort(a)[:240]
        val=D[:,3]*v[:,None]**2+2*D[:,4]*(v*w)[:,None]+D[:,5]*w[:,None]**2
        x=np.zeros((len(idx),nn));x[:,:m]=-val[idx];add(x,a[idx]-rho)
    idx=np.argsort(nrm)[-240:];x=np.zeros((len(idx),nn));x[:,:m]=np.einsum('ij,ijk->ik',H[idx,:3],D[idx,:3])/nrm[idx,None];add(x,B-nrm[idx])
    eq=np.zeros((1,nn));eq[0,:m]=dc
    obj=np.zeros(nn);obj[-2:]=[1,weight]
    # Add separating directions measured on the entire actual surface bank.
    for it in range(28):
        ans=linprog(obj,A_ub=np.vstack(ar),b_ub=np.concatenate(br),A_eq=eq,b_eq=[0.],bounds=[(-trust,trust)]*m+[(-.45,.45)]*b+[(0,None),(0,None)],method='highs')
        if not ans.success:return None,it
        x=ans.x[:m];new=H+np.einsum('ijk,k->ij',D,x);ew,U=np.linalg.eigh(table(new));norm=np.linalg.norm(new[:,:3],axis=1)
        bad=np.flatnonzero(ew[:,0]<rho-4e-7);outside=np.flatnonzero(norm>B+4e-7)
        if not len(bad) and not len(outside):return x,it
        if len(bad):
            idx=bad[np.argsort(ew[bad,0])[:420]];a,bv=U[idx,0,0],U[idx,1,0]
            val=D[idx,3]*a[:,None]**2+2*D[idx,4]*(a*bv)[:,None]+D[idx,5]*bv[:,None]**2
            rhs=H[idx,3]*a*a+2*H[idx,4]*a*bv+H[idx,5]*bv*bv-rho
            row=np.zeros((len(idx),nn));row[:,:m]=-val;add(row,rhs)
        if len(outside):
            idx=outside[np.argsort(-norm[outside])[:240]];unit=new[idx,:3]/norm[idx,None]
            row=np.zeros((len(idx),nn));row[:,:m]=np.einsum('ta,tak->tk',unit,D[idx,:3]);add(row,B-np.sum(unit*H[idx,:3],axis=1))
    return x,it
from r940_complete_the_stronger_elliptic_waist_by_rolling_the_actual_two_meridians_and_matching_all_normal_radii_at_the_positive_rim import sphere
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());inp=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    files={hashlib.sha256(f.read_bytes()).hexdigest():f for f in inp.rglob('*.npz')};sha=cfg['state'];src=np.load(files[sha])
    cf=next(f for f in files.values() if f.name==f'boundary-only-elliptic-rolling-cap-with-actual-equal-meridians-{sha[:8]}-0.15.npz')
    W=Actual(src,np.load(cf));n,m=cfg['grid'];state=np.load(next(f for f in files.values() if f.name=='physically-changed-real-harmonic-cap-support-and-registered-mesh.npz'));W.coef=state['coefficients'].copy()
    X,N,ell,tri=[state[k] for k in ['position','normal','latitude','tri']];beta=setup(X,tri,n,m)['blend']
    base=W.coef.copy();rows=[];L,lc=length(W.S,W.C,16);dc=lc[0]-lc[1];h,d=mesh(W.S,W.C,116,61,off=.37)
    for it in range(cfg['steps']):
        WX=spatial_columns(W,N,n);rep,Q=setup(X,tri,n,m,WX,beta);hh=h+np.einsum('ijk,k->ij',d,W.coef)
        mR=float(np.linalg.eigvalsh(table(hh))[:,0].min());diam=2*np.linalg.norm(hh[:,:3],axis=1).max()
        rr=dict(step=it,old=rep,initial_R=mR,initial_D=diam,trials=[])
        weight=cfg['weights'][min(it,len(cfg['weights'])-1)];x,ex=propose(Q,hh,d,W,dc,min(cfg['radius'],mR-.0001),max(cfg['ball'],diam/2+.0001),cfg['trust'],weight);rr['exchange']=ex
        if x is None:rr['reason']='physical linear program infeasible';rows.append(rr);print(json.dumps(rr),flush=True);break
        cc=W.coef.copy();score=rep['harmonic_log_peak']+weight*rep['max_energy_error'];changed=False
        for alpha in [1,.5,.25,.125,.0625,.03125,.015625,.0078125]:
            trial=cc+alpha*x;hh=h+np.einsum('ijk,k->ij',d,trial);Rmin=np.linalg.eigvalsh(table(hh))[:,0].min();maxD=2*np.linalg.norm(hh[:,:3],axis=1).max()
            tr=dict(alpha=alpha,minR=Rmin,D=maxD);rr['trials'].append(tr)
            if Rmin<min(mR,cfg['radius'])-.0002 or maxD>max(diam,2*cfg['ball'])+.0004:continue
            W.coef=trial
            try:
                Y,nn,_,Ls,ll,price=develop(W,n,m,initial=ell);tr['inverse_residual']=float(price['max_projection_residual'])
                if price['misses']:continue
                rp=setup(Y,tri,n,m,beta=beta)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                tr['failure']=str(exc);continue
            tr['actual']=rp;loss=rp['harmonic_log_peak']+weight*rp['max_energy_error']
            if loss<score-1e-6:
                changed=True;X,N,ell=Y,nn,ll;break
        if not changed:W.coef=cc
        rr['accepted']=changed;rows.append(rr);print(json.dumps(rr),flush=True)
        if not changed:break
    nn,mm=cfg['independent'];Y,YY,tt,Ls,ll,price=develop(W,nn,mm);assert not price['misses'];ind=setup(Y,tt,nn,mm);rows.append(dict(independent=ind,projection=price,meridians=[float(Ls.min()),float(Ls.max())]));print(json.dumps(rows[-1]),flush=True)
    np.savez_compressed(out/'physically-changed-real-harmonic-cap-support-and-registered-mesh.npz',coefficients=W.coef,parent=sha,position=X,normal=N,latitude=ell,tri=tri,blend=beta,axis_lengths=L+lc@W.coef,coefficient_change=W.coef-base)
    (out/'physical-harmonic-support-and-complete-registered-Gram-steps.json').write_text(json.dumps(rows))
if __name__=='__main__':main()

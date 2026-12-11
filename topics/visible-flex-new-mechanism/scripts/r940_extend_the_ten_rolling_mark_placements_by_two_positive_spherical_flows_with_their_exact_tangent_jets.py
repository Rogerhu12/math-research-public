"""Integrate a global spherical diffeomorphism and correct each full rolling-mark first jet by compact disjoint flows."""
from r940_carry_the_full_rolling_material_two_frame_and_invert_resistant_rays_by_a_convex_kernel_and_ball_program import ActualSurface,physical_ray,convex_ray,marked_direction,tangent
import numpy as np


def positive_base(p,D,a,b):
    from scipy.integrate import solve_ivp
    n=len(p);initial=np.concatenate((p.reshape(-1),D.reshape(-1)))
    def velocity(t,y):
        x=y[:3*n].reshape(n,3);J=y[3*n:].reshape(n,3,2)
        v=(1-t)*a+t*b;r=np.linalg.norm(v,axis=1);c=v/r[:,None]
        vel=np.einsum('nij,nj->ni',np.eye(3)-c[:,:,None]*c[:,None,:],b-a)/r[:,None]
        gamma=4.;K=np.exp(-gamma*(1-c@c.T));w=np.linalg.solve(K,vel)
        h=np.exp(-gamma*(1-x@c.T));f=h@w;df=gamma*np.einsum('ij,jk,jl->ikl',h,w,c)
        P=np.eye(3)-x[:,:,None]*x[:,None,:]
        F=np.einsum('nij,nj->ni',P,f);A=P@df-(f*x).sum(axis=1)[:,None,None]*np.eye(3)-x[:,:,None]*f[:,None,:]
        return np.concatenate((F.reshape(-1),(A@J).reshape(-1)))
    res=solve_ivp(velocity,(0.,1.),initial,method='DOP853',rtol=2e-11,atol=2e-13)
    assert res.success
    end=res.y[:,-1];x=end[:3*n].reshape(n,3);J=end[3*n:].reshape(n,3,2)
    norm=np.linalg.norm(x,axis=1);x/=norm[:,None];J=(np.eye(3)-x[:,:,None]*x[:,None,:])@J/norm[:,None,None]
    return x,J


def local_frames(p,Du,marks,before,desired):
    from scipy.integrate import solve_ivp
    Nm=len(marks);now=Du[-Nm:];basis=[tangent(v) for v in marks]
    maxcond=1.
    for j,(a,V) in enumerate(zip(marks,basis)):
        old=V.T@now[j]
        if np.linalg.det(old)==0:raise ArithmeticError('collapsed flow frame')
        B=V.T@desired[j]@np.linalg.inv(before[j]);T=B@np.linalg.inv(old)
        U,ss,W=np.linalg.svd(T);R=U@W
        assert np.linalg.det(R)>0 and min(ss)>0
        S=W.T@np.diag(np.log(ss))@W
        theta=np.arctan2(R[1,0],R[0,0]);mx=marks@a;mx[j]=-1
        rad=min(.22,.39*np.arccos(np.clip(mx.max(),-1.,1.)))
        limit=np.tan(rad);maxcond=max(maxcond,ss.max()/ss.min())
        which=np.flatnonzero(p@a>np.cos(rad))
        for i in which:
            x=p[i];j0=Du[i];co=a@x;v=V.T@x/co
            dx=(V.T/co-np.outer(v,a)/co)@j0
            def field(t,y):
                z=y[:2];A=y[2:].reshape(2,2);h=(z@z)/(limit*limit)
                if h>=1:return np.zeros(6)
                chi=(1-h)**4;grad=(-8*(1-h)**3/(limit*limit))*z
                Z=S@z
                return np.r_[chi*Z,((chi*S+np.outer(Z,grad))@A).reshape(-1)]
            if np.linalg.norm(v)<1e-9:
                P=W.T@np.diag(ss)@W;z=P@v
            else:
                res=solve_ivp(field,(0.,1.),np.r_[v,np.eye(2).reshape(-1)],method='DOP853',rtol=1e-10,atol=1e-12)
                assert res.success
                z=res.y[:2,-1];P=res.y[2:,-1].reshape(2,2)
            h=(z@z)/(limit*limit);chi=max(0.,1-h)**4;phi=theta*chi
            Q=np.array([[np.cos(phi),-np.sin(phi)],[np.sin(phi),np.cos(phi)]])
            gradtheta=-8*theta*max(0.,1-h)**3*z/(limit*limit)
            rotV=np.array([-z[1],z[0]]);dz=Q@(np.eye(2)+np.outer(rotV,gradtheta))@P@dx
            y=a+V@(Q@z);s=np.linalg.norm(y);y/=s
            p[i]=y;Du[i]=(np.eye(3)-np.outer(y,y))@V@dz/s
    return p,Du,maxcond
def run():
    import sys,json
    from pathlib import Path
    from r940_test_a_joint_area_and_mean_curvature_closure_with_the_true_retimed_material_roll import ClosedCarrier,load_single,Price,normal_bank,bank_material,rotate
    from r940_enclose_the_actual_anisotropic_steiner_controls_on_finite_rolling_phase_intervals import Boundary
    q=json.loads(Path(sys.argv[1]).read_text());geo=json.loads(Path(sys.argv[2]).read_text());ws=json.loads(Path(sys.argv[3]).read_text())['waists'];initial=load_single(sys.argv[4])
    out=Path(sys.argv[5]);out.mkdir(parents=True,exist_ok=True)
    curve=q['curve'];fa,lo,hi,delta=curve[:4];pg=dict(initial,r=.955)
    raw=np.asarray(Boundary(ws[initial['waist']],initial).waist['k'])
    pg['zero_based_curvature_changes']={str(i):float(h*fa) for i,h in enumerate(raw)}
    pg['rolling_background']={'left':[lo]*2,'right':[hi]*2,'corner':[.00008]*2}
    B=ClosedCarrier(ws[pg['waist']],pg,0.);cloud,_=bank_material(geo);controls=np.asarray(q['knots'])
    if len(curve)>4:controls[-3:]=curve[4:6]
    ns=normal_bank(q['moment_directions']).astype(float);ns/=np.linalg.norm(ns,axis=1)[:,None]
    marks=np.asarray(q['marks']);bank=normal_bank(q['samples']).astype(float);bank/=np.linalg.norm(bank,axis=1)[:,None]
    allrows=[];surfaces=[];marked=[];mark_jets=[];sites_by_phase=[]
    times=np.linspace(0,1,q['phases'])
    for j,t in enumerate(times):
        phi=.86*(1-t);P=Price(B,cloud,ns,phi,3.77)
        h,y=[np.exp(np.interp(t,np.linspace(0,1,len(controls)),np.log(controls[:,i]))) for i in range(2)]
        a,m,E=P.moments(h,y)
        if j==0:m0=m;E0=E
        s=np.sqrt(E0/E);R=.955+delta+(m0-s*m)/(4*np.pi)
        sites=np.column_stack((P.xz[:,0],P.pr[:,1],P.xz[:,1]))
        surface=ActualSurface(B,sites,[h,y,h],P.S,s,R)
        known,dirs,seeds,Jm=marked_direction(B,marks,q['clock'],t,s,R)
        probes=[surface.one(v)[0] for v in seeds]
        markerr=float(np.max(np.linalg.norm(known-probes,axis=1)))
        print('RAW TRUE PATCH',j,t,s,R,markerr,flush=True)
        surfaces.append(surface);marked.append(dirs);mark_jets.append(Jm);sites_by_phase.append(dict(scale=s,R=R,mark_error=markerr))
    p=np.vstack((bank,marked[0]));mats=np.stack([tangent(v) for v in p]);N=len(p);old=marked[0]
    Ginit=None;traces=[];raw_p=p.copy();raw_J=mats.copy()
    Nm=len(marks);inputs=np.stack([tangent(x).T@v for x,v in zip(marked[0],mark_jets[0])])
    for j,(t,surface) in enumerate(zip(times,surfaces)):
        if j:raw_p,raw_J=positive_base(raw_p,raw_J,marked[j-1],marked[j])
        p,mats,cond=local_frames(raw_p.copy(),raw_J.copy(),marked[j],inputs,mark_jets[j])
        assert np.max(np.linalg.norm(p[-len(marks):]-marked[j],axis=1))<2e-9
        X=np.full((N,3),np.nan);NN=X.copy();G=np.full((N,2,2),np.nan);eig=np.full((N,2),np.nan);miss=[]
        hh=np.full((N,2,2),np.nan);gg=np.full((N,2),np.nan);radius=np.full(N,np.nan)
        seeds=marked_direction(B,marks,q['clock'],t,surface.s,surface.R)[2]
        for i,(u,du) in enumerate(zip(p,mats)):
            try:
                result=physical_ray(surface,u,seeds[i-len(bank)] if i>=len(bank) else None)
            except (ArithmeticError,AssertionError) as ex:
                try:
                    result=convex_ray(surface,u)
                except (ArithmeticError,AssertionError) as second:
                    miss.append([i,str(ex),str(second)]);continue
            x,n,J,k,_,_,_=result;X[i]=x;NN[i]=n;Z=J@du;G[i]=Z.T@Z;eig[i]=k
            e=tangent(u);rho=float((x-surface.s*surface.C)@u);co=float(n@u)
            grad=-rho*(n@e)/co;yy=(x-surface.R*n)/surface.s;ff,g,H=surface.level(yy)
            proj=np.eye(3)-np.outer(n,n);ev,V=np.linalg.eigh(proj@H@proj/np.linalg.norm(g))
            shape=(V*(ev/(surface.s+surface.R*ev)))@V.T
            rayJ=J@e;II=rayJ.T@shape@rayJ
            radius[i]=rho;gg[i]=grad;hh[i]=(rho*rho*np.eye(2)+2*np.outer(grad,grad)-(rho/co)*II)/rho
        if j==0:Ginit=G.copy()
        good=np.isfinite(G[:,0,0])&np.isfinite(Ginit[:,0,0])
        if not np.any(good):raise ValueError('no common physical ray was solved')
        L=np.linalg.inv(np.linalg.cholesky(Ginit[good]));vals=np.linalg.eigvalsh(L@G[good]@np.swapaxes(L,1,2))-1
        limits=[float(vals.min()),float(vals.max())];ii=np.column_stack((np.arange(N)[good],np.max(abs(vals),axis=1)));ii=ii[np.argmax(ii[:,1])]
        sig=np.einsum('ij,ij->i',np.cross(mats[:,:,0],mats[:,:,1]),p)
        st=dict(t=float(t),missing=len(miss),first_missing=miss[:5],common=int(good.sum()),gram=limits,worst_address=int(ii[0]),
                max_mark_gram=float(np.max(abs(np.linalg.eigvalsh(np.linalg.inv(np.linalg.cholesky(Ginit[-len(marks):]))@G[-len(marks):]@np.swapaxes(np.linalg.inv(np.linalg.cholesky(Ginit[-len(marks):])),1,2))-1))),
                mark_error=sites_by_phase[j]['mark_error'],entropy_residual=surface.worst,min_material_jac=float(sig.min()),max_material_jac=float(sig.max()),kernel_condition=float(cond))
        print('SAME WORLD TENSOR',json.dumps(st),flush=True)
        gdirs=normal_bank(q['guard']).astype(float);gdirs/=np.linalg.norm(gdirs,axis=1)[:,None]
        gp=[];gr=[];gg1=[];gh=[]
        for raw in gdirs:
            z,n,_,_=surface.one(raw);zz=z-surface.s*surface.C;rh=np.linalg.norm(zz);u=zz/rh
            e=tangent(u);co=n@u;grad=-rh*(n@e)/co;pt=(z-surface.R*n)/surface.s
            ff,ggg,H=surface.level(pt);proj=np.eye(3)-np.outer(n,n)
            ev,V=np.linalg.eigh(proj@H@proj/np.linalg.norm(ggg));shape=(V*(ev/(surface.s+surface.R*ev)))@V.T
            dxyz=rh*(np.eye(3)-np.outer(u,n)/co)@e
            gp.append(u);gr.append(rh);gg1.append(grad);gh.append((rh*rh*np.eye(2)+2*np.outer(grad,grad)-(rh/co)*(dxyz.T@shape@dxyz))/rh)
        np.savez_compressed(out/f'phase-{j:02d}-complete-material-rays.npz',guard_p=gp,guard_rho=gr,guard_g=gg1,guard_H=gh,p=p,X=X,N=NN,G=G,k=eig,material_jac=sig,direction_jac=mats,rho=radius,spherical_gradient=gg,spherical_hessian=hh,scale=surface.s,parallel=surface.R,center=surface.s*surface.C)
        traces.append(st);(out/'whole-physical-ray-summary.json').write_text(json.dumps(traces,indent=2))
if __name__=='__main__':run()

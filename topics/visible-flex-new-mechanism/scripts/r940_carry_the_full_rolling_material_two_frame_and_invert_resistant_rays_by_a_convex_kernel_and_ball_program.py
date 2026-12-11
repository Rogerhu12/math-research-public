"""Fit the exact two tangent directions at each rolling mark and recover resistant radial feet by convex optimization."""
import numpy as np
from r940_recover_the_actual_anisotropic_entropy_rolling_surface_in_one_physical_ray_and_material_chart import ActualSurface as BaseSurface,physical_ray,tangent,blend,step,primitive


class ActualSurface(BaseSurface):
    def level(self,x):
        B=self.B;w=x-self.C;O=self.O;S=self.S;nu=self.nu;e=self.cloud
        v=w[[0,2]];Y,k,j,b=B.section(v);d=float(v@j)
        jj=np.array([j[0],0.,j[1]]);z=4*(d-.25);f=float(step(np.asarray(z)))
        A=-.625+.25*float(primitive(np.asarray(z)))
        cross=np.zeros((3,3))
        if f>0:
            T=np.eye(2)-np.outer(Y-B.C,j)
            cross[np.ix_([0,2],[0,2])]=(float(k)/(float(b)*d))*(T.T@T)
        c=np.clip(z,0.,1.);ja=A,f*jj,f*cross+120*c*c*(1-c)**2*np.outer(jj,jj)
        u=x-O;ball=(u@u-S*S)/(2*S);jb=ball,u/S,np.eye(3)/S
        initial=e.distance(x);dist=(initial@initial)/2-.5
        if max(A,ball)-dist>e.sigma*np.log(e.count)+4*nu:return blend(ja,jb,nu)
        E,g,H,err=e.jets(x,initial);self.worst=max(self.worst,err)
        return blend(ja,blend(jb,(E-.5,g,H),nu),nu)



def convex_ray(surface,u):
    """Maximize the actual radial distance under the kernel and rolling-ball inequalities."""
    u=u/np.linalg.norm(u);C=surface.C;a=surface.R/surface.s
    L=np.column_stack((np.eye(3),-u));LtL=L.T@L;I4=np.eye(4)
    v=np.r_[C,0.];v0=v.copy();total=0
    def data(v):
        y=v[:3];t=v[3];d=y-C-t*u;cc=surface.level(y);return cc,d,a*a-d@d
    raw=data(v)
    assert raw[0][0]<0 and raw[2]>0
    for mu in .16*5.**(-np.arange(19)):
        for _ in range(65):
            total+=1
            (F,g,H),d,gap=raw
            n1=np.r_[g,0.];n2=2*L.T@d
            ridge=.02*mu
            G=mu*(n1/(-F)+n2/gap)+ridge*(v-v0);G[-1]-=1.
            J=mu*(np.outer(n1,n1)/(F*F)+np.outer(n2,n2)/(gap*gap)+2*LtL/gap)
            J[:3,:3]+=mu*H/(-F)
            J+=ridge*I4
            try:delta=np.linalg.solve(J,G)
            except np.linalg.LinAlgError:delta=np.linalg.lstsq(J,G,rcond=1e-14)[0]
            dec=float(G@delta)
            if dec<max(1e-23,.00005*mu):break
            for j in range(50):
                h=2.**(-j);nxt=v-h*delta;rr=data(nxt);f=rr[0][0];l=rr[2]
                if f<0 and l>0:
                    change=-h*(-delta[-1])-mu*(np.log1p((f-F)/F)+np.log1p((l-gap)/gap))
                    change+=ridge*(-h*((v-v0)@delta)+.5*h*h*(delta@delta))
                    if change<-.03*h*dec+1e-16:
                        v=nxt;raw=rr;break
            else:break
        if mu<2e-8:
            (F,g,H),d,gap=raw;N=-d/np.linalg.norm(d);nt=g/np.linalg.norm(g)
            if abs(F)<3e-10 and abs(gap)<3e-9 and np.linalg.norm(N-nt)<3e-7:break
    (F,g,H),d,gap=raw;N=-d/np.linalg.norm(d);nt=g/np.linalg.norm(g)
    disagreement=np.linalg.norm(N-nt)
    if F < -2e-7 or gap>3e-7 or disagreement>2e-4 or N@u<1e-6 or v[3]<=0:
        raise ArithmeticError(f'convex KKT residual F={F:.6g} gap={gap:.6g} normals={disagreement:.6g}')
    P=np.eye(3)-np.outer(nt,nt);k=np.linalg.eigvalsh(P@H@P/np.linalg.norm(g))[-2:]
    k=k/(surface.s+surface.R*k)
    radius=surface.s*v[3];X=surface.s*C+radius*u;D=radius*(np.eye(3)-np.outer(u,N)/(N@u))
    seed=v[:3]-C;seed/=np.linalg.norm(seed)
    return X,N,D,k,seed,max(-F,gap,disagreement),total


def marked_direction(B,marks,clock,t,s,R):
    from r940_test_a_joint_area_and_mean_curvature_closure_with_the_true_retimed_material_roll import rotate
    v=np.linspace(B.lo+.00009,B.hi-.00009,18001);V,T,_=B.base(v)
    a=np.unwrap(np.arctan2(T[:,1],T[:,0]));uv=rotate(marks,.86*(1-t)+clock[0]*t)
    arc=s*(v-B.r*a)+R*a+clock[1]*t
    assert np.all(np.diff(arc)>0) and uv[:,0].min()>arc[0] and uv[:,0].max()<arc[-1]
    foot=np.interp(uv[:,0],arc,v);V,T,_=B.base(foot)
    X=s*np.column_stack((V[:,0],uv[:,1]/s,V[:,1]))+R*np.column_stack((T[:,1],np.zeros(len(T)),-T[:,0]))
    raw=np.column_stack((V[:,0],uv[:,1]/s,V[:,1]))-B.C3
    W=X-s*B.C3;norm=np.linalg.norm(W,axis=1);p=W/norm[:,None]
    ang=.86*(1-t)+clock[0]*t;c=np.cos(ang);si=np.sin(ang)
    T3=np.column_stack((T[:,0],np.zeros(len(T)),T[:,1]))
    jac=np.stack((c*T3+np.array([0.,si,0.]),-si*T3+np.array([0.,c,0.])),axis=2)
    DP=(np.eye(3)-p[:,:,None]*p[:,None,:])@jac/norm[:,None,None]
    return X,p,raw/np.linalg.norm(raw,axis=1)[:,None],DP


def intermediate(a,A,b,B,s):
    x=(1-s)*a+s*b;L=np.linalg.norm(x,axis=1);y=x/L[:,None]
    J=(np.eye(3)-y[:,:,None]*y[:,None,:])@((1-s)*A+s*B)/L[:,None,None]
    return y,J


def advance(p,D,old,Jo,new,Jn,gamma=5.):
    n=len(old);dot=(old*new).sum(axis=1)
    if np.min(dot)<=.5:raise ArithmeticError('too large one-step angular displacement')
    V=np.stack([tangent(v) for v in old]);q=new/dot[:,None]-old
    # Interpolate all value/gradient jets of the unnormalized displacement f.
    # At each foot z, F=normalize(z+P_z f) must match new and carry Jo to Jn.
    J=Jn@np.linalg.inv(np.swapaxes(V,1,2)@Jo)
    B=J/dot[:,None,None]
    corr=(-(np.swapaxes(V,1,2)@(q+old)[:,:,None])[:,:,0]-np.einsum('ni,nik->nk',old,B))/dot[:,None]
    L=B+new[:,:,None]*corr[:,None,:]
    need=(np.eye(3)-old[:,:,None]*old[:,None,:])@(L-V)
    rhs=np.concatenate((q[:,None,:],np.swapaxes(need,1,2)),axis=1).reshape(3*n,3)
    def basis(z):
        K=np.exp(-gamma*np.maximum(0.,1-z@old.T))
        zz=np.einsum('pi,nil->pnl',z,V)
        output=np.concatenate((K[:,:,None],gamma*K[:,:,None]*zz),axis=2)
        dx0=gamma*K[:,:,None]*old[None,:,:]
        dxV=gamma*K[:,:,None,None]*(V[None,:,:,:]+gamma*old[None,:,:,None]*zz[:,:,None,:])
        deriv=np.concatenate((dx0[:,:,:,None],dxV),axis=3).transpose(0,1,3,2)
        return output.reshape(len(z),3*n),deriv.reshape(len(z),3*n,3)
    k,d=basis(old);mat=np.concatenate((k[:,None,:],np.einsum('pni,pil->pln',d,V)),axis=1).reshape(3*n,3*n)
    coeff=np.linalg.solve(mat,rhs)
    k,d=basis(p);f=k@coeff;df=np.einsum('pni,nj->pji',d,coeff)
    P=np.eye(3)-p[:,:,None]*p[:,None,:];delta=np.einsum('pij,pj->pi',P,f);v=p+delta
    L=(1.-(p*f).sum(axis=1))[:,None,None]*np.eye(3)+P@df-p[:,:,None]*f[:,None,:]
    nrm=np.linalg.norm(v,axis=1);p1=v/nrm[:,None];JJ=(np.eye(3)-p1[:,:,None]*p1[:,None,:])@L/nrm[:,None,None]
    return p1,JJ@D,np.linalg.cond(mat)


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
    Ginit=None;traces=[];Jold=mark_jets[0]
    for j,(t,surface) in enumerate(zip(times,surfaces)):
        cond=1.
        if j:
            for h in range(1,9):
                dst,JJ=intermediate(marked[j-1],mark_jets[j-1],marked[j],mark_jets[j],h/8)
                p,mats,cond=advance(p,mats,old,Jold,dst,JJ);old=dst;Jold=JJ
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
        np.savez_compressed(out/f'phase-{j:02d}-complete-material-rays.npz',p=p,X=X,N=NN,G=G,k=eig,material_jac=sig,direction_jac=mats,rho=radius,spherical_gradient=gg,spherical_hessian=hh,scale=surface.s,parallel=surface.R,center=surface.s*surface.C)
        traces.append(st);(out/'whole-physical-ray-summary.json').write_text(json.dumps(traces,indent=2))
if __name__=='__main__':run()

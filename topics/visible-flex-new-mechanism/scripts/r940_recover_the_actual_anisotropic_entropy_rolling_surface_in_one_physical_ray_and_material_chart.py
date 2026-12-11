"""Actual normal-parallel of the smoothed anisotropic-entropy rolling kernel."""
import numpy as np
from scipy.spatial import ConvexHull
from scipy.special import logsumexp
from r940_evaluate_the_explicit_convex_parallel_body_behind_two_separately_moving_planar_rim_arcs import primitive,step


class Entropy:
    def __init__(self,sites,axes,sigma):
        self.axes=np.asarray(axes,float);self.P=sites/self.axes
        self.sigma=sigma;self.count=len(sites)
        hull=ConvexHull(self.P)
        self.n=hull.equations[:,:3];self.h=-hull.equations[:,3]
        self.tri=self.P[hull.simplices];p,q,r=self.tri.transpose(1,0,2)
        self.facebase=p;self.edge1=q-p;self.edge2=r-p
        side=np.cross(self.edge1,self.edge2)
        self.dual1=np.cross(self.edge2,side)/np.maximum((side*side).sum(axis=1)[:,None],1e-100)
        self.dual2=np.cross(side,self.edge1)/np.maximum((side*side).sum(axis=1)[:,None],1e-100)
        edges=np.unique(np.sort(np.concatenate((hull.simplices[:,[0,1]],hull.simplices[:,[1,2]],hull.simplices[:,[2,0]])),axis=1),axis=0)
        self.ev=self.P[edges[:,0]]
        self.ed=self.P[edges[:,1]]-self.ev
        self.el=(self.ed*self.ed).sum(axis=1)

    def distance(self,x):
        y=x/self.axes;d=self.n@y-self.h
        if d.max()<=1e-13:return np.zeros(3)
        a=y-self.facebase
        v=(a*self.dual1).sum(axis=1);w=(a*self.dual2).sum(axis=1)
        inside=(v>=0)&(w>=0)&(v+w<=1)&(d>=-1e-10)
        vals=np.where(inside,d**2,np.inf);ifc=np.argmin(vals)
        z=y-self.ev;t=np.clip((z*self.ed).sum(axis=1)/self.el,0.,1.)
        vec=z-t[:,None]*self.ed;dist=(vec*vec).sum(axis=1);ied=np.argmin(dist)
        return d[ifc]*self.n[ifc] if vals[ifc]<=dist[ied] else vec[ied]

    def jets(self,x,initial):
        b=x/self.axes;u=initial.copy();P=self.P
        for tau in (self.sigma*32,self.sigma*4,self.sigma):
            for _ in range(65):
                v=P@u;mx=v.max();w=np.exp((v-mx)/tau);w/=w.sum()
                center=w@P;c=P-center
                g=u+center-b
                H=np.eye(3)+(c.T*w)@c/tau
                delta=np.linalg.solve(H,g);dec=g@delta
                if dec<5e-21 or np.linalg.norm(g)<2e-11:break
                # Center the objective difference on the current distribution
                # before the log-sum-exp. This retains small Newton decrements.
                logw=(v-mx)/tau;logw-=logsumexp(logw)
                off=c@delta
                for j in range(32):
                    alpha=2.**(-j)
                    change=-alpha*(g@delta)+.5*alpha*alpha*(delta@delta)+tau*logsumexp(logw-alpha*off/tau)
                    if change<=-.08*alpha*dec+1e-18:
                        u=u-alpha*delta;break
                else:break
        tau=self.sigma;v=P@u;mx=v.max();e=np.exp((v-mx)/tau);w=e/e.sum()
        center=w@P;c=P-center;g=u+center-b
        H=np.eye(3)+(c.T*w)@c/tau
        residual=np.sqrt(max(0.,g@np.linalg.solve(H,g)))
        E=b@u-.5*(u@u)-mx-tau*np.log(e.sum()/len(P))
        grad=u/self.axes;Hess=np.linalg.inv(H)/np.outer(self.axes,self.axes)
        return E,grad,Hess,residual


def blend(a,b,nu):
    val,g,H=a;other,h,J=b;z=(val-other+nu)/(2*nu)
    if z<=0:return b
    if z>=1:return a
    f=float(step(np.asarray(z)));smooth=30*z*z*(1-z)**2
    return other+2*nu*float(primitive(np.asarray(z))),f*g+(1-f)*h,f*H+(1-f)*J+smooth*np.outer(g-h,g-h)/(2*nu)


class ActualSurface:
    def __init__(self,B,sites,axes,S,s,R,nu=1e-6,sigma=5e-7):
        self.B=B;self.cloud=Entropy(sites,axes,sigma);self.S=S;self.s=s;self.R=R
        self.C=B.C3;self.O=B.O;self.nu=nu;self.worst=0.
        inside=self.cloud.distance(self.C)
        assert inside@inside/2+sigma*np.log(len(sites))<.495 and np.linalg.norm(self.C-self.O)<S-.001

    def one(self,v):
        v=v/np.linalg.norm(v);B=self.B;C=self.C;O=self.O;S=self.S;cloud=self.cloud;nu=self.nu
        Y,k,j,b=B.section(v[[0,2]])
        d=float(j@v[[0,2]]);jj=np.array([j[0],0.,j[1]])
        A2=np.zeros((3,3));T=np.eye(2)-np.outer(Y-B.C,j)
        A2[np.ix_([0,2],[0,2])]=float(k)/float(b)*(T.T@T)
        eps=2*nu+cloud.sigma*np.log(cloud.count)+2e-9
        def simple(t):
            x=C+t*v;m=4*(d*t-.25);A=-.625+.25*float(primitive(np.asarray(m)))
            n=x-O;ball=(n@n-S*S)/(2*S)
            dist=cloud.distance(x);E=(dist@dist)/2-.5
            return max(A,ball,E),x,m,A,ball,dist,E
        # Bound the zero of the actual regularized maximum using the true
        # distance to the cloud hull. The two shifts bound its smoothing cost.
        low=0.;high=S+np.linalg.norm(C-O)+.1
        for _ in range(34):
            t=(low+high)/2
            if simple(t)[0]>0:high=t
            else:low=t
        upper=high;low=0.;high=upper
        for _ in range(26):
            t=(low+high)/2
            if simple(t)[0]>-eps:high=t
            else:low=t
        lower=low;t=(lower+upper)/2
        for _ in range(20):
            _,x,m,A,ball,dist,E=simple(t)
            sw=float(step(np.asarray(m)));mc=np.clip(m,0.,1.)
            Ha=(sw/max(d*t,1e-18))*A2+120*mc*mc*(1-mc)**2*np.outer(jj,jj)
            ja=A,sw*jj,Ha
            jb=ball,(x-O)/S,np.eye(3)/S
            if max(A,ball)-E>eps+2*nu:
                out=blend(ja,jb,nu)
            else:
                z,gg,HH,res=cloud.jets(x,dist);self.worst=max(self.worst,res)
                out=blend(ja,blend(jb,(z-.5,gg,HH),nu),nu)
            f,g,H=out
            if abs(f)<3e-12:break
            if f>0:upper=t
            else:lower=t
            nxt=t-f/(g@v)
            t=nxt if lower<nxt<upper else (lower+upper)/2
        assert abs(f)<1e-8 and g@v>0
        n=g/np.linalg.norm(g);P=np.eye(3)-np.outer(n,n)
        W=P@H@P/np.linalg.norm(g)
        D=t*(np.eye(3)-np.outer(v,n)/(v@n))
        X=self.s*x+self.R*n
        DX=(self.s*np.eye(3)+self.R*W)@D
        k=np.linalg.eigvalsh(W)[-2:];k=k/(self.s+self.R*k)
        return X,n,DX,k

def tangent(v):
    z=np.eye(3)[np.argmin(abs(v))];a=z-v*(z@v);a/=np.linalg.norm(a)
    return np.column_stack((a,np.cross(v,a)))


def physical_ray(surface,u,seed=None):
    """Invert a single convex outer radial chart, with both residual and conditioning returned."""
    u=u/np.linalg.norm(u);E=tangent(u);C=surface.s*surface.C
    def ev(v):
        X,N,D,k=surface.one(v);dx=X-C;alpha=u@dx
        return X,N,D,k,E.T@dx,alpha
    v=u.copy() if seed is None else seed.copy()
    for it in range(25):
        X,N,D,k,z,a=ev(v);err=np.linalg.norm(z)
        if err<4e-9 and a>0:
            # On a physical ray zeta, rho_zeta= -rho N·zeta'/(N·zeta).
            J=a*(np.eye(3)-np.outer(u,N)/(N@u))
            return X,N,J,k,v,err,it
        V=tangent(v);A=E.T@D@V
        try:delta=V@np.linalg.solve(A,z)
        except np.linalg.LinAlgError:break
        dn=np.linalg.norm(delta);alpha=min(1.,.36/max(dn,1e-16))
        for _ in range(15):
            w=v-alpha*delta;w/=np.linalg.norm(w);xx,_,_,_,zz,aa=ev(w)
            if aa>0 and np.linalg.norm(zz)<err*(1-.01*alpha):
                v=w;break
            alpha*=.5
        else:break
    raise ArithmeticError(f'outer ray residual {err:.6g} after {it+1}')


def marked_direction(B,marks,clock,t,s,R):
    from r940_test_a_joint_area_and_mean_curvature_closure_with_the_true_retimed_material_roll import rotate
    v=np.linspace(B.lo+.00009,B.hi-.00009,18001);V,T,_=B.base(v)
    a=np.unwrap(np.arctan2(T[:,1],T[:,0]));uv=rotate(marks,.86*(1-t)+clock[0]*t)
    arc=s*(v-B.r*a)+R*a+clock[1]*t
    assert np.all(np.diff(arc)>0) and uv[:,0].min()>arc[0] and uv[:,0].max()<arc[-1]
    foot=np.interp(uv[:,0],arc,v);V,T,_=B.base(foot)
    X=s*np.column_stack((V[:,0],uv[:,1]/s,V[:,1]))+R*np.column_stack((T[:,1],np.zeros(len(T)),-T[:,0]))
    raw=np.column_stack((V[:,0],uv[:,1]/s,V[:,1]))-B.C3
    W=X-s*B.C3;return X,W/np.linalg.norm(W,axis=1)[:,None],raw/np.linalg.norm(raw,axis=1)[:,None]


def advance(p,D,old,new,gamma=4.):
    dot=(old*new).sum(axis=1)
    if np.min(dot)<=.5:raise ArithmeticError('too large one-step angular displacement')
    tan=new/dot[:,None]-old
    K=np.exp(-gamma*np.maximum(0.,1-old@old.T));coeff=np.linalg.solve(K,tan)
    w=np.exp(-gamma*np.maximum(0.,1-p@old.T));q=w@coeff
    delta=q-p*(q*p).sum(axis=1)[:,None];v=p+delta
    # d(P_p q)[z]=P_p dq[z]−z(p·q)−p(z·q). Final radial normalization is differentiated.
    I=np.eye(3);P=I-p[:,:,None]*p[:,None,:]
    dq=gamma*np.einsum('ij,jl,jk->ilk',w,coeff,old)
    L=(1.-(p*q).sum(axis=1))[:,None,None]*I+P@dq-p[:,:,None]*q[:,None,:]
    n=np.linalg.norm(v,axis=1);p1=v/n[:,None]
    JJ=(I-p1[:,:,None]*p1[:,None,:])@L/n[:,None,None]
    return p1,JJ@D,np.linalg.cond(K)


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
    allrows=[];surfaces=[];marked=[];sites_by_phase=[]
    times=np.linspace(0,1,q['phases'])
    for j,t in enumerate(times):
        phi=.86*(1-t);P=Price(B,cloud,ns,phi,3.77)
        h,y=[np.exp(np.interp(t,np.linspace(0,1,len(controls)),np.log(controls[:,i]))) for i in range(2)]
        a,m,E=P.moments(h,y)
        if j==0:m0=m;E0=E
        s=np.sqrt(E0/E);R=.955+delta+(m0-s*m)/(4*np.pi)
        sites=np.column_stack((P.xz[:,0],P.pr[:,1],P.xz[:,1]))
        surface=ActualSurface(B,sites,[h,y,h],P.S,s,R)
        known,dirs,seeds=marked_direction(B,marks,q['clock'],t,s,R)
        probes=[surface.one(v)[0] for v in seeds]
        markerr=float(np.max(np.linalg.norm(known-probes,axis=1)))
        print('RAW TRUE PATCH',j,t,s,R,markerr,flush=True)
        surfaces.append(surface);marked.append(dirs);sites_by_phase.append(dict(scale=s,R=R,mark_error=markerr))
    p=np.vstack((bank,marked[0]));mats=np.stack([tangent(v) for v in p]);N=len(p);old=marked[0]
    Ginit=None;traces=[]
    for j,(t,surface) in enumerate(zip(times,surfaces)):
        cond=1.
        if j:
            for h in range(1,9):
                dst=(1-h/8)*marked[j-1]+h/8*marked[j];dst/=np.linalg.norm(dst,axis=1)[:,None]
                p,mats,cond=advance(p,mats,old,dst);old=dst
        assert np.max(np.linalg.norm(p[-len(marks):]-marked[j],axis=1))<2e-9
        X=np.full((N,3),np.nan);NN=X.copy();G=np.full((N,2,2),np.nan);eig=np.full((N,2),np.nan);miss=[]
        seeds=marked_direction(B,marks,q['clock'],t,surface.s,surface.R)[2]
        for i,(u,du) in enumerate(zip(p,mats)):
            try:
                result=physical_ray(surface,u,seeds[i-len(bank)] if i>=len(bank) else None)
            except (ArithmeticError,AssertionError) as ex:
                # Continue the normal-parallel distance from the exactly radial inner body.
                real_R=surface.R;seed=u;hit=False
                try:
                    for frac in np.linspace(0.,1.,13)[1:]:
                        surface.R=real_R*frac
                        result=physical_ray(surface,u,seed);seed=result[4]
                    hit=True
                except (ArithmeticError,AssertionError) as second:
                    miss.append([i,str(ex),str(second)])
                finally:
                    surface.R=real_R
                if not hit:continue
            x,n,J,k,_,_,_=result;X[i]=x;NN[i]=n;Z=J@du;G[i]=Z.T@Z;eig[i]=k
        if j==0:Ginit=G.copy()
        good=np.isfinite(G[:,0,0])&np.isfinite(Ginit[:,0,0])
        if not np.any(good):raise ValueError('no common physical ray was solved')
        L=np.linalg.inv(np.linalg.cholesky(Ginit[good]));vals=np.linalg.eigvalsh(L@G[good]@np.swapaxes(L,1,2))-1
        limits=[float(vals.min()),float(vals.max())];ii=np.column_stack((np.arange(N)[good],np.max(abs(vals),axis=1)));ii=ii[np.argmax(ii[:,1])]
        sig=np.einsum('ij,ij->i',np.cross(mats[:,:,0],mats[:,:,1]),p)
        st=dict(t=float(t),missing=len(miss),first_missing=miss[:5],common=int(good.sum()),gram=limits,worst_address=int(ii[0]),
                mark_error=sites_by_phase[j]['mark_error'],entropy_residual=surface.worst,min_material_jac=float(sig.min()),max_material_jac=float(sig.max()),kernel_condition=float(cond))
        print('SAME WORLD TENSOR',json.dumps(st),flush=True)
        np.savez_compressed(out/f'phase-{j:02d}-complete-material-rays.npz',p=p,X=X,N=NN,G=G,k=eig,material_jac=sig)
        traces.append(st);(out/'whole-physical-ray-summary.json').write_text(json.dumps(traces,indent=2))
if __name__=='__main__':run()

"""Joint physical and intrinsic-distance equations on the actual sewn thin-lid lobe.

This is a search for one initial rotational metric, not a fixed-metric convergence
certificate. All positions and curvature variations are from the same Cartesian
two-jet. The input collar, its implicit transverse roots and acceleration splice
are restored by immutable Git blobs in the workflow.
"""
import argparse,json,time,hashlib
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline,PchipInterpolator
from scipy.integrate import solve_ivp
from scipy.optimize import linprog
from scipy.spatial import cKDTree,ConvexHull
from acceleration import AccelerationGraph
import r940_build_the_complete_inward_core_as_a_true_graph_and_round_its_actual_saddle_rim_before_fitting_the_whole_ball_conditions as old

def scalar_basis(x,u,L,nr,degree):
    z=np.asarray(x)/L;u=np.asarray(u)
    k=5
    knots=np.r_[np.zeros(k+1),np.linspace(0,1,nr-k+1)[1:-1],np.ones(k+1)]
    sp=BSpline(knots,np.eye(nr),k)
    radial=[sp(z,nu=d)/L**d for d in range(3)]
    from numpy.polynomial import Polynomial
    env=Polynomial([0,0,0,64,-192,192,-64])
    v=[env.deriv(d)(z)/L**d for d in range(3)]
    radial=[v[0][:,None]*radial[0],
        v[1][:,None]*radial[0]+v[0][:,None]*radial[1],
        v[2][:,None]*radial[0]+2*v[1][:,None]*radial[1]+v[0][:,None]*radial[2]]
    ph=[np.ones((len(u),1)),np.zeros((len(u),1)),np.zeros((len(u),1))]
    for m in range(1,degree+1):
        a=np.column_stack((np.cos(m*u),np.sin(m*u)))
        b=m*np.column_stack((-np.sin(m*u),np.cos(m*u)))
        ph[0]=np.c_[ph[0],a];ph[1]=np.c_[ph[1],b];ph[2]=np.c_[ph[2],-m*m*a]
    prod=lambda r,a:(r[:,:,None]*a[:,None,:]).reshape(len(u),-1)
    return np.stack([prod(radial[0],ph[0]),prod(radial[1],ph[0]),prod(radial[0],ph[1]),
        prod(radial[2],ph[0]),prod(radial[1],ph[1]),prod(radial[0],ph[2])])

def forms(j):
    T=j[:,1:3].transpose(0,2,1)
    cross=np.cross(j[:,1],j[:,2]);area=np.linalg.norm(cross,axis=1)
    if np.min(area)<=1.e-13:raise ArithmeticError("collapsed actual immersion")
    N=cross/area[:,None];g=np.einsum("nai,naj->nij",T,T);inv=np.linalg.inv(g)
    h=np.empty_like(g)
    h[:,0,0]=np.einsum("na,na->n",N,j[:,3]);h[:,0,1]=h[:,1,0]=np.einsum("na,na->n",N,j[:,4])
    h[:,1,1]=np.einsum("na,na->n",N,j[:,5])
    K=np.linalg.det(h)/np.linalg.det(g)
    li=np.linalg.inv(np.linalg.cholesky(g));white=li@h@li.transpose(0,2,1)
    kap,ev=np.linalg.eigh(white);dirs=li.transpose(0,2,1)@ev
    return dict(T=T,N=N,area=area,g=g,inv=inv,h=h,K=K,kap=kap,dirs=dirs)

def actual_variations(j,dj,a):
    # dj shape (points, six derivatives, xyz, independent Cartesian columns).
    T,N,inv,h,K=a["T"],a["N"],a["inv"],a["h"],a["K"]
    dT=dj[:,1:3].transpose(0,2,1,3)
    dg=np.einsum("naiv,naj->nijv",dT,T)+np.einsum("nai,najv->nijv",T,dT)
    q=np.einsum("na,naiv->niv",N,dT)
    dN=-np.einsum("nai,nij,njv->nav",T,inv,q)
    dh=np.empty_like(dg)
    for i,k,d in [(0,0,3),(0,1,4),(1,1,5)]:
        dh[:,i,k]=np.einsum("na,nav->nv",N,dj[:,d])+np.einsum("nav,na->nv",dN,j[:,d])
        dh[:,k,i]=dh[:,i,k]
    det=np.linalg.det(a["g"])
    dK=(h[:,1,1,None]*dh[:,0,0]+h[:,0,0,None]*dh[:,1,1]
        -2*h[:,0,1,None]*dh[:,0,1])/det[:,None]-K[:,None]*np.einsum("nij,njiv->nv",inv,dg)
    dk=np.empty((len(j),2,dj.shape[-1]))
    for k in (0,1):
        v=a["dirs"][:,:,k]
        dk[:,k]=np.einsum("ni,nijv,nj->nv",v,dh-a["kap"][:,k,None,None,None]*dg,v)
    return dg,dK,dk

class Problem:
    def __init__(self,c,config):
        self.c=c;self.cfg=config;self.w=AccelerationGraph(c)
        self.w.delta[1:]*=np.array(config["seam_width_factors"])
        self.w.tail[1:]=config["tail_fraction"]*self.w.W[1:]
        self.Lx=float(self.w.X[-1]);self.nr=config["radial_columns"];self.m=config["angular_degree"]
        self.nb=self.nr*(1+2*self.m);self.np=3*self.nb;self.ns=self.nb;self.nk=config["curvature_columns"]
        self.n=self.np+self.ns+1+self.nk
        self.s0=None;self.total_evaluations=0
        k=3;knots=np.r_[np.zeros(k+1),np.linspace(0,1,self.nk-k+1)[1:-1],np.ones(k+1)]
        self.kbasis=BSpline(knots,np.eye(self.nk),k)
        self.hard=old.hard(c,32,127)
        self.ht={sgn:cKDTree(self.hard[0]+sgn*c["target_reach"]*self.hard[1]) for sgn in (-1,0,1)}
        self.tables=old.meridians(c,513)
        self.orders=((1,0,1),(-1,0,1),(0,1,1),(0,-1,1),(1,-1,2),(-1,1,2))
    def raw(self,x,u):
        self.total_evaluations+=len(x)
        return self.w.evaluate(np.asarray(x),np.asarray(u),0.,0.)
    def layout(self,tag,nr,nu,shift):
        xx=np.concatenate([a+(b-a)*(np.arange(nr)+.5)/nr for a,b in zip(self.w.X[:-1],self.w.X[1:])])
        x,u=np.meshgrid(xx,2*np.pi*(np.arange(nu)+shift)/nu,indexing="ij")
        x=x.ravel();u=u.ravel()
        # New physical changes can alter the already located narrow seam peaks.
        extra_x=[];extra_u=[]
        for i in range(1,6):
            for zz in (0.,.24*self.w.delta[i],self.w.delta[i],.38*self.w.tail[i],self.w.tail[i]):
                for angle in (1.608612881353996,4.779566213949302,5.311091823053639,2*np.pi*.419):
                    extra_x.append(self.w.X[i-1]+zz);extra_u.append(angle+shift*.00017)
        x=np.r_[x,extra_x];u=np.r_[u,extra_u]
        j=self.raw(x,u)
        B=scalar_basis(x,u,self.Lx,self.nr,self.m)
        dj=np.zeros((len(x),6,3,self.np))
        for a in range(3):dj[:,:,a,a::3]=B.transpose(1,0,2)
        return dict(tag=tag,x=x,u=u,j=j,B=B,dj=dj)
    def initialize_distance(self,out):
        xx=np.unique(np.r_[0.,self.Lx,*[np.linspace(a,b,21) for a,b in zip(self.w.X[:-1],self.w.X[1:])]])
        u=2*np.pi*(np.arange(41)+.271)/41
        x,uu=np.meshgrid(xx,u,indexing="ij");j=self.raw(x.ravel(),uu.ravel());a=forms(j)
        speed=np.sqrt(1/a["inv"][:,0,0]).reshape(len(xx),len(u))
        v=np.exp(np.mean(np.log(speed),axis=1));v[0]=1.;v[-1]=1.
        velocity=PchipInterpolator(xx,v)
        self.s0=velocity.antiderivative();self.L0=float(self.s0(self.Lx)-self.s0(0.))
        np.savez_compressed(out/"new-distance-initialization.npz",x=xx,u=u,actual=j,speed=speed,mean_speed=v)
    def sigma(self,lay,z):
        x,B=lay["x"],lay["B"];q=x/self.Lx
        a=q*q*q*(10-15*q+6*q*q);ap=30*q*q*(1-q)**2/self.Lx
        sv=self.s0(x)-self.s0(0.)+z[self.np:self.np+self.ns]@B[0].T+z[self.np+self.ns]*a
        sgrad=np.column_stack((self.s0.derivative()(x),np.zeros(len(x))))
        sgrad+=np.einsum("dnb,b->nd",B[1:3],z[self.np:self.np+self.ns])
        sgrad[:,0]+=z[self.np+self.ns]*ap
        ds=np.zeros((len(x),self.n));ds[:,self.np:self.np+self.ns]=B[0]
        dsg=np.zeros((len(x),2,self.n));dsg[:,:,self.np:self.np+self.ns]=B[1:3].transpose(1,0,2)
        ds[:,self.np+self.ns]=a;dsg[:,0,self.np+self.ns]=ap
        return sv,sgrad,ds,dsg,self.L0+z[self.np+self.ns]
    def endpoint(self,z,jac):
        L=self.L0+z[self.np+self.ns];kc=z[-self.nk:];q=self.c["rho"]
        f0=q*(1+q*q);fp0=(1+3*q*q)/(1+q*q)
        m=self.nk+1;v0=np.zeros((2,m));v0[1,-1]=fp0
        state=np.r_[f0,L*fp0,v0.ravel()]
        def rhs(t,y):
            B=self.kbasis(t);k=B@kc;f,ft=y[:2];v=y[2:].reshape(2,m)
            force=np.zeros(m);force[:self.nk]=-L*L*f*B;force[-1]=-2*L*k*f
            dv=np.stack((v[1],-L*L*k*v[0]+force))
            return np.r_[ft,-L*L*k*f,dv.ravel()]
        sol=solve_ivp(rhs,(0.,1.),state,rtol=2e-12,atol=2e-14,dense_output=True,max_step=.025)
        if not sol.success:raise ArithmeticError(sol.message)
        y=sol.y[:,-1];f,ft=y[:2];v=y[2:].reshape(2,m)
        r=np.array([(f-self.c["hole"])/f0,(ft/L-1.)/fp0])
        J=np.zeros((2,self.n))
        J[0,-self.nk:]=v[0,:self.nk]/f0;J[1,-self.nk:]=v[1,:self.nk]/L/fp0
        J[0,self.np+self.ns]=v[0,-1]/f0
        J[1,self.np+self.ns]=(v[1,-1]/L-ft/L**2)/fp0
        return r,J,dict(f_end=float(f),fp_end=float(ft/L),minimum_f=float(sol.sol(np.linspace(0,1,401))[0].min()),L=float(L))
    def state(self,lay,z,jac=False):
        j=lay["j"]+np.einsum("dnb,ba->nda",lay["B"],z[:self.np].reshape(self.nb,3))
        a=forms(j);sv,sg,ds,dsg,L=self.sigma(lay,z)
        if L<=0:raise ArithmeticError("nonpositive proposed distance")
        t=sv/L
        if min(t)<-1e-10 or max(t)>1+1e-10:raise ArithmeticError("distance left its prescribed endpoint interval")
        t=np.clip(t,0,1);B=self.kbasis(t);Bt=self.kbasis(t,nu=1);kc=z[-self.nk:]
        k=B@kc;kt=Bt@kc
        v=np.einsum("nij,nj->ni",a["inv"],sg);eg=np.einsum("ni,ni->n",sg,v)
        e1=eg-1.;e2=(a["K"]-k)/4.
        er,ej,estat=self.endpoint(z,jac)
        res=np.r_[e1,e2,er]
        info=dict(tag=lay["tag"],objective=float(abs(res).max()),eikonal=float(abs(e1).max()),
             curvature_radial=float(abs(e2).max()),endpoint_residual=er.tolist(),curvature=float(abs(a["kap"]).max()),
             minimum_area=float(a["area"].min()),minimum_distance_x_speed=float(v[:,0].min()),**estat)
        if not jac:return res,info,j,a,None,None
        dg,dK,dcurv=actual_variations(j,lay["dj"],a)
        J1=2*np.einsum("ni,niv->nv",v,dsg)
        J1[:,:self.np]-=np.einsum("ni,nijv,nj->nv",v,dg,v)
        J2=-(kt/L)[:,None]*ds;J2[:,:self.np]+=dK
        J2[:,self.np+self.ns]+=kt*sv/L**2
        J2[:,-self.nk:]-=B;J2/=4.
        return res,info,j,a,np.r_[J1,J2,ej],dcurv
    def geometry_gate(self,j,a):
        r=self.c["target_reach"];P=j[:,0];N=a["N"];S={s:P+s*r*N for s in (-1,0,1)}
        trees={s:cKDTree(v) for s,v in S.items()}
        lo=[];hi=[];selfg=[]
        for aa,bb,f in self.orders:
            lo.append(float((old.near_static(S[aa],self.tables[bb])-f*r).min()))
            hi.append(float((self.ht[bb].query(S[aa])[0]-f*r).min()))
            selfg.append(float((trees[bb].query(S[aa])[0]-f*r).min()))
        Dlo=float(old.far_static(S[-1],self.c).max())
        joined=np.r_[S[-1],self.hard[0]-r*self.hard[1]]
        hull=joined[ConvexHull(joined).vertices];maxd=0.
        for start in range(0,len(joined),128):
            dd=joined[start:start+128,None]-hull[None];maxd=max(maxd,float(np.sqrt(np.einsum("nma,nma->nm",dd,dd).max())))
        return dict(lower_gaps=lo,upper_gaps=hi,self_gaps=selfg,diameter_upper_finite=max(Dlo,maxd+2*r))

def write_json(path,d):
    path.write_text(json.dumps(d,allow_nan=False,indent=2)+"\n")
def main(config,out):
    out.mkdir(exist_ok=True,parents=True);started=time.perf_counter()
    cfg=json.loads(config.read_text());c=json.loads(Path("core.json").read_text());p=Problem(c,cfg)
    p.initialize_distance(out)
    work=p.layout("work",cfg["work_radial_per_piece"],cfg["work_angles"],.193)
    held=p.layout("held",cfg["held_radial_per_piece"],cfg["held_angles"],.617)
    z=np.zeros(p.n);sv,_,_,_,L=p.sigma(work,z);B=p.kbasis(sv/L)
    z[-p.nk:]=np.linalg.lstsq(B,forms(work["j"])["K"],rcond=1e-11)[0]
    np.savez_compressed(out/"initial-actual-inputs.npz",work_x=work["x"],work_u=work["u"],work_j=work["j"],
        held_x=held["x"],held_u=held["u"],held_j=held["j"],initial_parameters=z)
    r,info,j,a,J,dk=p.state(work,z,True);rh,ih,jh,ah,_,_=p.state(held,z)
    g0=p.geometry_gate(jh,ah);rows=[dict(iteration=-1,work=info,held=ih,geometry=g0)]
    print("NEW_STATIC_INITIAL",json.dumps(rows[-1],allow_nan=False),flush=True)
    # One genuinely new differential check on this exact retained physical object.
    rng=np.random.default_rng(860612);v=rng.normal(size=p.n)
    v[:p.np]*=.003;v[p.np:p.np+p.ns]*=.004;v[p.np+p.ns]*=.004;v[-p.nk:]*=.03
    eps=3e-5
    plus=p.state(work,z+eps*v)[0];minus=p.state(work,z-eps*v)[0]
    fd=(plus-minus)/(2*eps);ad=J@v
    fd_error=float(np.max(abs(fd-ad)/(1+abs(fd)+abs(ad))))
    write_json(out/"new-differential-check.json",dict(relative_error=fd_error,step=eps,columns=p.n))
    np.savez_compressed(out/"new-differential-check.npz",direction=v,finite_difference=fd,analytic=ad)
    if fd_error>3e-6:raise ArithmeticError(("new exact two-jet Jacobian",fd_error))
    baseline_pen=min(g0["lower_gaps"]+g0["upper_gaps"]+g0["self_gaps"])
    geom_floor=min(-1e-8,baseline_pen-1e-8);curvature_limit=max(cfg["curvature_limit"],ih["curvature"]+1e-8,info["curvature"]+1e-8)
    diameter_limit=max(c["diameter_limit"],g0["diameter_upper_finite"]+1e-8)
    for it in range(cfg["steps"]):
        r,info,j,a,J,dk=p.state(work,z,True)
        m=len(r);A=np.r_[np.c_[J,-np.ones(m)],np.c_[-J,-np.ones(m)]]
        b=np.r_[-r,r]
        # Both eigenvalues, both signs, at every current physical work point.
        cur=np.zeros((2*len(j),p.n));cur[:,:p.np]=dk.reshape(2*len(j),p.np)
        kval=a["kap"].ravel()
        A=np.r_[A,np.c_[cur,np.zeros(len(cur))],np.c_[-cur,np.zeros(len(cur))]]
        b=np.r_[b,curvature_limit-kval,curvature_limit+kval]
        bounds=[(-.02,.02)]*p.np+[(-.04,.04)]*p.ns+[(-.05,.05)]+[(-.2,.2)]*p.nk+[(0,None)]
        fun=np.r_[np.zeros(p.n),1.]
        lp=linprog(fun,A_ub=A,b_ub=b,bounds=bounds,method="highs")
        write_json(out/f"step-{it:02d}-linear.json",dict(success=lp.success,status=int(lp.status),message=lp.message,
            predicted=float(lp.fun) if lp.success else None))
        np.savez_compressed(out/f"step-{it:02d}-actual-linear-system.npz",parameters=z,residual=r,jacobian=J,
            inequality_matrix=A,inequality_rhs=b,direction=lp.x[:-1] if lp.success else np.zeros(p.n))
        if not lp.success:break
        d=lp.x[:-1];accepted=False;trials=[]
        for scale in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
            zz=z+scale*d
            try:
                rr,ii,jj,aa,_,_=p.state(work,zz)
                r2,i2,j2,a2,_,_=p.state(held,zz)
                gg=p.geometry_gate(j2,a2)
                finite=bool(all(np.isfinite(x) for x in [ii["objective"],i2["objective"],i2["curvature"],gg["diameter_upper_finite"]]))
                take=finite and max(ii["objective"],i2["objective"])<max(info["objective"],ih["objective"])-1e-9
                take=take and max(ii["curvature"],i2["curvature"])<=curvature_limit+2e-8
                take=take and min(gg["lower_gaps"]+gg["upper_gaps"]+gg["self_gaps"])>=geom_floor
                take=take and gg["diameter_upper_finite"]<=diameter_limit+1e-8 and i2["minimum_distance_x_speed"]>0
                trials.append(dict(scale=scale,work=ii,held=i2,geometry=gg,accepted=bool(take)))
                np.savez_compressed(out/f"step-{it:02d}-trial-{len(trials):02d}.npz",parameters=zz,work_actual=jj,held_actual=j2)
                if take:
                    z=zz;ih=i2;accepted=True;rows.append(dict(iteration=it,**trials[-1]));break
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
                trials.append(dict(scale=scale,error=str(e),accepted=False))
        write_json(out/f"step-{it:02d}-actual-trials.json",trials)
        write_json(out/"accepted-history.json",rows)
        print("NEW_STATIC_STEP",json.dumps(dict(iteration=it,accepted=accepted,last=trials[-1]),allow_nan=False),flush=True)
        if not accepted:break
    r,info,j,a,_,_=p.state(work,z);rh,ih,jh,ah,_,_=p.state(held,z)
    np.savez_compressed(out/"complete-new-final-state.npz",parameters=z,work_actual=j,held_actual=jh,
        work_residual=r,held_residual=rh,distance_nodes=p.s0.x,distance_coefficients=p.s0.c,
        material_breaks=p.w.X,chosen_seam_widths=p.w.delta,chosen_seam_tails=p.w.tail)
    summary=dict(scope="new initial rotational-metric search, not common-g completion",work=info,held=ih,
        geometry=p.geometry_gate(jh,ah),accepted_steps=len(rows)-1,actual_seed_queries=p.total_evaluations,
        seconds=time.perf_counter()-started,jacobian_error=fd_error,parameter_count=p.n,
        source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    write_json(out/"summary.json",summary)
    print("NEW_STATIC_RESULT",json.dumps(summary,allow_nan=False),flush=True)
if __name__=="__main__":
    q=argparse.ArgumentParser();q.add_argument("--config",type=Path,required=True);q.add_argument("--out",type=Path,required=True)
    args=q.parse_args();main(args.config,args.out)

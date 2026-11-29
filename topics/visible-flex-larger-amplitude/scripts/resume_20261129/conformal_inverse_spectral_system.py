"""Complete angular Gauss on every source radial node and nonlinear restoration of all three true endpoint constraints."""
import numpy as np
from scipy.linalg import solve
from scipy.optimize import least_squares
import codazzi_global_potential as base
import codazzi_projected_gauss_system as legacy
import conformal_inverse_material as cm
import conformal_inverse_world as cw
import conformal_inverse_tangent as tangent


FAIL=(ArithmeticError,ValueError,np.linalg.LinAlgError)


def sheets(o,phi,ids):
    a=o["a"][ids];b=o["b"][ids];y=o["y"][ids]
    n=np.arange(1,1+a.shape[1]);co=np.cos(n[:,None]*phi);si=np.sin(n[:,None]*phi)
    A=o["a0"][ids,None]+a@co;B=o["m"][ids,None]+b@co;Y=y@si
    G=A*B-Y*Y+o["etap"][ids,None]
    Gp=-(a*n)@si*B-A*((b*n)@si)-2*Y*((y*n)@co)
    cur=.5*(abs(A+B)+np.sqrt((A-B)**2+4*Y*Y))/(cm.A*np.exp(o["x"][ids,None]))
    return G,Gp,cur


def gates(o,goal):
    f=o["facts"]
    return np.array([f["rho_end"]-1.,f["even_angle"],f["odd_angle"]-goal])


class Optimize:
    def __init__(self,s,sp,family):
        self.s=s;self.sp=sp;self.family=family
        self.phi=2*np.pi*(np.arange(4*s.N+1)+.29)/(4*s.N+1)
        self.scale=np.r_[np.full(base.nword(sp)-2,.04),.0015,.0015,
                 np.full(sp["cells"]-1,.17),.045,.12,.12,.13,.13]
        self.nrows=None

    def vector(self,z,goal,ref):
        op=self.s.evolve(z,goal);f=op["facts"]
        nd=len(op["t"]);ids=np.arange(nd)
        g,gp,k=sheets(op,self.phi,ids);gscale=np.sqrt(g.size)
        closure=gates(op,goal)
        # Both signs and the full constant angular row enter the solve.
        blocks=[g.ravel()/self.sp["gauss_scale"]/gscale,
              gp.ravel()/self.sp["gauss_derivative_scale"]/gscale,
              np.maximum(.03*k-1,0.).ravel()*self.sp["curvature_weight"]/gscale,
              np.max(abs(g),axis=1)/np.sqrt(len(ids))/.22,
              np.max(abs(gp),axis=1)/np.sqrt(len(ids))/1.5,
              closure*[self.sp["density_weight"],self.sp["spoke_weight"],self.sp["tilt_weight"]],
              self.sp["position_weight"]*np.array(f["two_spokes"])/cm.B,
              np.array([30*max(0.,-f["flat_log_budget"]),9*f["angular_rim"],
                      7*f["consistency"][0]["scalar_consistency"],7*f["consistency"][1]["scalar_consistency"],
                      5*f["picard"]]),self.sp["predictor"]*(z-ref)/self.scale]
        v=np.concatenate(blocks)
        if not np.isfinite(v).all():raise FloatingPointError("nonfinite full inverse field residual")
        return v,op

    def jacobian(self,z,goal,o,D):
        # Direct differential of the actual finite interval IVPs, physical
        # angle on both meridians, entire radial metric and full Gauss field.
        d=tangent.apply(self.s,z,goal,o,D);sp=self.sp;n=self.s.n;t=o["t"];K=D.shape[1]
        ids=np.arange(len(t))
        co=np.cos(n[:,None]*self.phi);si=np.sin(n[:,None]*self.phi)
        def ang(u,h):
            return np.einsum("tnk,na->tak",u[ids],h,optimize=True)
        A=o["a0"][ids,None]+o["a"][ids]@co;B=o["m"][ids,None]+o["b"][ids]@co;Y=o["y"][ids]@si
        Ap=-(o["a"][ids]*n)@si;Bp=-(o["b"][ids]*n)@si;Yp=(o["y"][ids]*n)@co
        a=d["a0"][ids,None,:]+ang(d["a"],co);b=d["m"][ids,None,:]+ang(d["b"],co);y=ang(d["y"],si)
        ap=-ang(d["a"],n[:,None]*si);bp=-ang(d["b"],n[:,None]*si);yp=ang(d["y"],n[:,None]*co)
        G,Gp,k=sheets(o,self.phi,ids);scale=np.sqrt(G.size)
        J=A[:,:,None]*b+B[:,:,None]*a-2*Y[:,:,None]*y+d["etap"][ids,None,:]
        Jp=Ap[:,:,None]*b+B[:,:,None]*ap+A[:,:,None]*bp+Bp[:,:,None]*a-2*(Y[:,:,None]*yp+Yp[:,:,None]*y)
        root=np.sqrt((A-B)**2+4*Y**2)
        numer=(A-B)[:,:,None]*(a-b)+4*Y[:,:,None]*y
        den=2*cm.A*np.exp(o["x"][ids,None,None])
        dk=(np.sign(A+B)[:,:,None]*(a+b)+np.divide(numer,root[:,:,None],out=np.zeros_like(numer),
                       where=root[:,:,None]>1e-14))/den-k[:,:,None]*d["x"][ids,None,:]
        row=np.arange(len(ids));im=np.argmax(abs(G),axis=1);ip=np.argmax(abs(Gp),axis=1)
        pe=cm.right(o["a0"]+o["a"][:,n%2==0].sum(axis=1),t);po=cm.right(o["a"][:,n%2==1].sum(axis=1),t)
        ep=cm.right(d["a0"]+d["a"][:,n%2==0].sum(axis=1),t);od=cm.right(d["a"][:,n%2==1].sum(axis=1),t)
        rr=cm.A*np.exp(o["x"]);phase=np.exp(1j*po)
        cp=(rr*phase)[:,None]*(np.cos(pe)[:,None]*d["x"]-np.sin(pe)[:,None]*ep+1j*np.cos(pe)[:,None]*od)
        dc=np.trapz(cp,t,axis=0)
        if o["facts"]["flat_log_budget"]>0:dc-=rr[-1]*d["x"][-1]
        j=int(np.argmax(abs(o["b"][-1])))
        # Picard's last numerical update is monitored as an error indicator.
        # It is not an extra geometric equation in the continuous Newton system.
        last=np.stack([30*d["x"][-1]*(o["facts"]["flat_log_budget"]<0),
                  9*np.sign(o["b"][-1,j])*d["b"][-1,j],
                  7*d["As"][0]["consistency"],7*d["As"][1]["consistency"],np.zeros(K)])
        blocks=[J.reshape(-1,K)/sp["gauss_scale"]/scale,Jp.reshape(-1,K)/sp["gauss_derivative_scale"]/scale,
                (.03*dk*(.03*k>1)[:,:,None]).reshape(-1,K)*sp["curvature_weight"]/scale,
                np.sign(G[row,im])[:,None]*J[row,im]/np.sqrt(len(ids))/.22,
                np.sign(Gp[row,ip])[:,None]*Jp[row,ip]/np.sqrt(len(ids))/1.5,
                np.stack((sp["density_weight"]*d["rho"][-1],-sp["spoke_weight"]*ep[0],-sp["tilt_weight"]*od[0])),
                sp["position_weight"]*np.stack((dc.real,dc.imag))/cm.B,last,sp["predictor"]*D/self.scale[:,None]]
        return np.vstack(blocks)

    def initialize(self,z,goal):
        try:
            o=self.s.evolve(z,goal);return z.copy(),o,1.
        except FAIL:pass
        # This homotopy changes a free, published lifting word. Any loss of
        # tilt is charged against the unchanged physical goal.
        for u in (.75,.50,.30,.15,.06,0.):
            q=u*z.copy();q[-5]=u*(goal+z[-5])-goal
            try:return q,self.s.evolve(q,goal),float(u)
            except FAIL:continue
        raise ArithmeticError("even the zero angular inverse core is unavailable")

    def constraint_jacobian(self,z,goal,op,D):
        d=tangent.apply(self.s,z,goal,op,D);n=self.s.n;t=op["t"]
        ep=cm.right(d["a0"]+d["a"][:,n%2==0].sum(axis=1),t)
        od=cm.right(d["a"][:,n%2==1].sum(axis=1),t)
        return np.stack((d["rho"][-1],-ep[0],-od[0]))

    def project(self,z,goal):
        # These are the actual three nonlinear endpoint equations. The five
        # original physical controls remain free; no new metric is fitted
        # during a physical phase and no failed equation is replaced by zero.
        select=np.arange(len(z)-5,len(z));x0=z[select]/self.scale[select]
        D=np.zeros((len(z),5));D[select,np.arange(5)]=self.scale[select]
        weights=np.array([100.,60.,60.]);cache={}
        def field(x):
            if "x" not in cache or not np.array_equal(x,cache["x"]):
                q=z.copy();q[select]=x*self.scale[select]
                o=self.s.evolve(q,goal)
                cache.update(x=x.copy(),q=q,o=o)
            return cache["q"],cache["o"]
        _,initial=field(x0);start=gates(initial,goal)
        if np.max(abs(start))<=self.sp["constraint_tolerance"]:
            return z.copy(),initial,dict(evaluations=0,start=start.tolist(),end=start.tolist(),
                packet_words=z[-5:].tolist(),restored=True)
        guess=x0.copy();delta=1-initial["facts"]["rho_end"]
        fees=np.asarray(initial["facts"]["pulse_fee"][2:])
        if abs(delta)>1e-7 and np.max(abs(guess[-2:]))<.1:
            j=int(np.argmax(fees*np.sign(delta)))
            if fees[j]*delta>0:
                guess[j+3]=min(1.6,np.sqrt(abs(delta/fees[j]))/self.scale[-2+j])
        def residual(x):
            try:
                q,o=field(x);return weights*gates(o,goal)
            except FAIL:
                return np.full(3,4e4+np.linalg.norm(x))
        def derivative(x):
            try:
                q,o=field(x);return weights[:,None]*self.constraint_jacobian(q,goal,o,D)
            except FAIL:
                return np.zeros((3,5))
        candidates=[(float(np.max(abs(start))),z.copy(),initial)]
        fit=least_squares(residual,guess,jac=derivative,method="trf",
             max_nfev=self.sp["constraint_evals"],ftol=1e-12,xtol=1e-12,gtol=1e-12,x_scale="jac")
        try:
            q,o=field(fit.x);candidates.append((float(np.max(abs(gates(o,goal)))),q.copy(),o))
        except FAIL:pass
        error,q,o=min(candidates,key=lambda x:x[0])
        fact=dict(evaluations=int(fit.nfev),start=start.tolist(),end=gates(o,goal).tolist(),
                  packet_words=q[-5:].tolist(),restored=bool(error<=self.sp["constraint_tolerance"]))
        if not fact["restored"]:
            raise ArithmeticError("actual nonlinear endpoint restoration residual="+repr(fact))
        return q,o,fact

    def calibrate(self,z,goal,ref):
        return self.project(z,goal)

    def fit(self,z,goal,seed):
        z,o,fraction=self.initialize(z,goal);z,o,entry=self.project(z,goal)
        ref=z.copy();sp=self.sp;rng=np.random.default_rng(seed);rec=[];lam=sp["damping"];n=len(z)
        prefix=n-5;axes=rng.permutation(prefix);cur=0
        Dc=np.zeros((n,5));Dc[np.arange(prefix,n),np.arange(5)]=self.scale[-5:]
        failures=[];constraint_differentials=[]
        for it in range(sp["iterations"]):
            v,o=self.vector(z,goal,ref);cost=float(v@v);batch=min(prefix,sp["block_columns"]-5)
            if cur+batch>prefix:axes=rng.permutation(prefix);cur=0
            cols=np.r_[axes[cur:cur+batch],np.arange(prefix,n)];cur+=batch
            D=np.zeros((n,len(cols)));D[cols,np.arange(len(cols))]=self.scale[cols]
            if len(cols)<n:
                ex=rng.normal(size=(n,2))*self.scale[:,None]/np.sqrt(n)
                if np.any(ref!=z):ex[:,0]=(z-ref)/max(np.linalg.norm((z-ref)/self.scale),1e-16)
                D=np.column_stack((D,ex))
            if it>=sp["iterations"]-sp["full_steps"]:D=np.diag(self.scale)
            block=sp["exact_directions"]
            jac=np.column_stack([self.jacobian(z,goal,o,D[:,j:j+block]) for j in range(0,D.shape[1],block)])
            Jc=self.jacobian(z,goal,o,Dc)
            offset=-n-10;scales=np.array([sp["density_weight"],sp["spoke_weight"],sp["tilt_weight"]])
            Cd=jac[offset:offset+3]/scales[:,None]
            Cc=Jc[offset:offset+3]/scales[:,None]
            inverse=np.linalg.pinv(Cc,rcond=1e-12)
            correction=inverse@Cd
            singular=np.linalg.svd(Cc,compute_uv=False)
            rank=int(np.count_nonzero(singular>1e-12*singular[0])) if len(singular) and singular[0]>0 else 0
            constraint_differentials.append(dict(iteration=it,control_rank=rank,
                control_singular_values=singular.tolist(),
                maximum_tangent_residual=float(np.max(abs(Cd-Cc@correction)))))
            # At row rank three this is the endpoint-constraint tangent
            # projection. The actual finite rank and remainder are reported.
            # Every finite trial is independently restored nonlinearly too.
            D=D-Dc@correction;jac=jac-Jc@correction
            sc=np.maximum(np.linalg.norm(jac,axis=0),1e-8);J=jac/sc;H=J.T@J
            H.flat[::len(sc)+1]+=lam
            try:step=D@(solve(H,-J.T@v,assume_a="pos",check_finite=False)/sc)
            except FAIL:
                lam*=4;rec.append([it,cost,0.,lam]);continue
            f=min(1.,sp["step_radius"]/max(np.linalg.norm(step/self.scale),1e-18));ok=0.
            for trial in range(sp["line_search"]):
                try:
                    cand,co,cr=self.project(z+f*step,goal)
                    w,_=self.vector(cand,goal,ref)
                    if w@w<cost:z=cand;ok=f;break
                except FAIL as e:
                    failures.append(dict(iteration=it,trial=trial,scale=float(f),error=str(e)))
                f*=.5
            lam=max(1e-9,.75*lam) if ok else min(1e4,4*lam)
            rec.append([it,cost,ok,lam])
        z,o,cal=self.project(z,goal);er,o=self.vector(z,goal,ref)
        nmode=self.s.N
        G,Gp,k=sheets(o,2*np.pi*np.arange(4*nmode+1)/(4*nmode+1),np.arange(len(o["t"])))
        coefficients=np.fft.rfft(G,axis=1)/G.shape[1]
        angular_bound=abs(coefficients[:,0])+2*np.sum(abs(coefficients[:,1:]),axis=1)
        return z,dict(cost=float(er@er),iterations=rec,accepted=sum(q[2]>0 for q in rec),
                  calibrated=cal,entry_constraints=entry,restoration_failures=failures,
                  constraint_differentials=constraint_differentials,
                  analytic_last_columns=len(z),implicit_rim_denominators=[w["implicit_denominator"] for w in o["facts"]["consistency"]],
                  entry_fraction=fraction,real_tilt=o["facts"]["tilt"],goal=goal,
                  full_source_radial_nodes=len(o["t"]),complete_angular_nodes=4*nmode+1,
                  gauss_degree=2*nmode,maximum_angular_coefficient_sum_bound=float(np.max(angular_bound)),
                  angular_bound_scope="Floating coefficient-sum evaluation of the complete exact angular polynomial formula at the recorded source radial nodes; no outward roundoff enclosure, radial-interior certificate or world-metric certificate.",
                  maximum_G=float(np.max(abs(G))),maximum_Gphi=float(np.max(abs(Gp))),
                  maximum_Gmean=float(np.max(abs(G.mean(axis=1)))),
                  maximum_Gcomplement=float(np.max(abs(G-G.mean(axis=1)[:,None]))),
                  maximum_intrinsic_shape_curvature=float(np.max(k)),inverse_design=o["facts"])

    def physical(self,z,goal,seed):
        sp=self.sp;rng=np.random.default_rng(seed)
        ps=dict(probe_radii=sp["physical_radii"],probe_angles=sp["physical_angles"],
                probe_phases=sp["physical_phases"])
        def merit(q):
            src=self.s.evolve(q,goal);field=cw.Frozen(src)
            w=cw.build(field,sp["physical_radial"],sp["physical_world_angles"],self.s.N)
            got=legacy.probe(w,ps);f=src["facts"];g=got["holonomy"]
            score=(2*got["maximum_gram"]+.7*got["maximum_design_gram"]+
                    sp["physical_tilt_weight"]*abs(w.theta-goal)+.32*g["connection"]+.08*g["connection_phi"]+
                    .32*max(0.,.03*got["maximum_curvature"]-1)+.16*max(0.,.03*got["maximum_normal_chord"]-1)+
                    5*np.linalg.norm(gates(src,goal))+5*np.linalg.norm(f["two_spokes"])/cm.B+
                    25*max(0.,-f["flat_log_budget"]))
            return score,dict(objective=float(score),actual_initial_gram=got["maximum_gram"],
                physical_curvature=got["maximum_curvature"],normal_chord=got["maximum_normal_chord"],
                tilt=w.theta,metric=field.metric_identity,shape=field.shape_identity)
        v,o,fraction=self.initialize(z,goal);v,o,initial_projection=self.project(v,goal);best,measure=merit(v)
        logs=[dict(candidate="initial",**measure)];j=base.nword(sp)
        for turn in range(sp["physical_sweeps"]):
            dirs=[]
            for i in (j-2,j-1,len(z)-5,len(z)-4,len(z)-3):
                d=np.zeros(len(z));d[i]=self.scale[i];dirs.append(d)
            for sl in (slice(0,j-2),slice(j,len(z)-5),slice(0,len(z))):
                d=np.zeros(len(z));d[sl]=rng.normal(size=len(d[sl]))
                d=d*self.scale/max(np.linalg.norm(d),1e-12);dirs.append(d)
            for k,d in enumerate(dirs):
                parent=v.copy()
                for sign in (-1,1):
                    q=parent+sign*sp["physical_step"]*d/(turn+1)
                    try:
                        q,qo,projection=self.project(q,goal)
                        score,item=merit(q);logs.append(dict(sweep=turn,direction=k,sign=sign,constraints=projection,**item))
                        if score<best:best=score;v=q
                    except FAIL as e:logs.append(dict(sweep=turn,direction=k,sign=sign,error=str(e)))
        return v,dict(entry_fraction=fraction,entry_constraints=initial_projection,score=best,candidates=logs)

"""Exchange actual fixed-metric and rolling-ray cuts on the differential of a curved primitive position family."""
import numpy as np
from scipy.optimize import linprog
import r938_fit_the_single_closed_spindle_bridge_with_whole_ring_tangent_norms_and_ordered_normal_balls as prev

fit=prev.fit


class Space:
    def __init__(self,model,ref,spec,pieces,curvature):
        self.model=model;self.t,self.u=prev.gridspec(spec);self.nr=len(self.t);self.na=len(self.u)
        self.size=model.size;self.w=np.ones(self.na)/self.na;self.L=model.L;self.base_pole=model.middle.H
        self.pieces=pieces;self.donor_k=curvature;self.end=model.boundary_correction(self.u);self.ref=ref
        self.w2,self.radius,self.K=ref.values(self.t)
        self.scale=np.stack((1/np.sqrt(self.w2),1/self.radius),axis=1)

    def state(self,x):
        return self.model.evaluate(self.t,self.u,x,self.end)[0]

    def linearize(self,x):
        # Every column differentiates the same finite trigonometric position and its two physical derivatives.
        self.base=self.state(x)
        self.jac=np.stack([self.model.variation(self.t,self.u,x,e).reshape(6,-1,3) for e in np.eye(self.size)])
        rng=np.arange(1,self.size+1);v=np.sin(rng);v/=np.linalg.norm(v);h=2.e-6
        dv=(self.state(x+h*v)-self.state(x-h*v))/(2*h)
        J=self.affine(v)-self.base
        return np.linalg.norm(dv-J,axis=-1).max(axis=(1,2)).tolist()

    def world(self,k,ids,vec):
        return np.einsum('fic,ic->if',self.jac[:,k,ids],vec,optimize=True)

    def affine(self,dx):
        return self.base+np.einsum('f,fjic->jic',dx,self.jac,optimize=True).reshape(self.base.shape)

    def fixed(self,W):
        D=np.stack((W[1],W[2]),axis=-1)*self.scale[:,None,None,:]
        G=np.swapaxes(D,-1,-2)@D
        val,ray=np.linalg.eigh(G)
        return D,G,val,ray

    def report(self,x,opt,fields=False):
        # All geometry and full-sphere ordered pairs use the nonlinear position.
        ans,store=prev.evaluate(self,x,opt,fields=True);W=store['six']
        D,g,v,z=self.fixed(W);err=np.max(abs(v-1),axis=-1)
        ans.update(actual_mean_profile_gram=ans['bridge_gram'],fixed_metric=prev.worst_site(err,self.t,self.u),
            radial_error=prev.worst_site(abs(g[...,0,0]-1),self.t,self.u),
            mixed_error=prev.worst_site(abs(g[...,0,1]),self.t,self.u),
            angular_error=prev.worst_site(abs(g[...,1,1]-1),self.t,self.u),
            largest_sampled_intrinsic_abs_K=float(abs(self.K).max()),
            intrinsic_budget_from_attained_diameter=(10/ans['all_actual_diameter_lower'])**2)
        ans['debts'][0]=ans['fixed_metric']['value']
        if fields:
            store.update(fixed_metric_spectrum=v,fixed_meridian_speed_squared=self.w2,fixed_radius=self.radius,
                         fixed_intrinsic_curvature=self.K)
            return ans,store
        return ans


class Cuts:
    def __init__(self,S,x,op,target):
        self.S=S;self.x=x;self.opt=op;self.W=S.base;self.old=fit.inspection(self.W,S.w,op['r'])
        self.cloud=fit.physical_cloud(S,self.W,x[-1])
        self.pairs,_=fit.ball_read(self.cloud,op['r'],op['pair_rows'])
        self.soft=[];self.hard=[];self.upper=np.sqrt(1+target);self.lower=np.sqrt(max(.001,1-target))
        self.D=S.fixed(self.W)[0]
        fit.ConvexModel.geometry_rows(self)

    def separate(self,dx):
        S=self.S;W=S.affine(dx);D,G,V,Z=S.fixed(W)
        _,_,_,V0=S.fixed(self.W)
        cross=np.swapaxes(self.D,-1,-2)@D
        _,cz=np.linalg.eigh((cross+cross.swapaxes(-1,-2))*.5)
        shape=V.shape[:-1]+(2,)
        rays=[Z[...,j] for j in (0,1)]+[V0[...,j] for j in (0,1)]+[cz[...,0]]
        rays.extend(np.broadcast_to([np.cos(y),np.sin(y)],shape) for y in np.arange(8)*np.pi/8)
        minima=[np.inf,np.inf]
        for z in rays:
            tangent0=(self.D@z[...,None])[...,0];tangent1=(D@z[...,None])[...,0]
            for sign in (0,1):
                normal=fit.unit(tangent1 if sign==0 else tangent0)
                value=fit.dot(normal,tangent1)
                violation=value-self.upper if sign==0 else self.lower-value
                minima[sign]=min(minima[sign],float(-np.max(violation)))
                ids=fit.worst(violation,self.opt['metric_rows']);st=ids//S.na
                n=normal.reshape(-1,3)[ids];v=z.reshape(-1,2)[ids]*S.scale[st]
                jac=S.world(1,ids,n*v[:,0,None])+S.world(2,ids,n*v[:,1,None])
                at=fit.dot(n,tangent0.reshape(-1,3)[ids])
                self.soft.append((jac if sign==0 else -jac,at-self.upper if sign==0 else self.lower-at,'metric'))
        cloud=fit.physical_cloud(S,W,self.x[-1]+dx[-1])
        new,balls=fit.ball_read(cloud,self.opt['r'],self.opt['pair_rows'])
        self.pairs=np.unique(np.vstack((self.pairs,new)),axis=0)
        fit.ConvexModel.add_pairs(self,W,self.x[-1]+dx[-1])
        return dict(affine_checked_upper=float(minima[0]),affine_checked_lower=float(minima[1]),
                    affine_true_spectrum_error=float(np.max(abs(V-1))),ordered_margins=[a['margin'] for a in balls])


def direction(spaces,x,op,weights,active):
    err=max(float(np.max(abs(S.fixed(S.base)[2]-1))) for S in spaces)
    models=[Cuts(S,x,op,op['relative_metric_goal']*err) for S in spaces]
    names=('metric','curvature','pair');n=len(x);dx=np.zeros_like(x);out=[]
    limits=np.full(n,op['tangent_trust']);nr=spaces[0].model.nr
    limits[:2*nr]=op['spatial_trust'];limits[-1]=0.
    if active=='center-radius':limits[2*nr:]=0.
    for it in range(op['sweeps']):
        checks=[model.separate(dx) for model in models];R=[];bounds=[];caps={k:0. for k in names}
        for m in models:
            for A,b,name in m.soft:
                if name in caps:caps[name]=max(caps[name],float(b.max()))
        for m in models:
            for A,b,name in m.soft:
                row=np.zeros((len(b),n+4));row[:,:n]=A
                if name in names:row[:,n+names.index(name)]=-1;bounds.append(-b)
                else:bounds.append(np.maximum(0.,b)-b)
                R.append(row)
            for A,b in m.hard:R.append(np.pad(A,((0,0),(0,4))));bounds.append(b)
        I=np.eye(n);trust=np.zeros((2*n,n+4));trust[:,:n]=np.vstack((I,-I));trust[:,-1]=-np.tile(limits,2)
        R.append(trust);bounds.append(np.zeros(2*n))
        cost=np.array(weights)/np.maximum([caps[nm] for nm in names],[.25,1.,1.])
        lp=linprog(np.r_[np.zeros(n),cost,op['trust_cost']],A_ub=np.vstack(R),b_ub=np.concatenate(bounds),
                   bounds=[(-v,v) for v in limits]+[(0,None)]*3+[(0,1)],method='highs',
                   options={'time_limit':op['lp_seconds']})
        row=dict(exchange=it,code=int(lp.status),solver=lp.message,previous_checks=checks,
                 fixed_metric_error_before=err,category_caps=caps)
        out.append(row)
        if not lp.success:return None,out
        dx=lp.x[:n];row['epigraph']=lp.x[n:n+3].tolist()
    out[-1]['terminal_affine_checks']=[m.separate(dx) for m in models]
    return dx,out

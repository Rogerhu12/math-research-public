"""Fit a tensor field on the complete material annulus while preserving its hard rings and two mirror jets."""
import numpy as np
import r938_make_one_whole_wide_bridge_from_the_two_released_mirrors_and_frequency_resolved_hard_rim_jets as body


class Layout:
    def __init__(self,op,layout,B,shift):
        self.op=op;self.B=B
        ns,nu=layout
        x=(1-np.cos(np.pi*(np.arange(ns)+shift)/(ns-1+2*shift)))/2
        self.x=np.unique(np.r_[0.,x,1.,op.opt['axis_value_open_fraction'],op.opt['axis_curvature_open_fraction']])
        self.u=np.unique(np.r_[0.,(np.arange(nu)+shift)*np.pi/(2*(nu-1+2*shift)),np.pi/2])
        self.p=op.ref(self.x)[:,None]
        self.base,self.parts=op.jets(self.x,self.u,np.zeros(op.size),True)
        if self.p.min()<=0:raise ValueError('The whole-chart reference is not positive')
    def moved(self,q):
        ans=self.base.copy();m=self.op.nq*self.op.m
        for i in range(6):
            for j in range(3):ans[i,:,:,j]+=self.parts[i][j]@q[j*m:(j+1)*m]
        return ans
    def residual(self,X):
        G,_,_,area,lo,hi,k,supp=body.geometry(X,self.p,self.B)
        h=np.maximum(hi,1e-12);l=np.maximum(lo,1e-12)
        rho=np.linalg.norm(X[0],axis=-1)
        # Complementary log stretch and shear condition the first jets in both material directions.
        return np.stack((.5*np.log(h),.5*np.log(l),.55*G[1]/np.sqrt(np.maximum(G[0]*G[2],1e-22)),
             1.3*np.log(np.maximum(1.,abs(k[0])/self.B)),1.3*np.log(np.maximum(1.,abs(k[1])/self.B)),
             np.maximum(0.,.015-supp)*3,np.maximum(0.,rho-self.op.opt['origin_target'])*8))
    def diff(self,q,opt):
        X=self.moved(q);base=self.residual(X);n=self.op.size;h=opt['finite_difference']
        peaks=np.percentile(abs(base),96,axis=(1,2))
        weight=(1.+2.*np.minimum(5.,abs(base)/np.maximum(.12,peaks)[:,None,None]))/np.sqrt(len(self.x)*len(self.u))
        A=np.empty((base.size,n))
        block=self.op.m*self.op.nq
        for i in range(n):
            j,k=divmod(i,block);D=np.stack([m[j][:,:,k] for m in self.parts])
            plus=X.copy();minus=X.copy();plus[:,:,:,j]+=h*D;minus[:,:,:,j]-=h*D
            A[:,i]=((self.residual(plus)-self.residual(minus))*weight/(2*h)).ravel()
        sc=np.maximum(np.linalg.norm(A,axis=0),2.e-3);J=A/sc
        rhs=(base*weight).ravel();z=np.linalg.solve(J.T@J+opt['damping']*np.eye(n),-J.T@rhs)
        direction=z/sc
        # A six-jet cap on the actual tensor perturbation is a solver trust choice.
        trial=self.moved(q+direction)-X
        mods=np.max(np.linalg.norm(trial,axis=-1),axis=(1,2))
        scale=max(1.,float(np.max(mods/np.asarray(opt['step_jet_caps']))))
        test=np.cos(.379+np.arange(n));test/=np.linalg.norm(test)
        directional=(self.residual(self.moved(q+h*test))-self.residual(self.moved(q-h*test)))*weight/(2*h)
        err=np.linalg.norm(directional.ravel()-A@test)/max(1.,np.linalg.norm(directional))
        return direction/scale,dict(jet_max_before_trust=mods.tolist(),scale=scale,Jv_relative=float(err))
    def check(self,q):
        X=self.moved(q);r=self.residual(X);G,_,_,area,lo,hi,k,s=body.geometry(X,self.p,self.B)
        phase,_=body.ordered(G)
        return dict(rms=float(np.sqrt(np.mean(r*r))),max_k=float(np.max(abs(k))),phase=phase,
            gram=float(max(np.max(1-lo),np.max(hi-1))),min_area=float(np.min(area)),
            support=float(np.min(s)),radius=float(np.linalg.norm(X[0],axis=-1).max()))


def fit(op,opt,B,save):
    train=Layout(op,opt['training'],B,0.);guard=Layout(op,opt['selection'],B,.317)
    def verify(q):return [m.check(q) for m in (train,guard)]
    def merit(rr):
        x=np.array([[v['rms'],np.log1p(v['max_k']/B),np.log1p(max(0.,v['phase'])),
                     np.log1p(max(0.,v['gram'])),max(0.,-v['support'])] for v in rr])
        return float(np.max(x@np.array([2.,.7,.45,.6,.6])))
    q=np.zeros(op.size);base=verify(q);hist=[];save(q,hist,base)
    for i in range(opt['number_of_steps']):
        d,info=train.diff(q,opt);rec=dict(derivative=info,trials=[]);hist.append(rec)
        best=(merit(base),q.copy(),base,0.)
        for amp in opt['fractions']:
            z=q+amp*d;rr=verify(z);value=merit(rr)
            # Both independent physical layouts guard curvature, angular phase and loss of rank.
            allowed=all(v['max_k']<=1.01*w['max_k'] and v['phase']<=1.01*w['phase']+.001 and
                        v['min_area']>=.96*w['min_area'] for v,w in zip(rr,base,strict=True))
            rec['trials'].append(dict(scale=amp,admitted=allowed,measures=rr))
            if allowed and value<best[0]-1e-10:best=(value,z,rr,amp)
        _,q,base,rec['accepted']=best;save(q,hist,base)
        if not rec['accepted']:break
    return q,hist,base

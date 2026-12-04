"""Transfer the continuous signed mirror jets into one registered position with compact corner repairs."""
import numpy as np
import r938_evaluate_the_actual_mirror_and_angular_acceleration_traces_in_the_smooth_nonpositive_entrance_chart as active
import r938_make_one_whole_wide_bridge_from_the_two_released_mirrors_and_frequency_resolved_hard_rim_jets as body


def nine(co,u):
    k=np.arange(co.shape[-2]);osc=np.exp(1j*np.outer(k,u))
    return np.array([[np.einsum('skc,ku->suc',v,((1j*k)**j)[:,None]*osc,optimize=True).real
                      for j in range(3)] for v in co])


def endpoint_polynomial(c,t,j):
    """The scalar argument t is physical signed distance from this end."""
    t=t[:,None,None];n=2-j
    q=np.stack([np.broadcast_to(c[0],(len(t),*c[0].shape)).copy(),np.zeros((len(t),*c[0].shape)),np.zeros((len(t),*c[0].shape))])
    if n>=1:q[0]+=t*c[1];q[1]+=c[1]
    if n>=2:q[0]+=.5*t*t*c[2];q[1]+=t*c[2];q[2]+=c[2]
    return q


class ExactTraceAnnulus:
    def __init__(self,primary,axes,opening,corner_fraction):
        self.primary=primary;self.axes=axes;self.opening=opening;self.cut=corner_fraction*primary.L
        self.L=primary.L;self.size=primary.size;self.nq=primary.nq;self.m=primary.m;self.opt=primary.opt
        self.ref=primary.ref;self.dyadic_source_deviation=primary.dyadic_source_deviation
        self.hard=primary.hard;self.u0=primary.u0
        if not 0<corner_fraction<.45 or not 0<opening<np.pi:raise ValueError('Overlapping corner guards')
        self.endpoint=self.difference(np.array([0.,1.]))
    def difference(self,x):
        target,_=self.axes.at(x)
        return target-nine(self.primary.initial(x),np.array([0.,np.pi/2]))
    def compatible(self,x):
        diff=self.difference(x)
        for side in (0,1):
            s=(x-side)*self.L;sg=1. if side==0 else -1.
            cut=body.taper(sg*s/self.cut);cut[1]*=sg/self.cut;cut[2]/=self.cut**2
            cut=cut[:,:,None,None]
            for j in range(3):
                c=self.endpoint[:,j,side]
                diff[:,j]-=active.mul(cut,endpoint_polynomial(c,s,j))
        return diff
    def jets(self,x,u,params,with_jac=False):
        x=np.asarray(x);u=np.asarray(u);base=body.evaluate(self.primary.initial(x),u)
        c,s=np.cos(u),np.sin(u)
        # Mirror parity is exact in the chosen primary. The half-angle fold is
        # just the extension of these first-quadrant correction functions.
        sx=np.where(c<0,-1.,1.);sy=np.where(s<0,-1.,1.)
        orient=sx*sy;rotate=np.stack((sx,sy,np.ones_like(sx)),axis=-1)
        angle=np.arctan2(abs(s),abs(c))
        add=active.angular_extension(x,angle,self.L,self.compatible(x),self.opening)
        R,A=self.primary.free_basis(x,u);p=params.reshape(3,self.nq,self.m);der=[]
        for h,(i,j) in enumerate(body.JETS):
            base[h]+=add[h]*rotate[None,:,:]*(orient**j)[None,:,None]
            several=[]
            for k in range(3):
                base[h,:,:,k]+=R[i]@p[k]@A[k][:,j]
                if with_jac:
                    several.append(np.einsum('ri,mu->ruim',R[i],A[k][:,j]).reshape(len(x),len(u),-1))
            if with_jac:der.append(several)
        return base,der
    def corner_charge(self):
        return {str(j):[np.max(np.linalg.norm(self.endpoint[i,j],axis=-1),axis=1).tolist()
                        for i in range(3-j)] for j in range(3)}

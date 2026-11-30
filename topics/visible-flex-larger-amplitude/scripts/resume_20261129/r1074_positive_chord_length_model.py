"""Complete R1074 chord-graph words, positive convex length roots and true material coordinate."""
import numpy as np
import jax
jax.config.update("jax_enable_x64",True)
import jax.numpy as j
from r1070_positive_ray_moments import weights,prefixes,evaluate,inverse_density
from r1070_clamped_spatial_ray_model import spectral
from r1070_positive_mast_world import native_jets
from r1070_poisson_clock_and_bishop_frame import TAU
from r1074_rigid_sleeve_chord_geometry import INNER,OUTER,WIDTH,physical_data,pose

def length(aa,bb,u,w):
    speed=j.linalg.norm(aa+u[:,None,None]*bb,axis=-1)
    return speed@w

@jax.custom_jvp
def increasing_root(aa,bb,target,w):
    n=len(target);zero=j.zeros(n)
    # Reverse triangle gives an explicit enclosing upper endpoint for each true ray.
    den=j.maximum(j.linalg.norm(bb,axis=-1)@w,1e-17)
    hi=(target+(j.linalg.norm(aa,axis=-1)@w)+.25)/den
    x=j.minimum(1.,.5*hi)
    def step(_,state):
        lo,hi,x=state
        vel=aa+x[:,None,None]*bb
        speed=j.linalg.norm(vel,axis=-1)
        val=speed@w-target
        slope=j.sum(bb*vel,axis=-1)/speed@w
        done=j.abs(val)<7e-14
        lo=j.where((val<0)&~done,x,lo);hi=j.where((val>=0)&~done,x,hi)
        prop=x-val/j.where(slope>1e-17,slope,1.)
        new=j.where((slope>0)&(prop>lo)&(prop<hi),prop,.5*(lo+hi))
        return lo,hi,j.where(done,x,new)
    return jax.lax.fori_loop(0,48,step,(zero,hi,x))[2]

@increasing_root.defjvp
def root_jvp(primals,ds):
    aa,bb,target,w=primals;da,db,dt,dw=ds
    u=increasing_root(aa,bb,target,w)
    vel=aa+u[:,None,None]*bb
    speed=j.linalg.norm(vel,axis=-1);unit=vel/speed[...,None]
    slope=j.sum(unit*bb,axis=-1)@w
    rhs=dt-speed@dw-j.sum(unit*(da+u[:,None,None]*db),axis=-1)@w
    return u,rhs/slope

def hermite(nodes,y):
    """Evaluate one and the same material quintic at arbitrary paired stations."""
    n=nodes.shape[1]-1;xx=j.clip(y,0.,1.)*n
    idx=j.clip(j.floor(xx).astype(j.int32),0,n-1);t=xx-idx
    row=j.arange(nodes.shape[0])[:,None]
    p,dp,d2p=(nodes[row,idx,i] for i in range(3))
    q,dq,d2q=(nodes[row,idx+1,i] for i in range(3))
    v=dp/n;b=d2p/(2*n*n)
    d=q-p-v-b;c=dq/n-v-2*b;a=d2q/n**2-2*b
    cs=j.stack((p,v,b,10*d-4*c+.5*a,-15*d+7*c-a,6*d-3*c+.5*a),axis=-2)
    out=[]
    for o in range(3):
        powers=j.stack([j.zeros_like(t) if k<o else (1 if o==0 else k if o==1 else k*(k-1))*t**(k-o)
                        for k in range(6)],axis=-1)
        out.append(j.sum(cs*powers[...,None],axis=-2)*n**o)
    return j.stack(out,-2)

def field(z,data,y,w):
    base,bow,rad,ang,frame,tf,initial_nodes,initial_eval,physical_cuts=data
    coeff=j.einsum("ratd,t->rad",z,tf)
    comps=j.einsum("ykr,rad,qa->qykd",rad,coeff,ang)
    control=j.einsum("qykd,qdi->qyki",comps,frame)
    bb=bow[:,:,1];cc=control[:,:,1]
    bb2=j.sum(bb*bb,axis=-1)@w
    proj=(j.sum(bb*cc,axis=-1)@w)/bb2
    full=bow+control-proj[:,None,None,None]*bow
    aa=base[:,:,1];vv=full[:,:,1]
    refspeed=j.linalg.norm(initial_nodes[:,:,1],axis=-1)
    target=refspeed@w
    u=increasing_root(aa,vv,target,w)
    raw=base+u[:,None,None,None]*full
    speed=j.linalg.norm(raw[:,:,1],axis=-1)
    labels=j.broadcast_to(y[None,:],(len(u),y.shape[0]))
    arc=evaluate(refspeed[...,None],labels,-1,prefixes(refspeed[...,None]))[...,0]
    yy=inverse_density(speed,arc)
    first=evaluate(refspeed[...,None],labels,0)[...,0]/evaluate(speed[...,None],yy,0)[...,0]
    second=(evaluate(refspeed[...,None],labels,1)[...,0]-
            evaluate(speed[...,None],yy,1)[...,0]*first**2)/evaluate(speed[...,None],yy,0)[...,0]
    a=hermite(raw,yy)
    phys=j.stack((a[:,:,0],a[:,:,1]*first[...,None],
                  a[:,:,2]*(first**2)[...,None]+a[:,:,1]*second[...,None]),axis=2)
    # Remove the finite representation's initial Hermite defect, preserving a literal common
    # native F0 even between its nodes. The cut jets themselves are measured before repair.
    phys=phys-hermite(initial_nodes,labels)+initial_eval
    # Physical jets on the two rigid collars use the original material radius, whereas the
    # raw inner and outer derivative use the initial projected chord coordinate. Enforce and
    # separately measure the physical endpoint correction in that same original material.
    goal0=physical_cuts[:,0];goal1=physical_cuts[:,1]
    left=goal0-phys[:,0];right=goal1-phys[:,-1]
    p0=left[:,0];v0=left[:,1];a0=left[:,2]/2
    dv=right[:,0]-p0-v0-a0;vv1=right[:,1]-v0-2*a0;a1=right[:,2]-2*a0
    h=j.stack((p0,v0,a0,10*dv-4*vv1+.5*a1,-15*dv+7*vv1-a1,6*dv-3*vv1+.5*a1),axis=1)
    def lift(o):
        basis=j.stack([j.zeros_like(y) if k<o else (1 if o==0 else k if o==1 else k*(k-1))*y**(k-o)
                       for k in range(6)],1)
        return j.einsum("ri,qij->qrj",basis,h)
    pos,dy,d2y=(phys[:,:,k]+lift(k) for k in range(3))
    jet=j.stack((pos,dy,spectral(pos,1),d2y,spectral(dy,1),spectral(pos,2)),axis=2)
    slope=j.sum(raw[:,:,1]/speed[...,None]*full[:,:,1],axis=-1)@w
    invres=evaluate(speed[...,None],yy,-1,prefixes(speed[...,None]))[...,0]-arc
    gspeed=j.linalg.norm(dy,axis=-1)/j.linalg.norm(initial_eval[:,:,1],axis=-1)
    facts=j.stack((j.max(j.abs(speed@w-target)),j.min(slope),j.min(speed),j.max(u),
        j.min(target-j.linalg.norm(aa,axis=-1)@w),j.min(target-j.linalg.norm(raw[:,-1,0]-raw[:,0,0],axis=-1)),
        j.min(bb2),j.max(j.abs(j.sum(cc*bb,axis=-1)@w)),j.max(j.abs(gspeed-1)),
        j.max(j.abs(invres)),j.max(j.abs(h)),j.min(u),
        j.max(j.linalg.norm(raw[:,-1,0]-base[:,-1,0],axis=-1)),
        j.max(j.linalg.norm(raw[:,0,0]-base[:,0,0],axis=-1))))
    return jet,facts

class RayEngine:
    def __init__(self,donor,word,n,nq,y,shoulder_fraction):
        self.donor=donor;self.word=word;self.n=int(n);self.nq=int(nq)
        self.y=np.asarray(y,float);self.q=TAU*np.arange(self.nq)/self.nq
        self.delta=float(shoulder_fraction)
        self.w=j.asarray(weights(self.n))
    def inputs(self,alpha):
        data,extra=physical_data(self.donor,self.word,self.n,self.q,float(alpha),self.delta)
        init=native_jets(self.donor,INNER+WIDTH*self.y[None,:],self.q[:,None],0.)
        jr=np.stack((init[:,:,0],WIDTH*init[:,:,1],WIDTH**2*init[:,:,3]),axis=2)
        cuts=jr[:,[0,-1]].copy()
        cuts[:,0]=np.einsum('ij,qkj->qki',pose(self.donor,alpha),cuts[:,0])
        return tuple(j.asarray(x) for x in (*data,jr,cuts)),j.asarray(self.y),self.w,extra

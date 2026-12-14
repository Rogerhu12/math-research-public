"""Fit the entire material sphere with one radial scale and spherical directions.

The actual hard spindle is imposed in world coordinates. The initial radial
graph defines a single comparison metric. The independent finer grid prices
the induced metric of the actual three-coordinate positions, their support,
and their two signed curvature eigenvalues.
"""
import argparse
import hashlib
import json
import numpy as np
import torch
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import BSpline
import r940_free_actual_spindle_return_positions_in_both_latitudes_and_on_the_complete_polar_cap as cart
from r940_solve_the_two_remaining_spindle_metric_entries_with_nonplanar_unit_tangents import array

PI=np.pi
def smooth(x):
    x=np.clip(x,0,1)
    return x**3*(10+x*(-15+6*x))

def physical_seed(v,s,times,hard):
    a=(1-.34*times)[:,None,None]
    v,s=np.broadcast_arrays(v,s);V=abs(v)
    start=hard+.018;end=1.427
    b=a+(1-a)*smooth((V-start)/(end-start))
    # The angle density is positive, constant on the prescribed front and
    # constant near the back mirror. Its integral is exactly pi on a half turn.
    u=1.735;edge=.145
    w=np.clip((s-u)/edge,0,1)
    I=np.minimum(s,u)+edge*(w-2.5*w**4+3*w**5-w**6)
    total=u+.5*edge
    lam=(PI-total/b)/(PI-total)
    az=lam*s+(1/b-lam)*I
    N,W=leggauss(22);Z=np.zeros(np.broadcast_shapes(a.shape,V.shape))
    for v0,v1 in [(0,start),(start,end)]:
        d=np.clip(V-v0,0,v1-v0)
        x=v0+d[...,None]*(1+N)/2
        ab=a[...,None]+(1-a[...,None])*smooth((x-start)/(end-start))
        Z+=d*(np.sqrt(np.maximum(0,1-(ab*np.sin(x))**2))@W)/2
    Z+=np.where(V>end,np.sin(V)-np.sin(end),0)
    Z*=np.sign(v)
    c=np.cos(v);h=b*c
    rr=np.hypot(h,Z)
    direct=np.stack((h*np.cos(az),h*np.sin(az),Z),axis=-1)/rr[...,None]
    lift=smooth((s-u)/(PI-u))*(1-smooth((V-1.14)/.22))
    rr=rr+1.02*(1-a)/.34*c*c*lift
    return rr,direct

class Disk:
    def __init__(self,nt,nv,ns,modes,angles,hard,amp):
        self.times=np.linspace(0,amp,nt)
        self.tb=array(BSpline.design_matrix(self.times/amp,np.r_[[0.]*3,[0,.5,1],[1.]*3],3).toarray())
        cart.HARD=hard
        self.v=np.linspace(0,PI/2,nv)
        self.s=np.linspace(0,PI,ns)
        S,V=np.meshgrid(self.s,self.v);self.h=.00020
        nodes=[(0,0),(0,1),(0,-1),(1,0),(-1,0),(1,1),(1,-1),(-1,1),(-1,-1)]
        self.g={};arr=[]
        for j,k in nodes:
            v=V+j*self.h;s=S+k*self.h
            rr,d=physical_seed(v,s,self.times,hard)
            self.g[j,k]=(array(rr),array(d))
            arr.append(cart.basis(v,s,modes,angles).reshape(-1,3,modes*angles))
        self.bas=array(np.stack(arr)).permute(2,0,1,3).contiguous()
        self.shape=(nt,nv,ns);self.nodes=nodes
        self.c=torch.cos(array(self.v))[None,:,None].clamp(min=.01)
        self.phase=array(self.times)[:,None,None,None]
        self.bas=self.bas.reshape(3,len(nodes)*nv*ns,-1)
        self.aa=[int(np.argmin(abs(x-self.times))) for x in np.linspace(0,amp,5)]

    def world(self,ctrl):
        c=torch.einsum("tk,kbi->bti",self.tb,ctrl)
        # Scalar radius has even symmetry in y,z. The angular perturbation
        # is a projected smooth Cartesian vector field, including at the poles.
        bs=self.bas.transpose(1,2)
        a=torch.bmm(c,bs[[0,0,1,2]]).reshape(4,self.shape[0],9,*self.shape[1:])
        p={}
        for i,node in enumerate(self.nodes):
            r,n=self.g[node]
            f=.62*torch.tanh(a[0,:,i])
            v=torch.stack([q[:,i] for q in a[1:]],dim=-1)*self.phase
            v=v-(v*n).sum(-1)[...,None]*n
            direction=n+v
            direction=direction/torch.linalg.vector_norm(direction,dim=-1)[...,None]
            p[node]=r[...,None]*torch.exp(f)[...,None]*direction
        center=p[0,0];h=self.h
        s=(p[0,1]-p[0,-1])/(2*h);v=(p[1,0]-p[-1,0])/(2*h)
        ss=(p[0,1]-2*center+p[0,-1])/h**2
        sv=(p[1,1]-p[1,-1]-p[-1,1]+p[-1,-1])/(4*h**2)
        vv=(p[1,0]-2*center+p[-1,0])/h**2
        c=self.c
        cross=torch.linalg.cross(s,v,dim=-1)
        area=torch.linalg.vector_norm(cross,dim=-1);n=cross/area.clamp(min=1.e-12)[...,None]
        support=(n*center).sum(-1)
        aa=(s*s).sum(-1)/c.square();ab=(s*v).sum(-1)/c;bb=(v*v).sum(-1)
        def norm(a,b,d,u,v,w):
            a=a.clamp(min=.001)
            l=b/a;g=(d-b*l).clamp(min=.0002)
            u1=u/a;v1=(v-l*u)/torch.sqrt(a*g);w1=(w-2*l*v+l*l*u)/g
            mid=(u1+w1)/2;dif=torch.sqrt(((u1-w1)/2).square()+v1.square()+1.e-14)
            return torch.maximum(abs(mid+dif),abs(mid-dif))
        eig=norm(aa[:1],ab[:1],bb[:1],aa-aa[:1],ab-ab[:1],bb-bb[:1])
        k=norm(aa,ab,bb,(ss*n).sum(-1)/c.square(),(sv*n).sum(-1)/c,(vv*n).sum(-1))
        return center,area/c,support,eig,k

    def loss(self,ctrl,stage):
        p,area,sup,eig,k=self.world(ctrl)
        def cost(x):
            x=x[:,:-1].flatten()
            return x.square().mean()+.16*torch.topk(x,max(2,x.numel()//90)).values.square().mean()
        w=.12+.32*min(1,stage/.45)
        return cost(eig)+w*cost(torch.relu(.206*k-.94))+1.8*cost(torch.relu(.245-sup))+cost(torch.relu(.32-area))+9*cost(torch.relu(torch.linalg.vector_norm(p[:1],dim=-1)-1.04))+.0004*ctrl.square().mean()

    @torch.no_grad()
    def audit(self,ctrl):
        p,area,support,eig,k=self.world(ctrl)
        out=[]
        for j,time in enumerate(self.times):
            E=eig[j,:-1];K=k[j,:-1]
            m=np.unravel_index(int(E.argmax()),E.shape);n=np.unravel_index(int(K.argmax()),K.shape)
            out.append(dict(t=float(time),spectral=float(E.max()),focus=float(.206*K.max()),
                  support=float(support[j,:-1].min()),area=float(area[j,:-1].min()),rad=float(torch.linalg.vector_norm(p[j],dim=-1).max()),
                  metric_at=[float(self.v[m[0]]),float(self.s[m[1]])],curvature_at=[float(self.v[n[0]]),float(self.s[n[1]])]))
        return out

def main(a):
    torch.set_num_threads(2)
    ctrl=torch.zeros(5,4,a.radial*a.angle)
    reports=[]
    for amp in [.11,.31,.63,1.]:
        models=[Disk(4*k+1,(a.nv-1)*k+1,(a.ns-1)*k+1,a.radial,a.angle,a.hard,amp) for k in (1,2)]
        ctrl=torch.nn.Parameter(ctrl.detach())
        opt=torch.optim.Adam([ctrl],lr=.0023)
        for i in range(a.steps+1):
            if i in (0,a.steps):
                rows=models[1].audit(ctrl)
                reports.append(dict(amp=amp,i=i,rows=rows))
                print("RADIAL_DISK",json.dumps(reports[-1]),flush=True)
            if i==a.steps:break
            if i in (a.steps//2,3*a.steps//4):opt.param_groups[0]["lr"]*=.52
            opt.zero_grad();loss=models[0].loss(ctrl,i/a.steps)
            loss.backward();torch.nn.utils.clip_grad_norm_([ctrl],14.);opt.step()
    fn="radial-spindle-cap.npz";np.savez_compressed(fn,controls=ctrl.detach().numpy())
    open("radial-spindle-cap.json","w").write(json.dumps(dict(args=vars(a),reports=reports,sha=hashlib.sha256(open(fn,"rb").read()).hexdigest()),indent=2))
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("nv","ns","radial","angle","steps"):p.add_argument("--"+k,type=int,required=True)
    p.add_argument("--hard",type=float,required=True)
    main(p.parse_args())

"""Actual Cartesian changes on a whole spindle sphere with a free two-dimensional polar cap.

One fixed trigonometric and radial dictionary defines every position and its jets,
including the initial pose. All relative eigenvalues are evaluated against one
material comparison matrix. The second v,s grid and the intermediate times do
not enter parameter fitting. Results are diagnostics for a finite trial.
"""
import argparse
import hashlib
import json
import math
import numpy as np
import torch
from scipy.interpolate import BSpline
from r940_integrate_the_front_meridian_clock_in_the_full_spindle_cap_position_solve import MovingCap,cap
from r940_solve_the_two_remaining_spindle_metric_entries_with_nonplanar_unit_tangents import array

def smoother(x):
    x=np.clip(x,0.,1.)
    return x**3*(10+x*(-15+6*x))

HARD=1.025

def basis(v,s,m,n):
    v,s=np.broadcast_arrays(v,s)
    z=np.sin(v);c=np.cos(v)
    # A smooth enlargement of the given hard set. On the radial continuation
    # the pointwise shoulder is fully free, including the pole.
    vr=np.minimum(np.abs(v),HARD+.010)
    upper=np.arccos(np.clip((-.157+.29*(np.sqrt(np.sin(vr)**2+.0001)-.01))/np.cos(vr),-1.,1.))
    gs=smoother((np.arccos(np.clip(np.cos(s),-1.,1.))-upper-.003)/.31)
    gv=smoother((np.abs(v)-HARD-.007)/.21)
    gate=1-(1-gs)*(1-gv)
    # Extend the hard-edge clock smoothly after the end of its clamp.
    hold=smoother((np.abs(v)-HARD-.004)/.004)
    sv=np.arccos(np.clip((-.157+.29*(np.sqrt(np.sin(HARD+.007)**2+.0001)-.01))/np.cos(HARD+.007),-1.,1.))
    gg=smoother((np.arccos(np.clip(np.cos(s),-1.,1.))-sv-.003)/.31)
    gate=(1-hold)*gate+hold*(1-(1-gg)*(1-gv))
    vkn=np.r_[[0.]*3,np.linspace(0,1,m-2),[1.]*3]
    radial=BSpline.design_matrix(np.clip(z.ravel()**2,0.,1.),vkn,3).toarray().reshape(*z.shape,m)
    q=np.arange(n)
    smooth=smoother((np.abs(c)-.135)/.16)
    low=np.minimum(np.abs(c)/.22,1.36)[...,None]**q
    pole=smooth[...,None]+(1-smooth[...,None])*low
    a=radial[...,None]*pole[...,None,:]*gate[...,None,None]
    cs=np.cos(s[...,None]*q);sn=np.sin(s[...,None]*q)
    return np.stack((a*cs[...,None,:],a*sn[...,None,:],a*(z[...,None]*cs)[...,None,:]),axis=-3).reshape(*s.shape,3,m*n)

def jets(v,s,m,n):
    step=.00012
    B=basis(v,s,m,n);pu=basis(v,s+step,m,n);mu=basis(v,s-step,m,n)
    pv=basis(v+step,s,m,n);mv=basis(v-step,s,m,n)
    uv=(basis(v+step,s+step,m,n)-basis(v+step,s-step,m,n)
        -basis(v-step,s+step,m,n)+basis(v-step,s-step,m,n))/(4*step**2)
    return [B,(pu-mu)/(2*step),(pv-mv)/(2*step),(pu-2*B+mu)/step**2,uv,(pv-2*B+mv)/step**2]

class Sphere:
    def __init__(self,model,shape,pose,m,n,positions=None):
        if positions is None:positions=np.arange(len(model.t))
        self.m=model;self.t=model.t[positions]
        with torch.no_grad():
            p,t,closing,h,normals,F,E,II=model.data(shape,pose)
            dv=lambda q:model.gradients(q,1,model.dv)
            ds=lambda q:model.gradients(q,2,model.ds)
            cs=model.cv[...,None]
            self.c=torch.cos(array(model.v))[None,:,None].clamp(min=.02)
            self.base=[q[positions] for q in (p,cs*t,dv(p),cs*ds(t),dv(cs*t),dv(dv(p)))]
            self.close=float(abs(closing).max())
        self.tbas=array(BSpline.design_matrix(self.t/self.t[-1],np.r_[[0.]*3,[0,.5,1],[1.]*3],3).toarray())
        sj,vj=np.meshgrid(model.s,model.v)
        self.b=[array(x).reshape(-1,3,m*n).permute(1,0,2).contiguous() for x in jets(vj,sj,m,n)]
        self.loc=None

    def position(self,control):
        cc=torch.einsum("tk,kci->cti",self.tbas,control)
        gt=[]
        for prior,b in zip(self.base,self.b):
            change=torch.bmm(cc,b.transpose(1,2)).permute(1,2,0).reshape_as(prior)
            gt.append(prior+change)
        p,u,v,uu,uv,vv=gt
        n=torch.linalg.cross(u,v,dim=-1);area=torch.linalg.vector_norm(n,dim=-1)
        n=n/area.clamp(min=.00001)[...,None]
        a=u.square().sum(-1)/self.c.square();b=(u*v).sum(-1)/self.c;d=v.square().sum(-1)
        aa=(n*uu).sum(-1)/self.c.square();bb=(n*uv).sum(-1)/self.c;dd=(n*vv).sum(-1)
        def eig(h,k,l,x,y,z):
            h=h.clamp(min=.001)
            y0=k/h
            det=(l-k*y0).clamp(min=.0002)
            x0=x/h;q1=(y-y0*x)/torch.sqrt(h*det);q2=(z-y0*(2*y-y0*x))/det
            center=(x0+q2)/2; spread=torch.sqrt((.5*(x0-q2)).square()+q1.square()+1e-14)
            return torch.maximum(abs(center-spread),abs(center+spread))
        j=np.array([int(np.argmin(abs(self.t-t))) for t in np.linspace(0,self.t[-1],5)])
        A,B,D=a[j].mean(0),b[j].mean(0),d[j].mean(0)
        metric=eig(A,B,D,a-A,b-B,d-D)
        focus=.206*eig(a,b,d,aa,bb,dd)
        return p,n,area/self.c,metric,focus

    def roll(self,p,n,renew):
        if renew or self.loc is None:
            self.m.sample_pairs(p); self.loc=self.m.close_pairs
        rez=[]
        for j,(i,k,sign) in enumerate(self.loc):
            pts=p[j].reshape(-1,3);nn=n[j].reshape(-1,3)
            dx=pts[k]*sign-pts[i]
            nd=torch.maximum(abs((dx*nn[i]).sum(-1)),abs((dx*sign*nn[k]).sum(-1)))
            rez.append(2*nd/dx.square().sum(-1).clamp(min=1.e-12))
        return rez

    @torch.no_grad()
    def audit(self,ctrl):
        p,n,area,metric,focus=self.position(ctrl);rows=[]
        k=self.roll(p,n,True)
        for j in range(len(self.t)):
            m=metric[j,:-2];q=np.unravel_index(int(m.argmax()),m.shape)
            f=focus[j,:-2];kq=np.unravel_index(int(f.argmax()),f.shape)
            rows.append(dict(t=float(self.t[j]),peak=float(m.max()),focus=float(f.max()),focus_site=[float(self.m.v[kq[0]]),float(self.m.s[kq[1]])],
                outer=float(torch.linalg.vector_norm(p[j],dim=-1).max()),worst=[float(self.m.v[q[0]]),float(self.m.s[q[1]])],
                areasmall=float(area[j,:-2].min()),ball=float(1/k[j].max()),baseline_closure=self.close))
        return rows

    def loss(self,ctrl,renew,phase):
        p,n,area,m,k=self.position(ctrl)
        def stress(v,n):
            v=v.reshape(-1)
            return v.square().mean()+.25*torch.topk(v,max(2,v.numel()//n)).values.square().mean()
        m=m[:,:-2];k=k[:,:-2]
        z=stress(m,42)+phase*stress(torch.relu(k-.94),60)
        z+=1.5*stress(torch.relu(.52-area[:,:-2]),40)
        z+=12*stress(torch.relu(torch.linalg.vector_norm(p[0],dim=-1)-1.03),50)
        z+=.12*sum(stress(torch.relu(.206*q-1),45) for q in self.roll(p,n,renew))/len(p)
        return z+.0002*ctrl.square().mean()

def main(args):
    cap.COMMON_RADIUS=args.radius;cap.SHARED_SHAPE=args.shape;cap.FLAT=args.flat;cap.LOGSPAN=5.
    torch.set_num_threads(2);data=np.load(args.start)
    mods=[Sphere(MovingCap((args.ns-1)*k+1,(args.nv-1)*k+1,np.linspace(0,1,4*k+1),args.m,args.n),array(data["angular"]),array(data["parameters"]),args.radial,args.angle) for k in (1,2)]
    control=torch.nn.Parameter(torch.zeros(5,3,args.radial*args.angle))
    opt=torch.optim.Adam([control],lr=.0008);reports=[]
    for it in range(args.steps+1):
        if it in (0,args.steps//3,2*args.steps//3,args.steps):
            tests=mods[1].audit(control);reports.append([it,tests]);print("FREE_CAP",it,json.dumps(tests),flush=True)
        if it==args.steps:break
        if it in (60,140,205):opt.param_groups[0]["lr"]*=.55
        opt.zero_grad();c=mods[0].loss(control,it%10==0,.12+.51*min(1,it/115))
        c.backward();torch.nn.utils.clip_grad_norm_([control],30);opt.step()
        if it%20==19:print("STEP",it+1,float(c),flush=True)
    fn="free-spindle-cap.npz";np.savez_compressed(fn,control=control.detach().numpy())
    open("free-spindle-cap.json","w").write(json.dumps(dict(source_sha=hashlib.sha256(open(args.start,"rb").read()).hexdigest(),
          control_sha=hashlib.sha256(open(fn,"rb").read()).hexdigest(),args=vars(args),reports=reports),indent=2))
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ["m","n","ns","nv","steps","radial","angle"]:p.add_argument("--"+k,type=int,required=True)
    for k in ["radius","shape","flat"]:p.add_argument("--"+k,type=float,required=True)
    p.add_argument("--start",required=True)
    main(p.parse_args())

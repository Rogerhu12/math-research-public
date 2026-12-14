"""Optimize the complete sphere's material chart on the actual rolling body, holding its hard disk fixed."""
import json
import os
from pathlib import Path
import numpy as np
import torch
from torch.nn.functional import grid_sample
from r940_pull_the_true_spindle_receiver_back_by_a_global_unwrapped_material_diffeomorphism import Receiver,geometry,outside,smooth,dot

torch.set_default_dtype(torch.float64)
torch.set_num_threads(3)
pi=np.pi

def coeff(s,v,M):
    gate=smooth((outside(s,v)-.003)/.16)*np.cos(v)**2
    ds=[gate*np.sin(m*s)*np.cos(2*n*v) for m in range(1,M+1) for n in range(0,M//2+1)]
    dv=[gate*np.cos(m*s)*np.sin(2*n*v) for m in range(0,M+1) for n in range(1,M//2+1)]
    return np.stack(ds,axis=1),np.stack(dv,axis=1)

def fields(s,v,M):
    B=coeff(s,v,M)
    d=2e-6
    S=[(x-y)/(2*d) for x,y in zip(coeff(s+d,v,M),coeff(s-d,v,M))]
    V=[(x-y)/(2*d) for x,y in zip(coeff(s,v+d,M),coeff(s,v-d,M))]
    return [torch.from_numpy(np.stack([x,y,z])) for x,y,z in zip(B,S,V)]

def true_gram(obj,s,v):
    _,_,xs,xv,_,_=geometry(obj,s,v)
    return np.stack([dot(xs,xs),dot(xs,xv),dot(xv,xv)])

def grid(ns,nv,phase):
    s,v=np.meshgrid(-pi+2*pi*(np.arange(ns)+phase)/ns,
        -pi/2+pi*(np.arange(nv)+phase)/nv,indexing='xy')
    return s.ravel(),v.ravel()

def gram_map(obj):
    ns=320;nv=181
    m=1e-5
    s=np.linspace(-pi,pi,ns+1);v=np.linspace(-pi/2+m,pi/2-m,nv)
    ss,vv=np.meshgrid(s,v,indexing='xy')
    g=true_gram(obj,ss.ravel(),vv.ravel()).reshape(3,nv,ns+1)
    return torch.from_numpy(g)[None],m

def eval_params(s,v,fts,par):
    a=torch.einsum('knm,m->kn',fts[0],par[0]);b=torch.einsum('knm,m->kn',fts[1],par[1])
    SN=s+a[0];VN=v+b[0];cv=torch.cos(v)
    J=(torch.cos(VN)*(1+a[1])/cv,torch.cos(VN)*a[2],b[1]/cv,1+b[2])
    return SN,VN,J

def prices(g,J):
    E,F,G=g;A,B,C,D=J
    rr=E*A*A+2*F*A*C+G*C*C-1
    rt=E*A*B+F*(A*D+B*C)+G*C*D
    tt=E*B*B+2*F*B*D+G*D*D-1
    peak=((rr+tt).abs()+((rr-tt)**2+4*rt*rt+1e-28).sqrt())/2
    mse=rr*rr+2*rt*rt+tt*tt
    return peak,mse,A*D-B*C

def sample(gmap,s,v,m):
    u=torch.remainder(s+pi,2*pi)-pi
    xy=torch.stack([u/pi,v/(pi/2-m)],dim=-1).view(1,1,-1,2)
    return grid_sample(gmap,xy,mode='bilinear',align_corners=True,padding_mode='border')[0,:,0,:]

def verify(obj,points,ft,par):
    s,v=points
    s1,v1,j=eval_params(s,v,ft,par)
    gram=torch.from_numpy(true_gram(obj,s1.detach().numpy(),v1.detach().numpy()))
    peak,mse,det=prices(gram,j)
    return dict(maximum=peak.max().item(),rms=mse.mean().sqrt().item(),
                min_jacobian=det.min().item(),max_chart_shift=max((s1-s).abs().max().item(),(v1-v).abs().max().item()))

def main():
    pose=int(os.environ.get('POSE','4'));M=int(os.environ.get('ORDER','7'))
    a=1-.085*pose;obj=Receiver(a,1.)
    gmap,mu=gram_map(obj)
    data=[];Fs=[]
    for ns,nv,phase in [(128,65,.5),(239,113,.37)]:
        sn,vn=grid(ns,nv,phase)
        Fs.append(fields(sn,vn,M));data.append((torch.from_numpy(sn),torch.from_numpy(vn)))
    pars=[torch.zeros(ft.shape[-1],requires_grad=True) for ft in Fs[0]]
    histories=[dict(stage='initial',validation=verify(obj,data[1],Fs[1],pars))]
    for step,w in enumerate([0.,.08,.25]):
        opt=torch.optim.LBFGS(pars,lr=.65,max_iter=110,history_size=14,line_search_fn='strong_wolfe')
        def closure():
            opt.zero_grad()
            S,V,J=eval_params(*data[0],Fs[0],pars)
            peak,mse,det=prices(sample(gmap,S,V,mu),J)
            barrier=(.18-det).clamp_min(0).square().mean()
            loss=(mse+.0001).sqrt().mean()+w*torch.logsumexp(6*torch.log1p(peak),0)/6+3*barrier
            loss=loss+.00008*sum(p.square().sum() for p in pars)
            loss.backward();return loss
        opt.step(closure)
        train=verify(obj,data[0],Fs[0],pars);val=verify(obj,data[1],Fs[1],pars)
        histories.append(dict(stage=step,train=train,validation=val))
        print('MATERIAL_ON_TRUE_SPINDLE',a,M,json.dumps(histories[-1]),flush=True)
    np.savez_compressed('spindle-registration.npz',s=pars[0].detach().numpy(),v=pars[1].detach().numpy())
    Path('spindle-registration.json').write_text(json.dumps(histories,indent=2))

if __name__=='__main__':main()

"""Fit the entire smooth clamped return disk to the measured periodic Cauchy data at three poses."""
import json
import os
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial
from numpy.polynomial.legendre import Legendre
import torch

torch.set_default_dtype(torch.float64)
torch.set_num_threads(3)
SRC=np.load(next(Path('inputs').rglob('spindle-cauchy.npz')))
poses=[0,2,4]
NL=2048
theta=2*np.pi*np.arange(NL)/NL
angles=np.fft.fftfreq(NL)*NL
a_values=np.linspace(1,.66,5)
R=.225
A=np.sin(1.70)

def dt(z):
    return np.fft.ifft(np.fft.fft(z,axis=0)*(1j*angles)[:,None],axis=0).real

def trace(t,k):return SRC[str(t)+'_'+k].copy()

def hermite(t):
    a=a_values[t];y=a*np.sin(1.70/a)
    h=max(0,np.sqrt(max(0,A*A-y*y)+.03**2)-R)
    cx=min(-a,a*np.cos(1.70/a)-h-R)
    scale=1.68
    L=np.arccos(np.clip(-trace(0,'X')[:,0]/np.linalg.norm(trace(0,'X'),axis=1),-1,1))[:,None]
    center=np.tile([cx,0.,0.],(NL,1))
    linear=scale*np.column_stack([0*theta,np.cos(theta),np.sin(theta)])
    quad=np.tile([scale**2,0.,0.],(NL,1))/2
    tail=np.stack([trace(t,'X')-center-linear-quad,
       -L*trace(t,'Xu')-linear-2*quad,L**2*trace(t,'Xuu')-2*quad])
    mat=np.array([[1,1,1],[3,4,5],[6,12,20]],dtype=float)
    top=np.einsum('ij,jtk->itk',np.linalg.inv(mat),tail)
    base=np.concatenate([np.stack([center,linear,quad]),top])
    b1=np.stack([dt(v) for v in base]);b2=np.stack([dt(v) for v in b1])
    return base,b1,b2

hdata=[hermite(t) for t in poses]

def powers(rr,p,order):
    if order==0:return rr**p
    if p<order:return np.zeros_like(rr)
    if order==1:return p*rr**(p-1)
    return p*(p-1)*rr**(p-2)

def grids(nt,nr,phase,order):
    rid=(np.arange(nr)+.5)/nr
    rid=np.r_[.005,rid,.985,.996,1.]
    idx=np.arange(nt)*(NL//nt)+phase
    rr,it=np.meshgrid(rid,idx,indexing='ij')
    rr,it=rr.ravel(),it.ravel();tt=theta[it]
    out=[]
    ops=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
    for base in hdata:
        out.append(np.stack([sum(powers(rr,j,dr)[:,None]*base[dth][j,it] for j in range(6))/rr[:,None]**dth for dr,dth in ops],axis=0))
    mats=[[] for _ in ops]
    w=Polynomial([1,0,-1])**3
    x=Polynomial([0,1]);arg=2*x*x-1
    for m in range(order+1):
        for n in range(order//2+1):
            f=(x**m)*w*Legendre.basis(n).convert(kind=Polynomial)(arg)
            normal=max(1e-8,np.max(np.abs(f(np.linspace(0,1,501)))))
            for sign in ([0] if m==0 else [0,1]):
                for dest,(i,j) in zip(mats,ops):
                    angle=m*tt+(j-sign)*np.pi/2
                    dest.append(f.deriv(i)(rr)*np.cos(angle)*(m**j)/rr**j/normal)
    block=torch.as_tensor(np.stack([np.stack(g,axis=1) for g in mats]))
    bg=torch.as_tensor(np.stack(out))
    return bg,block

def geometry(g):
    x,u,v,uu,uv,vv=g.unbind(dim=1)
    cross=torch.linalg.cross(u,v)
    area=torch.sqrt((cross*cross).sum(-1)+1e-24)
    N=cross/area.unsqueeze(-1)
    E=(u*u).sum(-1);F=(u*v).sum(-1);G=(v*v).sum(-1)
    b0=(uu*N).sum(-1);b1=(uv*N).sum(-1);b2=(vv*N).sum(-1)
    det=area**2
    tr=(b0*G+b2*E-2*b1*F)/det
    kg=(b0*b2-b1*b1)/det
    kmax=(tr.abs()+(tr**2-4*kg).clamp_min(1e-16).sqrt())/2
    return E,F,G,area,kmax

def gradient_price(tensor):
    E,F,G,area,wall=geometry(tensor)
    E0=E[0];F0=F[0];G0=G[0];D0=area[0]**2
    # Whiten the full tensor by the changing initial pose using one Cholesky factor.
    t0=E/E0-1
    t1=(F-E*F0/E0)/area[0]
    t2=(G-2*F*F0/E0+E*(F0/E0)**2)*E0/D0-1
    mse=t0*t0+2*t1*t1+t2*t2
    peak=((t0+t2).abs()+((t0-t2)**2+4*t1*t1).clamp_min(1e-24).sqrt())/2
    return mse,peak,area,wall

def ev(bg,B,par):
    return bg+torch.einsum('knm,tmc->tknc',B,par)

def report(g):
    with torch.no_grad():
        m,e,a,k=gradient_price(g)
        return dict(relative_by_pose=e.amax(1).tolist(),mean_square=m.mean().item(),
          min_area=a.amin(1).tolist(),max_abs_principal=k.amax(1).tolist(),
          largest_initial_radius=torch.linalg.vector_norm(g[0,0],dim=-1).max().item())

def main():
    order=int(os.environ.get('ORDER','8'))
    nt=64;nr=19
    bg,B=grids(nt,nr,0,order);tb,tB=grids(256,37,3,order)
    par=torch.zeros(len(poses),B.shape[-1],3,requires_grad=True)
    base_area=geometry(bg)[3].detach()
    records=[dict(stage='base',train=report(bg),verify=report(tb))]
    for j,(wt,curv) in enumerate([(0.,.00001),(.04,.0001),(.15,.00015)]):
        opt=torch.optim.LBFGS([par],lr=.6,max_iter=80,history_size=12,line_search_fn='strong_wolfe')
        def step():
            opt.zero_grad()
            g=ev(bg,B,par);m,e,a,k=gradient_price(g)
            # Penalize collapse on every sheet relative to the same unmodified material chart.
            collapse=(.5-a/(base_area+.005)).clamp_min(0).square().mean()
            soft=.05*torch.logsumexp(20*torch.log1p(e[1:]).flatten(),dim=0)
            bad=(k-4.75).clamp_min(0)
            loss=torch.log1p(m[1:]).mean()+wt*soft+.0001*par.square().mean()+curv*torch.log1p(bad**2).mean()+.3*collapse
            loss.backward();return loss
        opt.step(step)
        records.append(dict(stage=j,train=report(ev(bg,B,par)),verify=report(ev(tb,tB,par))))
        print('WHOLE_CLAMPED_SPINDLE',order,json.dumps(records[-1]),flush=True)
    np.savez_compressed('spindle-complete-cap-fit.npz',parameters=par.detach().numpy(),poses=poses,order=order)
    Path('spindle-complete-cap-fit.json').write_text(json.dumps(records,indent=2))

if __name__=='__main__':main()

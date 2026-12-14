"""Fit actual embedded full return disks against the marked equal-area parabolic initial metric."""
import json
import os
from pathlib import Path
import numpy as np
import torch
from scipy.integrate import solve_ivp
from r940_integrate_the_fitted_material_fields_as_true_flows_on_whole_closed_receivers import MaterialFlow,step
from r940_actual_marked_parabolic_initial_sphere_and_protected_polar_output_positions import Initial,Moving,jet,TARGET

torch.set_default_dtype(torch.float64)
torch.set_num_threads(2)

def grid(ns,nv,ps,pv):
    s,v=np.meshgrid(-np.pi+2*np.pi*(np.arange(ns)+ps)/ns,
                    -np.pi/2+np.pi*(np.arange(nv)+pv)/nv)
    return s.ravel(),v.ravel()


def fund(U,V):
    return (U*U).sum(1),(U*V).sum(1),(V*V).sum(1)


def sphere_calculation(F,E0,F0,G0):
    E,B,G=F
    A0=(E0*G0-F0*F0).sqrt()
    D0=E/E0-1
    D1=(B-E*F0/E0)/A0
    D2=(G-2*B*F0/E0+E*(F0/E0)**2)*E0/(A0*A0)-1
    price=(D0.abs()*0+(D0+D2).abs()+((D0-D2)**2+4*D1**2+1.e-26).sqrt())/2
    return price,D0**2+2*D1**2+D2**2


def matrix(s,v,order):
    c=1.383+.323*np.exp(-(v/.185)**4)
    w=step(((np.abs(s/c)**256+np.abs(v/1.009)**256)**(1/256)-1.012)/.15)[0]
    w*=step((1.565-np.abs(v))/.04)[0]
    az=np.cos(s[:,None]*np.arange(order+1))
    n=np.arange(1,order//2+2)*2
    mer=np.c_[np.ones(len(s)),np.cos(v[:,None]*n),np.sin(v[:,None]*n)]
    return (w[:,None,None]*az[:,:,None]*mer[:,None,:]).reshape(len(s),-1)


def features(s,v,order):
    h=2.e-6
    return [torch.from_numpy(m) for m in (matrix(s,v,order),
            (matrix(s+h,v,order)-matrix(s-h,v,order))/(2*h*np.cos(v)[:,None]),
            (matrix(s,v+h,order)-matrix(s,v-h,order))/(2*h))]


def exact_flow(flow,s,v,time):
    output=[]
    for take in np.array_split(np.arange(len(s)),max(1,len(s)//800)):
        one=np.ones(len(take));z=np.zeros(len(take))
        y=np.concatenate([s[take],v[take],one,z,z,one,z])
        if time:
            sn=solve_ivp(flow.derivative,(0.,time),y,t_eval=[time],method='DOP853',
                        rtol=5.e-8,atol=1.e-9,max_step=.12)
            if not sn.success:raise RuntimeError(sn.message)
            y=sn.y[:,-1]
        output.append(y.reshape(7,-1))
    return np.concatenate(output,axis=1)


def true_input(old,obj,flow,ns,nv,ps,pv,tm,order):
    s,v=grid(ns,nv,ps,pv)
    x0,u0,v0,den0=jet(old,s,v)
    a,b,A,B,C,D,L=exact_flow(flow,s,v,tm)
    x,U,V,den1=jet(obj,a,b)
    un=(A*np.cos(b)/np.cos(v))[:,None]*U+(C/np.cos(v))[:,None]*V
    vn=(B*np.cos(b))[:,None]*U+D[:,None]*V
    tr=torch.from_numpy
    return dict(X=tr(x),U=tr(un),V=tr(vn),old=fund(tr(u0),tr(v0)),
         w=tr(np.cos(v)),ns=ns,nv=nv,H=features(s,v,order),
         visible=(float(den0.min()),float(den1.min())),flow_min=float(np.min((A*D-B*C)*np.cos(b)/np.cos(v))))


def eval_shape(data,par):
    H,Hu,Hv=data['H']
    f=H@par;fu=Hu@par;fv=Hv@par;scale=(f.exp())[:,None]
    X=data['X']
    U=scale*(data['U']+fu[:,None]*X)
    V=scale*(data['V']+fv[:,None]*X)
    E,F,G=fund(U,V);det=E*G-F**2;area=det.clamp_min(1.e-16).sqrt()
    price,mse=sphere_calculation((E,F,G),*data['old'])
    normal=torch.linalg.cross(U,V,dim=1)/area[:,None]
    ns=data['ns'];nv=data['nv'];ww=data['w'].reshape(nv,ns)
    n=normal.reshape(nv,ns,3)
    Nu=((torch.roll(n,-1,1)-torch.roll(n,1,1))/(4*np.pi/ns))/ww[:,:,None]
    Nv=(n[2:]-n[:-2])/(2*np.pi/nv)
    to=lambda x:x.reshape(nv,ns,-1)[1:-1]
    Nu=Nu[1:-1]
    u=to(U);v=to(V)
    b0=(u*Nu).sum(2);b1=((u*Nv+v*Nu)/2).sum(2);b2=(v*Nv).sum(2)
    sub=lambda x:x.reshape(nv,ns)[1:-1]
    tr=(sub(G)*b0-2*sub(F)*b1+sub(E)*b2)/sub(det)
    gauss=(b0*b2-b1*b1)/sub(det)
    focus=(tr.abs()+(tr*tr-4*gauss).clamp_min(1.e-22).sqrt())/2
    wt=data['w'];unit=2*np.pi**2/(ns*nv)
    total=unit*(wt*area).sum()
    nad=unit*(sub(wt*area)*(-gauss).clamp_min(0)).sum()
    return price,mse,focus,total,nad,f


def report(data,par):
    with torch.no_grad():
        p,m,k,A,N,f=eval_shape(data,par)
        wt=data['w']
        old_area=2*np.pi**2/data['ns']/data['nv']*(wt*(data['old'][0]*data['old'][2]-data['old'][1]**2).sqrt()).sum()
        return dict(peak=p.max().item(),rms=(m*wt).sum().div(wt.sum()).sqrt().item(),focus=k.max().item(),
                    area=A.item(),reference_area=old_area.item(),negative_mass_sample=N.item(),
                    max_lograd=f.abs().max().item(),visibility=data['visible'],flow_jac=data['flow_min'])


def main():
    pose=int(os.environ['POSE']);order=8
    old=Initial(1400);obj=Moving(pose);flow=MaterialFlow('frozen/spindle-registration.npz')
    choices=[]
    for tm in (0.,.50,1.,1.25):
        candidate=true_input(old,obj,flow,72,39,.41,.54,tm,order)
        par=torch.zeros(candidate['H'][0].shape[1])
        x=report(candidate,par);choices.append((x['rms'],tm))
        print('PARABOLIC_CHANNEL_INITIAL',pose,tm,json.dumps(x),flush=True)
    best=min(choices)[1]
    train=true_input(old,obj,flow,144,75,.37,.51,best,order)
    val=true_input(old,obj,flow,235,123,.619,.283,best,order)
    par=torch.zeros(train['H'][0].shape[1],requires_grad=True)
    rows=[]
    for stage,(cw,aw) in enumerate(((0.,.05),(.03,1.),(.12,4.))):
        def closure():
            opt.zero_grad()
            p,m,k,A,N,f=eval_shape(train,par)
            wt=train['w']
            loss=((m+1.e-4).sqrt()*wt).sum()/wt.sum()+.09*torch.logsumexp(6*torch.log1p(p),0)/6
            loss=loss+cw*(k-4.9).clamp_min(0).square().mean()+aw*((A-TARGET)/TARGET)**2+.0004*(par**2).sum()
            loss.backward();return loss
        opt=torch.optim.LBFGS([par],lr=.67,max_iter=100,history_size=15,line_search_fn='strong_wolfe')
        opt.step(closure)
        row=dict(pose=pose,stage=stage,flow=best,q=old.q,c=old.c,outlet_length=obj.length,
                 train=report(train,par),validation=report(val,par))
        rows.append(row);print('WHOLE_PHYSICAL_TENSOR',json.dumps(row),flush=True)
    np.savez_compressed('physical-return-shape.npz',coeff=par.detach().numpy(),flow=best,q=old.q,c=old.c)
    Path('physical-return-prices.json').write_text(json.dumps(rows,indent=2))

if __name__=='__main__':
    main()

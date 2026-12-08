"""Confine true varying physical cross sections to each foot's own sampled normal-plane Voronoi limits."""
import json
from pathlib import Path
import numpy as np
from scipy.special import ellipe,ellipeinc,logsumexp
from scipy.spatial.distance import pdist
import world as F
import ellipse as E

R=.3132862
def prepare(n,steps):
    F.R=R;F.P[9]=R
    return E.coarse_models(R,n,steps)

def datum(m,u):
    C,n,b=m['pieces'];c=C(u);n=n(u);b=b(u);g=c-R*n
    return c,n,b,g

def limits(m,u):
    c,n,b,g=datum(m,u)
    delta=g[None,:,:]-g[:,None,:];d2=(delta*delta).sum(-1)
    x=np.einsum('ijk,ik->ij',delta,n);y=np.einsum('ijk,ik->ij',delta,b)
    den=np.hypot(x,y);mask=(den>1e-16)
    H=np.full_like(x,1.e4);H[mask]=d2[mask]/(2*den[mask])
    return x/(1e-20+den),y/(1e-20+den),H

def widths(geometry,steps,u,par):
    ratio,amp,beta,gain,buffer,slope=par
    lim=np.full(len(u),amp)
    for t,(ex,ey,h) in zip(steps,geometry):
        be=E.direct(beta,t,u,0);c=np.cos(be)[:,None];s=np.sin(be)[:,None]
        p=c*ex+s*ey;q=-s*ex+c*ey
        norm=np.hypot(c,ratio*s)
        e=np.hypot(p,ratio*q)-(c*p-ratio**2*s*q)/norm
        allow=np.maximum(0,h-R-buffer)/np.maximum(1.e-10,e)
        lim=np.minimum(lim,np.min(allow,axis=1))
    # Smooth a positive width below the sampled directional envelope.
    # min(cap(v)+slope*distance(u,v)) is a periodic lower smoothing of cap.
    du=u[:,None]-u[None,:]
    dd=np.sqrt(.04**2+2-2*np.cos(du))-.04
    eta=.002
    soft=-eta*logsumexp(-(lim[None,:]+slope*dd)/eta,axis=1)
    # Positive-part smoothing only reduces a nonnegative candidate width.
    soft=np.maximum(soft,0);return gain*(np.sqrt(soft**2+.005**2)-.005),lim

def elliptic_arc(x,rat,a):
    half=np.floor((x+np.pi)/(2*np.pi));z=x-2*np.pi*half
    norm_angle=np.arctan2(np.sin(z),rat*np.cos(z))+2*np.pi*half
    m=1-rat**2
    return a*(ellipeinc(x-np.pi/2,m)+ellipe(m))+R*norm_angle

def shape(m,par,t,u,q,af):
    rat,A,beta,gain,buffer,slope=par
    a=np.maximum(0,af(u))[:,None];b=rat*a
    be=E.direct(beta,t,u[:,None],0);c=np.cos(be);s=np.sin(be)
    t0=np.arctan2(-rat*s,c);Pbar=R+2*a*ellipe(1-rat**2)/np.pi
    target=elliptic_arc(t0,rat,a)+Pbar*q[None,:]
    low=np.broadcast_to(t0-2*np.pi,target.shape).copy();high=np.broadcast_to(t0+2*np.pi,target.shape).copy()
    for it in range(48):
        f=(low+high)/2
        dd=elliptic_arc(f,rat,a)-target
        low=np.where(dd<0,f,low);high=np.where(dd>=0,f,high)
    f=(low+high)/2
    error=float(abs(elliptic_arc(f,rat,a)-target).max())
    if error>1e-9:
        idx=np.unravel_index(np.argmax(abs(elliptic_arc(f,rat,a)-target)),target.shape)
        raise ValueError(('failed true arc inverse',idx,error,float(low[idx]),float(high[idx]),float(target[idx])))
    def at(v):
        cc=np.cos(v);ss=np.sin(v);vel=np.hypot(ss,rat*cc)
        return a*cc+R*rat*cc/vel,b*ss+R*ss/vel
    xx,yy=at(f);cx,cy=at(t0);xx-=cx;yy-=cy
    x,y=c*xx-s*yy,s*xx+c*yy
    C,N,B,G=datum(m,u)
    return C[:,None,:]+x[...,None]*N[:,None,:]+y[...,None]*B[:,None,:],float(abs(elliptic_arc(f,rat,a)-target).max()),Pbar

def screen(ms,steps,par,u,q,af,strict,extra=False):
    xs=[];ds=[];worst=0.;res=0.;gw=0.;d0=None;diam=None;grams=[]
    for m,t in zip(ms,steps):
        x,er,bar=shape(m,par,t,u,q,af);xs.append(x);res=max(res,er)
        W=E.jets(x);G,N,K,ar=F.geometry(W);gw=max(gw,float(abs(G[...,1,1]-bar**2).max()));grams.append(G)
        if d0 is None:
            ev,V=np.linalg.eigh(G);A=(V/np.sqrt(ev)[...,None,:])@V.swapaxes(-1,-2);d0=G
        worst=max(worst,float(abs(np.log(np.linalg.eigvalsh(A@G@A))).max()))
        if strict:
            if diam is None:diam=E.diag(x)[2]
            ds.append(E.diag(x,True,diam/10))
        else:
            D=E.diag(x)[2];ds.append(dict(k=K,D=D,area=ar,balls=0.,opposite=0.));diam=ds[0]['D']
    iu=slice(None,None,max(1,len(u)//28));iq=slice(None,None,max(1,len(q)//24))
    d=pdist(xs[0][iu,iq].reshape(-1,3));d1=pdist(xs[-1][iu,iq].reshape(-1,3))
    obj=dict(par=par,mark_fraction=float(abs(d1-d).max()/2/diam),geometry_ratio=float(max(v['k'] for v in ds)*diam/10),shape_lower=abs(ds[0]['D']-ds[-1]['D'])/2,log=worst,arc_residual=res,Gqq_error=gw,rows=ds)
    return (obj,np.asarray(xs),np.asarray(grams)) if extra else obj

def main():
    out=Path('world');out.mkdir(exist_ok=True)
    steps=np.linspace(0,1,5);ms=prepare(2048,steps)
    foot=np.arange(128)*2*np.pi/128;geometry=[limits(m,foot) for m in ms]
    u=np.arange(40)*2*np.pi/40;q=np.arange(48)*2*np.pi/48
    coarse=[];presets=[]
    for rat in [.13,.27]:
        for k,ph,shift in [(0,0.,0.),(1,0.,.14),(1,1.57,-.12),(2,0.,.13),(2,1.57,0.)]:
            for delt in [.63,-.84]:
                beta=[k,ph,.17 if k else 0.,shift-.28,delt]
                for buf in [.14,.245]:
                    for gain in [.32,.74]:
                        par=[rat,.75,beta,gain,buf,.28]
                        width,cap=widths(geometry,steps,foot,par);af=F.spline(width)
                        o=screen(ms[::2],steps[::2],par,u,q,af,False)
                        o['width_range']=[float(width.min()),float(width.max())]
                        coarse.append(o);presets.append((par,width,cap))
    pick=set()
    for price in [lambda z:z['geometry_ratio'],lambda z:-z['mark_fraction']+max(z['geometry_ratio']-1,0)*.28,lambda z:-z['shape_lower']/z['rows'][0]['D']+max(z['geometry_ratio']-1,0)*.15,lambda z:abs(z['geometry_ratio']-.98)-.2*z['mark_fraction']]:
        pick.update(sorted(range(len(coarse)),key=lambda j:price(coarse[j]))[:3])
    # The geometry at all intermediate times uses the same fixed smooth width function.
    ts=np.linspace(0,1,9);ms=prepare(4096,ts);u=np.arange(128)*2*np.pi/128;q=np.arange(144)*2*np.pi/144;held=[]
    for i in sorted(pick):
        p,w,c=presets[i];obj,xs,grams=screen(ms,ts,p,u,q,F.spline(w),True,True);obj['coarse_index']=i;obj['width_range']=[float(w.min()),float(w.max())];held.append(obj)
        np.savez_compressed(out/f'whole-admissible-physical-section-{i}.npz',x=xs.astype(np.float32),G=grams.astype(np.float32),u=u,q=q,t=ts,foot=foot,width=w,site_limit=c)
        print('confined-section',json.dumps([i,obj['width_range'],obj['mark_fraction'],obj['geometry_ratio'],obj['shape_lower'],obj['log'],min(z['opposite'] for z in obj['rows']),obj['arc_residual'],obj['Gqq_error']]),flush=True)
    (out/'all-physical-section-results.json').write_text(json.dumps(dict(coarse=coarse,held=held),indent=1))
    print('physical-count',len(coarse),len(held),flush=True)
if __name__=='__main__':main()

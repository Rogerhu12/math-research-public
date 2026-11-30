"""Register each true parallel by arclength and project its physical position and first jets."""
import argparse
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy.linalg import solve


def module(n):
    sp=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'))
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m


W=module('3f95_short_waist_higher_resonant_position')
L,N,J=W.L,W.N,W.J


def evaluate(C,u):
    z=np.exp(1j*u)[...,None]
    y=np.zeros((*u.shape,C.shape[-1]),dtype=complex)
    for j in range(C.shape[1]-1,0,-1):y=y*z+C[:,j:j+1,:]
    return C[:,0:1,:].real+(2*y*z).real


def primitive(C,u):
    return evaluate(C,u)[:,:,0]-evaluate(C,np.zeros((len(u),1)))[:,:,0]


def register(g,c):
    nr=len(g.labels)//len(g.u);nu=len(g.u);M=(g.S.ks[-1]+g.S.m.n+3)
    integrate=lambda y:np.fft.rfft(y,axis=1)/nu
    trunc=min(nu//2-1,3*M)
    P,V,U,A,B,D=[(p+a@c).reshape(nr,nu,3) for p,a in zip(g.init,g.B)]
    speed=np.linalg.norm(U,axis=2);db=np.sum(U*B,axis=2)/speed
    mean=speed.mean(axis=1)[:,None];dm=db.mean(axis=1)[:,None]
    def prim(y):
        f=integrate(y)[:,:trunc+1]
        f[:,0]=0.;f[:,1:]/=(1j*np.arange(1,trunc+1))
        return f[:,:,None]
    cs,cb=prim(speed),prim(db)
    theta=np.broadcast_to(g.u[None,:],(nr,nu));a=theta.copy()
    fs=integrate(speed)[:,:trunc+1,None]
    for _ in range(5):
        error=mean*(a-theta)+primitive(cs,a)
        a-=error/evaluate(fs,a)[:,:,0]
    miss=float(np.max(abs(mean*(a-theta)+primitive(cs,a))))
    if miss>2e-12:raise ArithmeticError(('true parallel inverse',miss))
    d=evaluate(fs,a)[:,:,0]
    ux=-(dm*(a-theta)+primitive(cb,a))/d
    up=mean/d
    pa,va,ua=[evaluate(integrate(xx)[:,:M+1],a) for xx in (P,V,U)]
    dp=pa-P;ds=va+ux[:,:,None]*ua-V;du=up[:,:,None]*ua-U
    return (dp,ds,du),dict(inverse_residual=miss,minimum_derivative=float(up.min()),angle_shift=float(np.max(abs(a-theta))),
        truncated_speed_tail=float(np.max(2*np.sum(np.abs(integrate(speed)[:,trunc+1:]),axis=1))))


def project(g,vals,weight):
    s=g.S;nu=len(g.u);angular=J.fs(g.u,s.ks,0)
    yy,ys,yu=[np.einsum('tuc,uk->tkc',v,angular,optimize=True)*2/nu for v in vals]
    for a in (yy,ys,yu):a[:,0]*=.5
    m=len(s.ks);d=np.zeros_like(yu)
    d[:,1:m+1]=-s.ks[None,:,None]*yu[:,m+1:];d[:,m+1:]=s.ks[None,:,None]*yu[:,1:m+1]
    rr,rs=[np.vstack([r.toarray() for r,a in group.factors]) for group in g.B[:2]]
    ws=weight*g.l.reshape(-1,nu)[:,0]**2;wu=weight*g.m.reshape(-1,nu)[:,0]**2
    H=rr.T@rr+rs.T@(ws[:,None]*rs);G=rr.T@(wu[:,None]*rr)
    b=np.einsum('ti,tkc->ikc',rr,yy+wu[:,None,None]*d,optimize=True)+np.einsum('ti,tkc->ikc',rs,ws[:,None,None]*ys,optimize=True)
    x=np.zeros_like(b)
    for k in range(m+1):
        inds=[0] if k==0 else [k,k+m]
        x[:,inds]=solve(H+k*k*G,b[:,inds].reshape(s.nr,-1),assume_a='pos').reshape(s.nr,len(inds),3)
    B=W.Basis(s);z=[]
    for k,typ in B.desc:
        if typ=='z':z.append(x[:,k,2])
        else:z.append((x[:,k,0]+(1 if typ=='+' else -1)*x[:,m+k,1])/2)
    return B.pack(np.array(z).T)


def main():
    p=argparse.ArgumentParser()
    for k in ('warm','out'):p.add_argument(k,type=Path)
    p.add_argument('--order',type=int,default=5);p.add_argument('--spans',type=int,default=32)
    p.add_argument('--degree',type=int,default=40);p.add_argument('--rad',type=int,default=72)
    o=p.parse_args();m=W.Model(o.order);s=N.Eq.space(SimpleNamespace(Space=W.Space,J=J),m,o.spans,np.arange(1,o.degree+1),3)
    c=N.Eq.load(o.warm,s);parent=L.sha(c)
    train=W.Grid(s,o.rad,4*o.degree+40,0.)
    gs=[W.Grid(s,o.rad+d,3*o.degree+j,q) for d,j,q in ((0,0,.23),(8,12,.79),(14,24,.018),(5,18,0.))]
    def obs(y):
        for g in gs:N.D.install(g,y)
        return [g.evaluate(y) for g in gs]
    N.D.install(train,c);vals,computed=register(train,c)
    initial=obs(c);best=(max(v['peak'] for v in initial),c,initial,None)
    trials=[]
    for w in (1e-7,.001,.025,.45):
        dx=project(train,vals,w)
        for a in (.25,.5,.75,1.):
            y=c+a*dx;z=obs(y);pk=max(v['peak'] for v in z)
            im=gs[1].compare(y)
            k=max(v['K'] for v in z)
            trials.append(dict(w=w,a=a,peak=pk,K=k,images=im))
            if pk>=best[0] or not all(zk['peak']<ik['peak'] for zk,ik in zip(z,initial)):continue
            if k*im['r_trial']>=.995 or im['held_sample']<=.0508*im['D_sample'] or im['W']<=im['r_trial']+.001 or im['offset']>=1.95:continue
            best=(pk,y,z,dict(weight=w,alpha=a,images=im))
    peak,y,final,accepted=best;o.out.mkdir(parents=True,exist_ok=True)
    np.savez(o.out/'field.npz',c=y,spans=s.spans,ks=s.ks,eps=m.eps,roots=m.bs,equator_multiplicity=3,order=m.n)
    r=dict(initial=initial,final=final,accepted=accepted,parent=parent,field=L.sha(y),trials=trials,registration=computed)
    (o.out/'actual.json').write_text(json.dumps(r,default=float))
    print('actual parallel registration',parent,L.sha(y),initial[0],peak,accepted,computed,flush=True)


if __name__=='__main__':main()

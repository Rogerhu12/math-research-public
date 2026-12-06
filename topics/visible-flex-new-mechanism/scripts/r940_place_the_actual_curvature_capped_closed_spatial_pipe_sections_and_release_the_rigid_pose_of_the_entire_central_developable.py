"""Place actual curvature-capped material sections while preserving the exact middle sleeve."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
import entire
import median
import pipewave
import rect
import solve
import tangents
import framescreen


def seed(o,q,coeff,x,u,ns,pose,c,old):
    """Reconstruct only changed circles. Outside, use the saved six actual derivatives."""
    Y=old.copy();core=[];transition=[]
    inds=np.array([i for i,s in enumerate(x) if pipewave.cutoff(o,s)[0]>0],int)
    if not len(inds):return Y,core,transition
    m=tangents.Map(o,q,coeff,x[inds],ns,pose)
    r=o.cfg['ball_radius']
    for i,sl in zip(inds,m.s):
        y=sl.get(m.u,c)[0];w,wp,wpp=pipewave.cutoff(o,x[i])
        z,report=pipewave.carrier(y,m.u,sl.p,sl.dp,sl.ddp,o.a,r)
        if w==1.:
            Y[i]=tangents.vec_coeff(z,u)
            core.append(dict(x=float(x[i]),**report))
        else:
            mix=pipewave.blend(y,z,w,wp,wpp)
            fn,info=median.row_samples(mix,sl.p,sl.dp,sl.ddp,0.,0.,0.)
            Y[i]=fn(u);transition.append(dict(x=float(x[i]),weight=float(w),closure=info['closure'],
                                           separation=info['min_relative_separation']))
    return Y,core,transition


def ramp(x,a,b):
    v,d,h=entire.quintic((x-a)/(b-a))
    return np.stack([v,d/(b-a),h/(b-a)**2],axis=1)


def masks(o,x):
    a,b,c,d,s=o.edges[1:6];L=o.lengths
    # Compact disjoint-ended profiles. The final one is literally constant on the
    # open whole middle sleeve before it releases below both retained nose marks.
    intervals=[(a+.1*L[1],a+.62*L[1],b+.20*L[2],b+.83*L[2]),
               (a+.56*L[1],b+.16*L[2],b+.74*L[2],c+.21*L[3]),
               (b+.23*L[2],b+.85*L[2],c+.20*L[3],c+.70*L[3]),
               (c+.07*L[3],c+.48*L[3],c+.80*L[3],d-.01),
               (b+.40*L[2],c+.55*L[3],s+.08*L[5],s+.56*L[5])]
    return np.stack([ramp(x,l,m)-ramp(x,n,r) for l,m,n,r in intervals],axis=2)


CENTRE=np.array([0.,0.,2.])


def place(Y,w,step):
    z=Y.copy()
    shifts=np.einsum('iak,kb->iab',w,step[:,:3])
    angles=np.einsum('iak,kb->iab',w,step[:,3:])
    for axis,v in zip(np.eye(3),np.moveaxis(angles,2,0)):
        theta=v[:,0,None,None,None];first=v[:,1,None,None];sec=v[:,2,None,None]
        z[:,:,0]-=CENTRE
        ex=np.cross(axis,z);exx=np.cross(axis,ex)
        a=z.copy()
        a[:,:,1]+=first*ex[:,:,0]
        a[:,:,3]+=2*first*ex[:,:,1]+sec*ex[:,:,0]+first**2*exx[:,:,0]
        a[:,:,4]+=first*ex[:,:,2]
        z=np.cos(theta)*a+np.sin(theta)*np.cross(axis,a)+(1-np.cos(theta))*np.sum(axis*a,axis=-1,keepdims=True)*axis
        z[:,:,0]+=CENTRE
    for j,h in [(0,0),(1,1),(3,2)]:
        z[:,:,j]+=shifts[:,h,None,:]
    return z


def derivatives(Y,w):
    n,m=Y.shape[:2];k=w.shape[2]
    D=np.zeros((n,m,6,3,k,6))
    base=Y.copy();base[:,:,0]-=CENTRE
    for i in range(k):
        z,z1,z2=np.moveaxis(w[:,:,i],1,0)
        for j,h in [(0,z),(1,z1),(3,z2)]:
            D[:,:,j,:,i,:3]=h[:,None,None,None]*np.eye(3)
        for a,axis in enumerate(np.eye(3)):
            s=np.cross(axis,base);d=z[:,None,None,None]*s
            d[:,:,1]+=z1[:,None,None]*s[:,:,0]
            d[:,:,3]+=z2[:,None,None]*s[:,:,0]+2*z1[:,None,None]*s[:,:,1]
            d[:,:,4]+=z1[:,None,None]*s[:,:,2]
            D[:,:,:,:,i,3+a]=d
    return D.reshape(n,m,6,3,6*k)


class Layout:
    def __init__(self,o,x,u,Y):
        self.o=o;self.x=x;self.u=u;self.Y=Y;self.r=o.cfg['ball_radius']
        raw=o.sample(x,u);self.h=np.linalg.norm(raw[:,:,1],axis=-1);self.p=np.linalg.norm(raw[:,:,2],axis=-1)
        self.static=entire.complements(o,len(u));self.w=masks(o,x)
    def score(self,y):
        h,p=self.h,self.p
        R,K,B=rect.geom(y,h.ravel(),p.ravel(),self.static,self.r)
        area=np.linalg.norm(np.cross(y[:,:,1],y[:,:,2]),axis=-1)/(p*h)
        return dict(spectrum=R,curvature=K,ball=B,min_area=float(np.min(area)),
                    guu=float(np.max(abs(np.sum(y[:,:,2]**2,axis=-1)/p**2-1))))
    def model(self):
        Y=self.Y;D=derivatives(Y,self.w)
        h,p=self.h,self.p
        T=np.stack([Y[:,:,1]/h[:,:,None],Y[:,:,2]/p[:,:,None]],axis=-1)
        vals,vec=np.linalg.eigh(T.swapaxes(-2,-1)@T-np.eye(2))
        i,j,k=np.unravel_index(np.argsort(abs(vals).ravel())[-900:],vals.shape)
        v=vec[i,j,:,k];tv=(T[i,j]@v[:,:,None])[:,:,0]
        delta=D[i,j,1]*(v[:,0]/h[i,j])[:,None,None]+D[i,j,2]*(v[:,1]/p[i,j])[:,None,None]
        cost=vals[i,j,k];J=2*np.einsum('ni,nij->nj',tv,delta)*np.sign(cost)[:,None]
        (C,c),(B,b),pair=tangents.extra_rows(self,Y,D,self.r)
        e=np.sqrt(np.maximum(1-b,1.e-16))
        return [J,C,B/(2*e[:,None])],[abs(cost),c,1-e],D,pair


def main(prior,terminal,previous,out):
    out.mkdir(parents=True,exist_ok=True)
    j=json.loads(Path('old.json').read_text())['joint'];o=entire.Body(j['old'])
    opt=entire.Body(dict(j['old'],modes=j['modes'],radial_knots=j['radial_knots']))
    cfg=json.loads(next(terminal.rglob('actual-terminal-spatial-basis.json')).read_text())
    coeff=np.load(next(terminal.rglob('whole-binormal-controls-1.000000.npz')))['c']
    f=np.load(next(prior.rglob('rectified-original-bend-sleeves-1.00000000.npz')))
    q=solve.Shape(o,opt,f,cfg)
    co=np.load(next(previous.rglob('true-spatial-median-controls.npz')))
    hs=[z.raw[0,0].copy() for z in o.hard()]
    target=tangents.inclined.spin(np.array(hs),2.38);target[:,2]-=.96
    axis=target[1]-target[0];axis/=np.linalg.norm(axis)
    pose=(float(co['twist']),axis,target[0])
    cases=[];record=dict(pose=pose[0],layouts={},steps=[])
    names=['work','held','final']
    for name,ns in zip(names,[96,128,192]):
        prev=np.load(next(previous.rglob('whole-physical-median-final-'+name+'.npz')))
        x,u=prev['x'],prev['u'];Y,core,tr=seed(o,q,coeff,x,u,ns,pose,co['c'],prev['jet'])
        m=Layout(o,x,u,Y);cases.append(m)
        f=out/('curvature-capped-latitudes-'+name+'-seed.npz')
        np.savez_compressed(f,x=x,u=u,actual=Y)
        entry=dict(seed=m.score(Y),core=core,transition=tr,points=int(len(x)*len(u)))
        record['layouts'][name]=entry
        (out/'controlled-physical-latitudes.json').write_text(json.dumps(record))
        print('NEW_CLOSED_PHYSICAL_SECTIONS',name,entry['points'],entry['seed'],len(core),len(tr),flush=True)
    r=cases[0].r
    cur=[m.score(m.Y) for m in cases]
    scale=np.maximum([max(v['spectrum'] for v in cur[:2]),r*max(v['curvature'] for v in cur[:2])-1.,1.],.01)
    weight=np.array([1.,1.,.7])/scale
    def merit(vs):
        return float(weight@np.array([max(v['spectrum'] for v in vs),r*max(v['curvature'] for v in vs)-1,max(v['ball'] for v in vs)]))
    history=[]
    for it in range(6):
        M=cases[0];blocks,cs,D,pair=M.model();dim=D.shape[-1]
        if it==0:
            probe=np.sin(np.arange(dim)+.4).reshape(-1,6);t=3.e-6
            fd=(place(M.Y,M.w,t*probe)-place(M.Y,M.w,-t*probe))/(2*t)
            err=float(np.max(abs(fd-D@probe.ravel())/(1+abs(fd))))
            print('FULL_SIX_RIGID_SECTION_DERIVATIVE',err,flush=True)
            if err>1.e-6:raise ArithmeticError(err)
            record['direction_error']=err
        mat=np.vstack([np.column_stack((v,-np.ones((len(v),1))*np.eye(3)[s])) for s,v in enumerate(blocks)])
        sol=linprog(np.r_[np.zeros(dim),weight],A_ub=mat,b_ub=-np.concatenate(cs),
                    bounds=[(-.12,.12)]*dim+[(0,None)]*3,method='highs',options={'time_limit':15.})
        if not sol.success:
            record['steps'].append(dict(solver=sol.message));break
        move=sol.x[:dim].reshape(-1,6);best=None
        for a in [1.,.5,.25,.125,.0625]:
            trial=[place(m.Y,m.w,a*move) for m in cases[:2]]
            obs=[m.score(v) for m,v in zip(cases[:2],trial)];cost=merit(obs)
            if cost<merit(cur[:2])-1.e-6 and (best is None or cost<best[0]):best=cost,a,obs
        if best is None:
            record['steps'].append(dict(rejected=True,source_pair=pair));break
        cost,a,obs=best;history.append(a*move)
        for m in cases:m.Y=place(m.Y,m.w,a*move)
        cur=[m.score(m.Y) for m in cases]
        record['steps'].append(dict(amplitude=a,work=cur[0],held=cur[1],independent=cur[2],source_pair=pair))
        np.savez_compressed(out/'true-latitude-pose-steps.npz',steps=history,pivot=CENTRE)
        print('FINITE_WHOLE_SLEEVE_POSE',it,json.dumps(record['steps'][-1]),flush=True)
        (out/'controlled-physical-latitudes.json').write_text(json.dumps(record))
    for m,name in zip(cases,names):
        np.savez_compressed(out/('curvature-capped-latitudes-'+name+'-final.npz'),x=m.x,u=m.u,actual=m.Y)
        record['layouts'][name]['final']=m.score(m.Y)
        record['layouts'][name]['screen']=framescreen.diagnostic(o,m.x,m.u,m.Y,r)
    record['motion_witnesses']=dict(physical_change=0.,reason='all position and tangent-profile masks vanish on open neighborhoods of both original polar marks')
    (out/'controlled-physical-latitudes.json').write_text(json.dumps(record))
    print('COMPLETE_CLOSED_PIPE_SECTIONS',json.dumps({k:v['final'] for k,v in record['layouts'].items()}),flush=True)


if __name__=='__main__':
    main(*[Path(s) for s in sys.argv[1:]])

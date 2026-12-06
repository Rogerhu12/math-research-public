"""Offset tilted inserts, genuine C2 radial joins, and the metric in true arclength material coordinates."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import BPoly, PchipInterpolator
from scipy.spatial import ConvexHull, cKDTree, distance
import r940_fit_one_annulus_between_two_genuinely_tilted_flat_openings_and_rotate_its_two_true_caps_through_the_complete_material_phase as prior


class HermiteAnnulus(prior.Annulus):
    def __init__(self,cfg):
        super().__init__(cfg,cfg['tilt'])
        self.top=prior.world_rotation(self.tilt,'y')
        self.center=np.array([cfg['offset'],0.,cfg['height']])
        e=cfg['edge'];speed=cfg['speed']
        left=np.vstack((self.center,(cfg['a']+speed*e)*self.top[:,0],(cfg['a']+speed*e)*self.top[:,1]))
        right=np.vstack((np.zeros(3),(cfg['b']-speed*e)*np.eye(3)[0],(cfg['b']-speed*e)*np.eye(3)[1]))
        dl=speed*np.vstack((np.zeros(3),self.top[:,0],self.top[:,1]))
        dr=speed*np.vstack((np.zeros(3),np.eye(3)[0],np.eye(3)[1]))
        self.join=BPoly.from_derivatives([e,1-e],[[left,dl,np.zeros((3,3))],[right,dr,np.zeros((3,3))]])
        self.sides=(left,right,dl,dr)

    def layout(self,q,v):
        _,jac,axes,shape=super().layout(q,v)
        e=self.cfg['edge'];l,r,dl,dr=self.sides
        A=[self.join(q,k) for k in range(3)]
        for mask,p,T,dT in [(q<e,e,l,dl),(q>1-e,1-e,r,dr)]:
            A[0][mask]=T+(q[mask]-p)[:,None,None]*dT
            A[1][mask]=dT
            A[2][mask]=0.
        a=np.stack((np.ones_like(v),np.cos(v),np.sin(v)))
        a1=np.stack((np.zeros_like(v),-np.sin(v),np.cos(v)))
        a2=np.stack((np.zeros_like(v),-np.cos(v),-np.sin(v)))
        raw=[np.einsum('qvc,va->qac',tab,ang) for tab,ang in
             [(A[0],a),(A[1],a),(A[0],a1),(A[2],a),(A[1],a1),(A[0],a2)]]
        return raw,jac,axes,shape


def primitive(a):
    n=a.shape[1]
    freq=np.arange(n//2+1)
    c=np.fft.rfft(a,axis=1)
    p=np.zeros(len(freq),complex);p[1:]=1/(1j*freq[1:])
    y=np.fft.irfft(c*p.reshape((1,-1)+(1,)*(a.ndim-2)),n=n,axis=1)
    return y-y[:,:1]


def metric(Y,layout,rows):
    _,P,Q,_,T,_=Y
    speed=np.linalg.norm(Q,axis=2,keepdims=True)
    if np.min(speed)<1e-9:raise ValueError('material circle not regular')
    ell=speed.mean(axis=1,keepdims=True)
    unit=Q/speed;sq=(unit*T).sum(axis=2,keepdims=True)
    ratio=sq.mean(axis=1,keepdims=True)/ell
    d=primitive(sq-ratio*speed)/speed
    A=P-d*Q
    E=(A*A).sum(axis=2,keepdims=True)
    Ebar=(E*speed).mean(axis=1,keepdims=True)/ell
    mixed=(A*unit).sum(axis=2,keepdims=True)
    m=mixed/np.sqrt(Ebar);e=E/Ebar-1
    spec=(abs(e)+np.hypot(e,2*m))/2
    val=dict(E=Ebar[:,0,0],L=ell[:,0,0],shear=m[:,:,0],radial=e[:,:,0],spectrum=spec[:,:,0],
             phi=primitive(speed/ell-1)[:,:,0]+2*np.pi*np.arange(P.shape[1])/P.shape[1])
    if not rows:return val
    _,B,ax,_=layout
    _,dq,dv,_,dqv,_=B
    dv_speed=unit[:,:,ax]*dv
    dv_sq=(T[:,:,ax]-sq*unit[:,:,ax])*dv/speed+unit[:,:,ax]*dqv
    dv_ratio=(dv_sq.mean(axis=1,keepdims=True)-ratio*dv_speed.mean(axis=1,keepdims=True))/ell
    dd=(primitive(dv_sq-ratio*dv_speed-speed*dv_ratio)-d*dv_speed)/speed
    change=dq-d*dv
    dE=2*(A[:,:,ax]*change-(A*Q).sum(axis=2,keepdims=True)*dd)
    dEbar=(speed*dE+(E-Ebar)*dv_speed).mean(axis=1,keepdims=True)/ell
    de=(dE-(1+e)*dEbar)/Ebar
    dm=(unit[:,:,ax]*change-speed*dd+(A[:,:,ax]-mixed*unit[:,:,ax])*dv/speed)/np.sqrt(Ebar)-.5*m*dEbar/Ebar
    return val,de,dm


def hard_parts(o,v,n):
    inner,ni,outer,no=prior.cap_shapes(o.cfg,o.tilt,v,n)
    return inner+np.array([o.cfg['offset'],0,0]),ni,outer,no


def ball_rows(Y,layout,info,r,hard,rows,ncut):
    _,B,ax,_=layout;X=Y[0].reshape(-1,3)
    N=info[4].reshape(-1,3)
    h,hn=hard
    pts=np.vstack((X,h));normal=np.vstack((N,hn));tree=cKDTree(pts)
    i0=np.arange(len(pts));Vall=[];defects=[]
    for sign in (-1,1):
        center=pts+sign*r*normal
        ds,j=tree.query(center,k=3)
        ds[j==i0[:,None]]=np.inf
        ix=np.argmin(ds,axis=1);ds=ds[i0,ix];j=j[i0,ix];err=r-ds
        # Only pairs with a free endpoint give a useful world derivative.
        pos=(err>0)&((i0<len(X))|(j<len(X)))
        pick=np.flatnonzero(pos)
        if len(pick)>ncut:pick=pick[np.argsort(err[pick])[-ncut:]]
        defects.append(float(err.max()))
        if not rows or len(pick)==0:continue
        i=pick;j=j[i];D=(pts[j]-center[i])/np.maximum(ds[i,None],1e-12)
        V=np.zeros((len(i),len(ax)))
        B0,Bq,Bv=[a.reshape(-1,len(ax)) for a in B[:3]]
        for ids,sg in [(i,+1),(j,-1)]:
            f=ids<len(X);V[f]+=sg*D[f][:,ax]*B0[ids[f]]
        f=i<len(X);ci=i[f]
        P=Y[1].reshape(-1,3)[ci];Q=Y[2].reshape(-1,3)[ci]
        g=info[3].reshape(-1,2,2)[ci]
        comp=np.stack(((P*D[f]).sum(axis=1),(Q*D[f]).sum(axis=1)),axis=1)
        t=np.linalg.solve(g,comp[:,:,None])[:,:,0]
        V[f]-=sign*r*N[ci][:,ax]*(Bq[ci]*t[:,0,None]+Bv[ci]*t[:,1,None])
        Vall.append((V,err[i]))
    return defects,Vall


def system(L,c,cfg,hard,rows=False):
    Y=prior.field(L,c)
    info=prior.geometry(Y);k=info[1];K=cfg['working_curvature']
    if rows:m,de,dm=metric(Y,L,True)
    else:m=metric(Y,L,False)
    e=m['radial'];f=m['shear'];peak=m['spectrum']
    kt=np.maximum(abs(k)/K-1,0.);r=cfg['read_radius']
    balls,br=ball_rows(Y,L,info,r,hard,rows,cfg['ball_rows'])
    ge=float(peak.max());ke=float(np.max(abs(k)));bv=max(0.,max(balls))/r
    cost=float(np.mean(e**2+2*f**2)+.16*ge**2+1.25*np.mean(kt**2)+.040*np.max(kt)**2+.50*bv**2)
    stat=dict(metric=ge,curvature=ke,balls=balls,min_area=float(np.linalg.norm(np.cross(Y[1],Y[2]),axis=2).min()),cost=cost)
    if not rows:return stat,m,Y
    ax=L[2];n=e.size
    highest=np.argsort(peak.ravel())[-max(12,n//11):]
    scale=np.sqrt(.22*n/len(highest))
    D0=de.reshape(n,-1);D1=dm.reshape(n,-1)
    ms=[D0,np.sqrt(2.)*D1,scale*D0[highest],np.sqrt(2.)*scale*D1[highest]]
    vs=[e.ravel(),np.sqrt(2.)*f.ravel(),scale*e.ravel()[highest],np.sqrt(2.)*scale*f.ravel()[highest]]
    # Reuse the established exact two-principal-direction geometric differential.
    nk=min(np.count_nonzero(abs(k)>K),cfg['bend_rows'])
    if nk:
        _,M,load=prior.system(L,c,cfg)
        ms.append(M[3*n:3*n+nk]);vs.append(load[3*n:3*n+nk])
    for a,b in br:
        w=np.sqrt(.8*n/max(len(a),1))/r
        ms.append(w*a);vs.append(w*b)
    return stat,np.vstack(ms),np.concatenate(vs)


def hard_gate(cfg):
    a,b,cfgH,tilt,dx,r=[cfg[k] for k in ('a','b','height','tilt','offset','read_radius')]
    n=256;v=np.arange(n)*2*np.pi/n
    U=np.stack((np.cos(v),np.sin(v),np.zeros(n)),axis=1)
    A=a*U@prior.world_rotation(tilt,'y').T+np.array([dx,0,cfgH]);B=b*U
    dmin=distance.cdist(A,B).min();dmax=np.linalg.norm(A-B,axis=1).max()
    up=2*r*np.arcsin(dmin/(2*r)) if dmin<2*r else np.inf
    return dict(minimum_pair_sample=float(dmin),same_angle_chord_lower=float(dmax),
                radius=r,BLW_upper_if_short=float(up) if np.isfinite(up) else None,
                passes=bool(dmax<up*np.sqrt(1.000001/.999999)))


def read_world(o,c,q,v,phases):
    L=o.layout(q,v);Y=prior.field(L,c);m=metric(Y,L,False);g=prior.geometry(Y);nv=len(v)
    npoint=len(q)*nv;r=o.cfg['read_radius']
    inner,ni,outer,no=hard_parts(o,v,max(12,len(q)//3));ic=o.center
    poly=ConvexHull;series=[];initial=None
    for t in phases:
        W=[];NN=[]
        # Exactly common material mark is defined by the continuous inverse.
        # The following periodic PCHIP reading approximates that inverse on this independent grid.
        for j,x in enumerate(q):
            ugrid=np.r_[m['phi'][j],2*np.pi]
            raw=PchipInterpolator(ugrid,np.r_[v,2*np.pi])((v+t)%(2*np.pi))
            one=prior.field(o.layout(np.array([x]),raw),c)
            W.append(one[0][0]);n=np.cross(one[1][0],one[2][0]);NN.append(n/np.linalg.norm(n,axis=1,keepdims=True))
        Z=prior.world_rotation(-t,'z');R=Z@o.top@prior.world_rotation(t,'z')@o.top.T
        P=np.vstack((np.vstack(W)@Z.T,(inner-ic)@R.T+ic@Z.T,outer))
        N=np.vstack((np.vstack(NN)@Z.T,ni@R.T,no))
        if initial is None:initial=P.copy()
        delta=P-initial
        hull=P[poly(P).vertices];diam=float(distance.pdist(hull).max())
        tree=cKDTree(P);ordered=[]
        for sign in (-1,1):
            d,idx=tree.query(P+sign*r*N,k=4);d[idx==np.arange(len(P))[:,None]]=np.inf
            ordered.append(float(r-d.min()))
        A=initial-initial.mean(axis=0);B=P-P.mean(axis=0)
        rms=max(0.,np.mean(np.sum(A*A+B*B,axis=1))-2*np.linalg.svd(A.T@B/len(P),compute_uv=False).sum())**.5
        series.append(dict(time=t,sample_diameter=diam,ordered_balls=ordered,marked_rms=float(rms),
                           raw=float(np.max(np.linalg.norm(delta,axis=1)))))
    return m,series,float(np.max(abs(g[1])))


def run(cfg,out):
    out.mkdir(parents=True,exist_ok=True);records=[]
    def save():(out/'continuation.json').write_text(json.dumps(records,indent=2)+'\n')
    poses=[]
    for data in cfg['poses']:
        conf=dict(cfg,**data)
        # One free horizontal-center parameter leaves both true round flat openings intact.
        conf['offset']=-data['cancel_fraction']*conf['height']*conf['a']*np.sin(conf['tilt'])/(conf['b']-conf['a']*np.cos(conf['tilt']))
        gate=hard_gate(conf)
        item=dict(parameters=data,offset=float(conf['offset']),necessary_gate=gate,history=[]);records.append(item);save()
        if gate['passes']:poses.append((conf,item))
    for number,(conf,item) in enumerate(poses):
        o=HermiteAnnulus(conf);q=np.unique(np.r_[np.linspace(0.,1.,cfg['radial_points']),
            conf['edge']+(1-2*conf['edge'])*np.linspace(0,1,2*cfg['radial_functions']+1)])
        v=np.arange(cfg['angles'])*2*np.pi/cfg['angles'];L=o.layout(q,v)
        inn,ni,ext,no=hard_parts(o,v,10);hard=(np.vstack((inn,ext)),np.vstack((ni,no)))
        seeds=[o.seed(z) for z in cfg['seeds']]
        def cost(c):return system(L,c,conf,hard)[0]
        seed_read=[cost(c) for c in seeds];which=int(np.argmin([a['cost'] for a in seed_read]))
        c=seeds[which].copy();item.update(seed_reads=seed_read,seed_number=which)
        def ckpt():
            np.savez_compressed(out/f'offset-phase-body-{number}.npz',coeff=c,columns=o.columns,q=q,v=v,
                                layout=np.array([conf[k] for k in ('a','b','height','offset','tilt','speed','edge')]))
            save()
        ckpt()
        for k in range(cfg['steps']):
            st,M,rhs=system(L,c,conf,hard,True);h=dict(base=st);item['history'].append(h);ckpt()
            scale=np.maximum(np.linalg.norm(M,axis=0),1.)
            V=M/scale;D=np.linalg.solve(V.T@V+cfg['ridge']*np.eye(len(c)),-V.T@rhs)/scale
            D/=max(1.,abs(D).max()/cfg['max_step'])
            for f in (1.,.5,.25,.125,.0625,.03125):
                st1=cost(c+f*D)
                if st1['cost']<st['cost']-1e-10 and st1['min_area']>.05:
                    c+=f*D;h.update(scale=f,end=st1);break
            ckpt()
            if 'end' not in h:break
        item['held']=[]
        for nq,nv in cfg['held_grids']:
            points=(np.arange(nq)+.31)/nq;ang=2*np.pi*np.arange(nv)/nv
            m,series,k=read_world(o,c,points,ang,cfg['phases'])
            item['held'].append(dict(grid=[nq,nv],curvature=k,metric=float(m['spectrum'].max()),world=series))
            np.savez_compressed(out/f'held-actual-{number}-{nv}.npz',q=points,v=ang,
                                E=m['E'],longitude=m['phi'],half_perimeter_over_pi=m['L'],radial=m['radial'],shear=m['shear'])
            ckpt()
        print('OFFSET_ARCLENGTH_COMPLETE_PHASE_BODY',json.dumps(dict(parameters=conf['tilt'],offset=item['offset'],
              gate=item['necessary_gate'],accepted=sum('end' in h for h in item['history']),held=item['held'])),flush=True)
if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))

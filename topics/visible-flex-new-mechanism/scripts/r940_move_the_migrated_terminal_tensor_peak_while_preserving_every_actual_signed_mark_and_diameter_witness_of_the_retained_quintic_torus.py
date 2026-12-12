"""Move the actual migrated terminal peak with exact endpoint interpolation and true harmonic stress rows."""
from pathlib import Path
import json
import numpy as np
import attained_terminal_metric_world as old
import measured_harmonic_ridge_stresses as harmonic

RUN=48946723559
HASH='4882bc26a284c8afe8452a96444a1da3f8d2e42ca391ac749223184017b87e9b'
CHOICE=2
OUT='protected_terminal_landmarks_in_the_local_directional_continuation_of_the_contracting_harmonic_torus.json'
PAR='full_accepted_dyadic_terminal_world_with_all_signed_anchors_and_the_diameter_chord_preserved.npz'


def read(p):
    K,tk,den,ep,R,cap,guards,cells,nodes,scales,_=old.read(p)
    d=json.loads((p/old.OUT).read_text())
    if not d['finished'] or d['selected']!=CHOICE or d['source']!=old.RUN or d['sha256']!=old.HASH:
        raise ValueError('wrong completed directional world')
    tube=d['trials'][CHOICE]['tube']
    if not tube['complete'] or tube['changed_cells']!=103:raise ValueError('missing complete donor geometry')
    with np.load(p/old.PAR,allow_pickle=False) as z:
        if int(z['source'])!=old.RUN or int(z['choice'])!=CHOICE or int(z['denominator'])!=den or not np.array_equal(z['times'],tk) or not np.array_equal(z['scale_units'],scales):
            raise ValueError('different physical coefficients or scale clock')
        Y=z['controls'].copy()
    if not np.array_equal(Y[0],K[0]):raise ValueError('different initial metric')
    a=d['actual'][str(CHOICE)]
    return Y,tk,den,ep,R,cap,guards,cells,nodes,scales,dict(worst={CHOICE:a['worst']},sections=a['sections'])


def marks(ep,guards):
    return np.unique(np.vstack([np.asarray(ep['terminal_pair']),*(np.asarray(g['q']) for g in guards)]),axis=0)


def assert_anchors(K,Y,den,ep,guards):
    cert=old.parent.clock.old.cert;cert.DEN=den
    for q in marks(ep,guards):
        if any(a!=b for a,b in zip(cert.exact_point(K[-1],q),cert.exact_point(Y[-1],q))):
            raise ArithmeticError('a protected actual material point moved')


def distinct(q,weight,n,start):
    chosen=[np.array(v) for v in start]
    for i in np.argsort(-weight):
        if all(np.linalg.norm((q[i]-p+.5)%1-.5)>.075 for p in chosen):chosen.append(q[i])
        if len(chosen)==n:break
    return chosen


def build(K,tk,den,peak,q,Basis,ep,guards):
    nx,ny=K.shape[1:3];B=Basis(q,nx,ny,2)
    j=B.jets(K[-1].astype(float)/den);T=j[:,1:3];B0=B.jets(K[0].astype(float)/den)
    T0=B0[:,1:3];W=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(1,2)))
    g=W@T;E=np.linalg.eigvalsh(g@g.swapaxes(1,2))
    top=distinct(q,E[:,1],4,[peak[1]]);bot=distinct(q,-E[:,0],2,[peak[0]])
    stress=np.zeros(len(q))
    for t in (.84,.91,.9575,1.):
        j=B.jets(old.source_at(K,t,tk)/den)
        stress=np.maximum(stress,np.max(abs(old.frame(j)[3]),axis=1))
    foci=distinct(q,stress,4,[]);centers=np.array([*top,*bot,*foci]);b=Basis(centers,nx,ny,1)
    c=b.jets(K[0].astype(float)/den)[:,1:3];w=np.linalg.inv(np.linalg.cholesky(c@c.swapaxes(1,2)))
    grid=np.stack(np.meshgrid(np.arange(nx)/nx,np.arange(ny)/ny,indexing='ij'),axis=-1)
    dist=np.linalg.norm((grid[None]-centers[:,None,None,:]+.5)%1-.5,axis=-1)
    mask=np.ones((nx,ny))
    for point in marks(ep,guards):
        dx=np.abs((grid-point+.5)%1-.5)*np.array([nx,ny])
        # Every quintic cardinal control affecting the exact marked value is within three knot spacings in each coordinate.
        h=np.clip((np.max(dx,axis=2)-4)/4,0,1);mask=np.minimum(mask,h*h*(3-2*h))
    dims=2*len(centers);bank=np.zeros((len(tk),dims,nx,ny,3),dtype=np.float32)
    for k in np.flatnonzero(tk>.80):
        t=tk[k];P=K[k].astype(float)/den;c=b.jets(P);T=c[:,1:3];Z=w@T;_,V=np.linalg.eigh(Z@Z.swapaxes(1,2))
        N=old.norm(np.cross(T[:,0],T[:,1]));tau=np.clip((t-.80)/.14,0,1);tau=tau*tau*(3-2*tau)
        v=np.clip((1.-t)/.045,0,1);m=mask+(1-mask)*(v*v*(3-2*v))
        for j in range(len(centers)):
            if j<len(top):axis=old.norm(V[j,:,-1]@Z[j]);sg=-1.
            elif j<len(top)+len(bot):axis=old.norm(V[j,:,0]@Z[j]);sg=1.
            else:axis=N[j];sg=-1.
            affine=sg*((P-c[j,0])@axis)[:,:,None]*axis
            for ii,rad in enumerate((.145,.33)):
                bump=np.maximum(0.,1-(dist[j]/rad)**2)**3
                bank[k,2*j+ii]=tau*(m*bump)[:,:,None]*affine
    return bank,centers


def propose(K,tk,den,bank,B,geo,H,nodes,scales,r,data):
    site=old.parent.core.parent.points;Basis=old.parent.core.parent.geom.Basis
    sh=(35,39);q=site(sh,.489);U=Basis(q,*K.shape[1:3],1);modes=old.wave.half_lattice(5)
    init=old.wave.Section(U.jets(K[0].astype(float)/den)[:,1:3].reshape(*sh,2,3),q,modes)
    values=np.asarray(data['sections'],float);values=values[values[:,0]>.8]
    times=np.unique(np.r_[values[np.argsort(-values[:,1])[:3],0],values[np.argsort(-values[:,2])[:3],0],1.])
    gradient=[];hist=[]
    for t in times:
        scale=np.interp(t,nodes,scales)/old.UNIT;T=scale*U.jets(old.source_at(K,t,tk)/den)[:,1:3]
        V=np.array([scale*U.jets(v)[:,1:3] for v in old.source_at(bank,t,tk)])
        sec=old.wave.Section(T.reshape(*sh,2,3),q,modes)
        cost,W,period,h=harmonic.harmonic_stresses(sec,init)
        gw=np.einsum('pij,mpij->m',W,V);gp=np.einsum('pij,mpij->m',h,V)
        gradient.extend((gw,gp));hist.append([float(t),cost['unsmoothed'],period])
    R=np.array(gradient);scale=np.max(abs(R),axis=1);keep=scale>1.e-10;R=R[keep]/scale[keep,None]
    dirs=[];summary=[]
    for trust,cost in ((.055,False),(.11,False),(.075,True),(.14,True)):
        extra=[(R,np.zeros(len(R)))] if cost else []
        x,y=old.fit(K,tk,den,bank,B,geo,H,nodes,scales,r,trust,extra);dirs.append(x)
        summary.append(dict(trust=trust,include_measured_harmonic_rows=cost,linearized=y,
                            wave_and_period_sections=hist,maximum_harmonic_row=float(np.max(R@x,initial=0.))))
    return dirs,summary


if __name__=='__main__':
    old.main(read,build,propose,assert_anchors,RUN,HASH,CHOICE,OUT,PAR)

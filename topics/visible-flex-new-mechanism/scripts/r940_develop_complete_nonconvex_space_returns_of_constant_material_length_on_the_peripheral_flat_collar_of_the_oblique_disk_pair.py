"""Complete symmetric spatial returns with exact arclength and mirror-plane incidence as two affine constraints."""
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.spatial import cKDTree
import r940_evaluate_a_whole_flat_outer_annulus_and_four_planar_open_seats_on_a_finitely_bending_mixed_curvature_translation_disk as native

P=np.tanh(.99*3.2)
CORNER=3.224
Y0=1.23
WIDTH=.012
GL,GW=np.polynomial.legendre.leggauss(20)
I5=lambda z:z**4*(2.5-3*z+z*z)
def eased_integral(x,e=.1):
    x=np.asarray(x);lo=np.minimum(x/e,1.);hi=np.minimum((1-x)/e,1.)
    return np.where(x<e,e*I5(lo),np.where(x<=1-e,x-e/2,1-e-e*I5(hi)))/(1-e)

def cross_section(y,lam):
    y=np.asarray(y)
    c=np.minimum(y,1.)
    by,_,db,_,_,_=native.planar_generator(c,.85,.3,.004/(.3*lam))
    _,f,_,q,_,_=native.planar_generator(c,.85,.3,.004/.3)
    top=np.clip((y-1)/.19,0,1);qs=.004/.3*np.tanh(.3*.85)
    for lo,hi in ((0.,.1),(.1,.9),(.9,1.)):
        extent=np.clip(top-lo,0,hi-lo)
        v=lo+extent[:,None]*(1+GL)/2
        g=qs*(1-eased_integral(v))
        by+=.19*extent*(np.sqrt(1-(g/lam)**2)@GW)/2
        f+=.19*extent*(g@GW)/2
    by+=np.maximum(y-1.19,0)
    q=np.where(y>1,qs*(1-eased_integral(top)),q)
    return by,f,q

def cached_hard(lam,nx=81,ny=17):
    # Body coordinates are (T, e_y, n). The x cut equals the actual native left plateau.
    h=lam*P;c=np.sqrt(1-h*h)
    ax,z,*_=native.planar_generator(np.array([3.27]),3.2,.99,lam)
    eta=c*ax[0]+h*z[0]+1.55
    _,ff,_=cross_section(np.array([Y0]),lam)
    xend,ze,*_=native.planar_generator(np.array([-CORNER]),3.2,.99,lam)
    byend,_,_=cross_section(np.array([Y0]),lam)
    d=eta-c*xend[0]-h*(ze[0]+ff[0]/lam)
    zB=-h*xend[0]+c*(ze[0]+ff[0]/lam)
    y=np.unique(np.r_[np.linspace(-1,1,ny),1.075,1.15,1.19,Y0-WIDTH,Y0,Y0+WIDTH])
    by,f,q=cross_section(y,lam)
    co=np.clip((y-1)/.19,0.,1.)
    sb=co**3*(10-15*co+6*co**2)
    low=-3.3+(3.3-CORNER)*sb
    u=np.linspace(0,1,nx)
    x=(1-u)*low[:,None]+u*(3.27-P*f[:,None])
    a,zz,ad,hd,*_=native.planar_generator(x.ravel(),3.2,.99,lam)
    fy=np.repeat(f,nx)/lam; b=np.repeat(by,nx);q=np.repeat(q,nx)/lam
    dz=np.sqrt(1-q*q);wn=np.sqrt(1-(hd*q)**2)
    n1=-hd*dz/wn;n2=-ad*q/wn;n3=ad*dz/wn
    pos=np.column_stack((c*a+h*(zz+fy)-eta,b,-h*a+c*(zz+fy)))
    nor=np.column_stack((c*n1+h*n3,n2,-h*n1+c*n3))
    m=np.array([-1,1,1])
    s=np.linspace(0,3.1,15)[1:-1,None,None]/3.1
    rp=pos.reshape(-1,nx,3)[:,-1,:];rn=nor.reshape(-1,nx,3)[:,-1,:]
    bridge=rp+s*(rp*m-rp)
    bridgeN=np.broadcast_to(rn,bridge.shape)
    return np.array([d,byend[0],zB]),np.vstack((pos,pos*m,bridge.reshape(-1,3))),np.vstack((nor,nor*m,bridgeN.reshape(-1,3))),2*np.arcsin(h)

def arc(theta0,theta1,bank,R,n):
    # Theta is stopped with zero jerk of the spatial curve at both straight joins.
    t=np.linspace(0,1,n); e=.045; x=eased_integral(t,e)
    th=theta0+(theta1-theta0)*x;D=theta1-theta0
    # beta and its first three theta derivatives vanish at both joins.
    b=256*x**4*(1-x)**4
    db=1024*x**3*(1-x)**3*(1-2*x)
    ddb=1024*x**2*(1-x)**2*(3*(1-2*x)**2-2*x*(1-x))
    if abs(D)<1.e-10: raise ValueError('collapsed angular span')
    be=bank*b;bp=bank*db/D;bpp=bank*ddb/(D*D)
    cb=np.cos(be);sb=np.sin(be);ct=np.cos(th);st=np.sin(th)
    T=np.column_stack((cb*ct,sb,cb*st))
    E=np.column_stack((-st,np.zeros_like(th),ct))
    V=np.column_stack((-sb*ct,cb,-sb*st))
    Tp=cb[:,None]*E+bp[:,None]*V
    vv=np.linalg.norm(Tp,axis=1);N=Tp/vv[:,None];B=np.cross(T,N)
    Tpp=-(cb*cb+bp*bp)[:,None]*T-2*(sb*bp)[:,None]*E+(sb*cb+bpp)[:,None]*V
    ratio=np.einsum('ij,ij->i',B,Tpp)/vv**2
    S=lambda x:x**3*(10+x*(-15+6*x))
    w=np.where(t<e,S(np.minimum(t/e,1.)),np.where(t<1-e,1.,S(np.minimum((1-t)/e,1.))))
    rate=abs(D)/(1-e)*w
    # Use longer physical time precisely where the nonplanar rectifying curve requires it.
    rate_s=R*abs(D)/(1-e)*(1+w*(vv*(1+ratio**2)-1))
    Sgrid=cumulative_simpson(rate_s,x=t,initial=0)
    path=cumulative_simpson(T*rate_s[:,None],x=t,axis=0,initial=0)
    dn=np.gradient(ratio,t,edge_order=2)/rate_s
    k=rate*vv/rate_s
    return path,T,N,B,ratio,dn,k,Sgrid

def construct(base,settings,n):
    H,R,p,b,b1,b2,b3=settings
    start,_,_,phi=base; scale=phi/(2*np.arcsin(P))
    psi=p*scale;beta=b*scale
    Q=[arc(phi,psi,b1*scale**3,R,n),arc(psi,np.pi+beta,b2*scale**3,R,n),
       arc(np.pi+beta,np.pi,b3*scale**3,R,n)]
    take=H-sum(q[-1][-1] for q in Q)
    c=np.cos(psi);cb=np.cos(beta)
    X=start[0]+sum(q[0][-1,0] for q in Q)
    A=(take*cb-X)/(c+cb);Bt=take-A
    # A,B are the actual solution of the entire half-length and x-center equations.
    if min(A,Bt)<0:return {'margin':min(A,Bt)}
    P0=start;pp=[];nn=[];DD=[];ks=[];charts=[];arcid=[]
    for j,q in enumerate(Q):
        path,T,N,B,a,da,k,sg=q
        pp.append(path+P0);nn.append(N);DD.append(-B-a[:,None]*T)
        charts.append(1-WIDTH*abs(da));ks.append(k*(1+a*a)/np.maximum(charts[-1],1e-12))
        arcid.extend([2*j]*len(path))
        P0=P0+path[-1]
        if j<2:
            distance=[A,Bt][j]; u=np.linspace(0,1,max(6,n//4))[:,None]
            pp.append(P0+u*distance*T[-1]);nn.append(np.broadcast_to(N[-1],pp[-1].shape))
            DD.append(np.broadcast_to(-B[-1],pp[-1].shape));ks.append(np.zeros(len(u)))
            charts.append(np.ones(len(u)));arcid.extend([2*j+1]*len(u));P0=P0+distance*T[-1]
    X=np.vstack(pp);N=np.vstack(nn);D=np.vstack(DD);m=np.array([-1,1,1])
    pos=np.vstack([X+v*D for v in (-WIDTH,0.,WIDTH)]);norm=np.tile(N,(3,1))
    full=np.vstack((pos,pos*m));norm=np.vstack((norm,norm*m))
    return dict(margin=min(A,Bt),straight=[A,Bt],closure=abs(P0[0]),return_X=full,return_N=norm,
                center=X,director=D,chart=min(np.min(c) for c in charts),k=max(np.max(g) for g in ks))

def audit(base,trial,r=1.):
    X,N=trial['return_X'],trial['return_N']
    H,Q=base[1:3];P=np.vstack((X,H));M=np.vstack((N,Q))
    tree=cKDTree(P)
    rr=[]
    for source,normal in [(X,N),(H,Q)]:
        target=tree if source is X else cKDTree(X)
        for sign in (1.,-1.):
            dist,idx=target.query(source+r*sign*normal)
            rr.append(float(dist.min()-r))
    # Every candidate must satisfy these actual finite pairs, including the hard opposite disk.
    d=0.;inside=0.
    for shift in [0.,1.]:
        U=X+shift*N;V=P+shift*M
        high=max(np.sqrt(np.max(np.sum((V[:,None,:]-part[None,:,:])**2,axis=2))) for part in np.array_split(U,max(1,len(U)//32)))
        if shift:inside=max(inside,2+high)
        else:d=high
    return dict(ordered=rr,max_chord=d,max_inward_ball_diameter=inside,
                k=trial['k'],chart=trial['chart'],closure=trial['closure'],straight=trial['straight'])

def main(out):
    out.mkdir(exist_ok=True);t0=time.perf_counter();cfg=json.loads(Path(sys.argv[1]).read_text())
    phases=cfg['phases'];base=[cached_hard(l,43,9) for l in phases];rows=[];keep=[]
    # Cheap full seed scan; keep physical residuals without promoting them to reach certificates.
    for values in cfg['shapes']:
        global_score=0.;ledger=[]
        for j,phase in enumerate(phases):
            state=construct(base[j],values,29)
            if state['margin']<0:
                ledger.append(dict(length_margin=state['margin']));global_score+=10-state['margin'];continue
            X,N=state['return_X'],state['return_N'];H,Q=base[j][1:3]
            point=cKDTree(np.vstack((X,H)));rtree=cKDTree(X)
            miss=max(0.,1-min(point.query(X+s*N)[0].min() for s in (-1,1)),
                     1-min(rtree.query(H+s*Q)[0].min() for s in (-1,1)))
            score=miss+max(0,state['k']-1)+max(0,-state['chart'])
            if j==0:
                # Exact all-pairs on a deterministic subset; finest rerank uses every retained point.
                D=np.max(np.linalg.norm(X[::8,None]-H[None,::7],axis=2))
                score+=max(0,D/10-1)
            global_score=max(global_score,score)
            ledger.append(dict(margin=state['margin'],rolling_penetration=miss,edge_k=state['k']))
        row=dict(shape=values,score=global_score,phases=ledger);rows.append(row)
        if all('margin' in x for x in ledger):keep.append(row)
    keep.sort(key=lambda v:v['score'])
    if not keep:raise ValueError('no five-phase root')
    checked=[]
    for idx,cand in enumerate(keep[:3]):
        results=[]
        for j,l in enumerate(phases):
            fine=cached_hard(l,71,17);state=construct(fine,cand['shape'],65)
            if state['margin']<0:
                results.append(dict(length_margin=state['margin']));continue
            results.append(audit(fine,state))
            if idx==0:
                np.savez_compressed(out/f'whole-return-{j}.npz',physical=state['return_X'],
                    normal=state['return_N'],center=state['center'],director=state['director'],
                    native=fine[1],native_normal=fine[2],settings=cand['shape'],lam=l)
        checked.append(dict(seed=cand['shape'],fine=results))
    report=dict(seed_count=len(rows),five_phase_roots=len(keep),phases=phases,trial=rows,checked=checked,
                actual_width=2*WIDTH,previous_sampled_native_jet_layouts_rerun=0,seconds=time.perf_counter()-t0)
    (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    print('SPATIAL_RETURN',json.dumps({'root_count':len(keep),'checked':checked,'seconds':report['seconds']}),flush=True)
if __name__=='__main__':main(Path(sys.argv[3]))

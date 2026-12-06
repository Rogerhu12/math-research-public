"""Full fixed-width closed longitude cylinder, attached along both complete negative plateau seams."""
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.spatial import cKDTree,ConvexHull,distance
import r940_evaluate_a_whole_flat_outer_annulus_and_four_planar_open_seats_on_a_finitely_bending_mixed_curvature_translation_disk as native

E=2.35
CUT=E+.07
END=E+.024
PLATEAU=.5
HALF_WIDTH=.46
L=3.10
P=np.tanh(.99*E)
GL,GW=np.polynomial.legendre.leggauss(20)

def new_transverse(y,lam):
    above=np.maximum(abs(y)-PLATEAU,0.)
    q=.012*np.sign(y)*above**3
    f=.003*above**4
    v=above[:,None]*(1+GL)/2
    by=np.sign(y)*(np.minimum(abs(y),PLATEAU)+above*(np.sqrt(1-(.012*v**3/lam)**2)@GW)/2)
    return by,f,q

def fixed_hard(lam,nn,ny):
    h=lam*P;c=np.sqrt(1-h*h)
    ax,az,*_=native.planar_generator(np.array([CUT]),E,.99,lam)
    eta=c*ax[0]+h*az[0]+L/2
    ex,ez,*_=native.planar_generator(np.array([-END]),E,.99,lam)
    start=np.array([eta-c*ex[0]-h*ez[0],-h*ex[0]+c*ez[0]])
    angle=2*np.arcsin(h)
    y=np.unique(np.r_[np.linspace(-1,1,ny),-HALF_WIDTH,0,HALF_WIDTH])
    by,f,q=new_transverse(y,lam);q=q/lam
    # Include plateau boundaries and overshoot subintervals on both signed sides.
    knots=np.unique(np.r_[np.linspace(0,1,nn),np.linspace(0,.012,9),np.linspace(.973,1,12)])
    x=-END+knots*(CUT-P*f[:,None]+END)
    a,z,ap,zp,*_=native.planar_generator(x.ravel(),E,.99,lam)
    ny=len(y);nx=len(knots);qy=np.repeat(q,nx);yaw=np.sqrt(1-qy*qy)
    zz=z+np.repeat(f,nx)/lam;ww=np.sqrt(1-(zp*qy)**2)
    n1=-zp*yaw/ww;n2=-ap*qy/ww;n3=ap*yaw/ww
    X=np.column_stack((c*a+h*zz-eta,np.repeat(by,nx),-h*a+c*zz))
    N=np.column_stack((c*n1+h*n3,n2,-h*n1+c*n3))
    m=np.array([-1,1,1]);bx=X.reshape(ny,nx,3)[:,-1,:];bn=N.reshape(ny,nx,3)[:,-1,:]
    uu=np.linspace(0,1,25)[1:-1,None,None];bridge=bx+uu*(bx*m-bx)
    return start,angle,np.vstack((X,X*m,bridge.reshape(-1,3))),np.vstack((N,N*m,np.broadcast_to(bn,bridge.shape).reshape(-1,3)))

def turn(a,b,R,n,edge):
    # A smooth ramp of actual curvature to 1/R, followed by its reversed ramp.
    def I(q):return q**4*(2.5-3*q+q*q)
    def W(t):
        lo=np.minimum(t/edge,1.);hi=np.minimum((1-t)/edge,1.)
        return np.where(t<edge,edge*I(lo),np.where(t<=1-edge,t-edge/2,1-edge-edge*I(hi)))/(1-edge)
    knots=np.unique(np.r_[np.linspace(0,edge,13),np.linspace(edge,1-edge,n),np.linspace(1-edge,1,13)])
    angle=a+(b-a)*W(knots);length=R*abs(b-a)/(1-edge)
    s=knots*length;T=np.column_stack((np.cos(angle),np.sin(angle)))
    X=cumulative_simpson(T,x=s,axis=0,initial=0)
    # Independent Gauss integral on every source subcell also fixes the endpoint.
    g=W((knots[:-1,None]+knots[1:,None]+(knots[1:]-knots[:-1])[:,None]*GL)/2)
    ang=a+(b-a)*g
    ds=(s[1:]-s[:-1])/2
    inc=np.column_stack((np.cos(ang)@GW,np.sin(ang)@GW))*ds[:,None]
    exact=np.vstack((np.zeros(2),np.cumsum(inc,axis=0)))
    return exact,angle,length,float(np.max(abs(exact-X)))

def build(base,cfg,n):
    start,phi=base[:2];H,R,pa,ba,edge=cfg;scale=phi/(2*np.arcsin(P))
    psi=pa*scale;beta=ba*scale
    turns=[turn(phi,psi,R,n,edge),turn(psi,np.pi+beta,R,n,edge)]
    if ba>0:turns.append(turn(np.pi+beta,np.pi,R,n,edge))
    total=H-sum(t[2] for t in turns);x=start[0]+sum(t[0][-1,0] for t in turns)
    A=(total*np.cos(beta)-x)/(np.cos(psi)+np.cos(beta));B=total-A
    if min(A,B)<0:return dict(straights=[A,B])
    X=start.copy();pos=[];nor=[];sections=[]
    def add(points,th,section):
        nonlocal X
        pos.append(X+points);nor.append(np.column_stack((-np.sin(th),np.cos(th))))
        sections.extend([section]*len(points));X=X+points[-1]
    for j,t in enumerate(turns):
        add(t[0],t[1],2*j)
        if j<2:
            s=[A,B][j]*np.linspace(0,1,max(10,n//2))
            add(s[:,None]*np.array([np.cos(t[1][-1]),np.sin(t[1][-1])]),np.full(len(s),t[1][-1]),2*j+1)
    xx=np.vstack(pos);nn=np.vstack(nor);m=np.array([-1.,1.])
    pos=np.vstack((xx,xx*m));nor=np.vstack((nn,nn*m))
    levels=np.linspace(-HALF_WIDTH,HALF_WIDTH,7)
    full=np.vstack([np.column_stack((pos[:,0],np.full(len(pos),v),pos[:,1])) for v in levels])
    normal=np.tile(np.column_stack((nor[:,0],np.zeros(len(pos)),nor[:,1])),(len(levels),1))
    return dict(straights=[A,B],X=full,N=normal,center=pos,close=abs(X[0]),
                quadrature=max(t[3] for t in turns),section=np.tile(sections,2*len(levels)))

def diameter(X):
    v=X[ConvexHull(X).vertices]
    return float(np.max(distance.pdist(v)))

def read(base,ans,initial):
    if 'X' not in ans:return {'straights':list(ans['straights'])}
    R,N=ans['X'],ans['N'];H,M=base[2:4]
    V=np.vstack((R,H));G=np.vstack((N,M));tree=cKDTree(V);rtree=cKDTree(R)
    vals=[];witness=[]
    for X,Q,target in [(R,N,tree),(H,M,rtree)]:
        for sign in [-1,1]:
            dd,ii=target.query(X+sign*Q);i=int(np.argmin(dd));j=int(ii[i])
            vals.append(float(dd[i]-1));witness.append([i,j])
    cp=cKDTree(V-G);dd,ii=cp.query(V+G);i=int(np.argmin(dd))
    out=dict(ordered=vals,witness=witness,opposite=float(dd[i]-2),opposed_ids=[i,int(ii[i])],
             straights=ans['straights'],close=ans['close'],quadrature=ans['quadrature'])
    if initial:
        out.update(initial_diameter=diameter(V),initial_inward_ball_union_diameter=2+diameter(V+G))
    return out

def marks(lam):
    h=lam*P;c=np.sqrt(1-h*h);a,z,*_=native.planar_generator(np.array([E,CUT]),E,.99,lam)
    eta=c*a[1]+h*z[1]+L/2
    return np.array([a[0]*h,eta-z[0]*h,a[0]*c]),float(2*(eta+c*a[0]-h*z[0]))

def main(out):
    t0=time.perf_counter();out.mkdir(exist_ok=True);cfg=json.loads(Path(sys.argv[1]).read_text())
    phases=np.unique(np.r_[np.linspace(.02,1,13),.1,.75])[::-1];base=[fixed_hard(l,53,15) for l in phases]
    trials=[]
    for shape in cfg['shapes']:
        rows=[];score=0.
        for j,bb in enumerate(base):
            ans=build(bb,shape,29);r=read(bb,ans,j==0);rows.append(r)
            if 'ordered' not in r:score=max(score,10-min(r['straights']));continue
            score=max(score,-min(r['ordered']),-r['opposite']/2)
            if j==0:score=max(score,r['initial_diameter']/10-1,r['initial_inward_ball_union_diameter']/10-1)
        trials.append(dict(shape=shape,score=score,rows=rows))
    trials.sort(key=lambda r:(r['score']>1.e-8,r['score'] if r['score']>1.e-8 else r['rows'][0]['initial_inward_ball_union_diameter']))
    best=trials[0];fine=[]
    for j,l in enumerate(phases):
        bb=fixed_hard(l,167,35);ans=build(bb,best['shape'],93);r=read(bb,ans,j==0);fine.append(r)
        if 'X' in ans:
            np.savez_compressed(out/f'full-closed-central-cylinder-{j}.npz',hard=bb[2],hard_N=bb[3],soft=ans['X'],soft_N=ans['N'],
                center=ans['center'],ordered_ids=r['witness'],opposed_ids=r['opposed_ids'],lam=l,shape=best['shape'])
    aa,ch0=marks(1.);bb,ch1=marks(.02)
    summary=dict(actual_E=E,central_width=2*HALF_WIDTH,old_parent_reused_as_new=False,phases=phases.tolist(),
                 shape=best['shape'],rank=best['score'],new_rigid_motion_marked_rms=float(np.linalg.norm(aa-bb)),
                 new_terminal_chord=ch1,initial_marked_chord=ch0,fine=fine,trials=trials,science_seconds=time.perf_counter()-t0)
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print('SHORT_CLOSED_REPORT',json.dumps({k:v for k,v in summary.items() if k not in ['trials']}),flush=True)

if __name__=='__main__':main(Path(sys.argv[3]))

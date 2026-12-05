"""Measure a relative axial rotation of two complete, individually isometric capped elbows."""
import json
import sys
from itertools import product
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree
import r938_deform_bent_spheres_with_a_fixed_polar_metric_area_and_distance_and_a_balanced_positive_gauss_measure as profiles

E = 0.0002
CAP_LENGTH, CAP_RAD, CAP_DEPTH, _, CAP_STATE = profiles.cap(1.)
Z_AXIS = np.array([0., 0., 1.])


def geometry_budget(a, R, turn, clearance, extension):
    # Fixed length of the straight middle.  Each whole end is a rounded
    # cap at a center more than a+1 away from the separating horizontal plane.
    length = R*turn/(1-E)
    extra = E*length
    h = R*(1-np.cos(turn)) + extension*np.sin(turn)
    z = a + 1 + clearance
    d = 2*(z - R*np.sin(turn) - extension*np.cos(turn))
    if d <= .02 or not 2.0 < turn < np.pi:
        raise ValueError('central cylinder length')
    cap_offset = .0018*a
    tip = a*CAP_DEPTH/CAP_RAD
    cap_lip = max(a + cap_offset, tip + cap_offset)
    # The complete circular arc of centerline is radially increasing from
    # the origin if R*sin(turn) + d*cos(turn)/2 >= 0 over the turn.
    if min(.5*d, R*np.sin(turn)+.5*d*np.cos(turn)) <= 0:
        raise ValueError('radial monotonicity on elbow')
    tipbase = np.hypot(h,z)
    endarc = np.hypot(R*(1-np.cos(turn)), .5*d+R*np.sin(turn))
    D = 2*(max(tipbase,endarc,d/2)+extra+cap_lip)
    tip_h = h+tip*np.sin(turn)
    tip_z = z+tip*np.cos(turn)
    initial_chord = 2*np.hypot(tip_h,tip_z)-2*extra
    final_chord = 2*abs(tip_z)+2*extra
    macro = (initial_chord-final_chord)/2
    # Upper/lower arms in the final pose point in the same horizontal
    # direction.  The centerline bounding rectangle also contains the connector.
    hmax = max(h,R*(1-np.cos(turn)))+extra
    zmax = max(z,d/2+R)+extra
    D1 = np.hypot(hmax,2*zmax)+2*cap_lip
    H = (initial_chord-D1)/2
    cap_extra = .004*a
    tube = min(a/(1.0001*CAP_RAD), R-a-cap_extra,
               z-extra-a-cap_extra, 1.04)
    score = min(tube/(.1*D)-1, macro/(.3*D)-1)
    return dict(parameters=[a,R,turn,clearance,extension],d=d,central=D,
                R=R,a=a,turn=turn,length=length,extension=extension,
                extra=extra,tube_budget=tube,D0_upper=D,D1_upper=D1,
                material_lower=macro,hausdorff_lower=H,score=score,
                initial_pole_lower=initial_chord,final_pole_upper=final_chord,
                cylinder_error_floor=(np.pi*a/d)/np.hypot(2,np.pi*a/d))


def prepare(p):
    leng=p['length'];q=p['turn']
    def ode(x,y):
        b=q*profiles.cdf(x,E)
        return [leng*np.sin(b),leng*np.cos(b)]
    p['end'],p['state']=profiles.integrate(ode,[0,E,1-E,1],[0.,0.])
    p['cut']=p['d']/2+leng+p['extension']
    p['poles']=p['cut']+p['a']*CAP_LENGTH/CAP_RAD


def smoother(x):
    x=np.clip(x,0,1)
    return x**3*(10+x*(-15+6*x)),30*x*x*(1-x)**2,60*x*(1-x)*(1-2*x)


def jets(p,s,u,t):
    s,u=np.broadcast_arrays(s,u);s=s.ravel();u=u.ravel()
    j=lambda a:a[:,None]
    d=p['d'];a=p['a'];R=p['R'];L=p['length'];cut=p['cut']
    m=np.abs(s);sg=np.where(s<0,-1.,1.)
    lower=s<0
    mid=m<=d/2;el=(~mid)&(m<d/2+L)
    cap=m>cut
    axis=np.where(lower,np.pi*(1-t),0.)
    ev=np.column_stack([np.cos(axis),np.sin(axis),np.zeros_like(s)])
    ey=np.column_stack([-np.sin(axis),np.cos(axis),np.zeros_like(s)])
    ez=j(sg)*Z_AXIS
    v=u-np.where(lower,np.pi,0.)
    x=np.clip((m-d/2)/L,0,1)
    beta=p['turn']*profiles.cdf(x,E)
    bp=p['turn']*profiles.density(x,E)/L
    y=np.clip(np.minimum(x,1-x)/E,0,1)
    bpp=p['turn']*np.where(x<.5,1,-1)*30*y*y*(1-y)**2/(E*(1-E)*L**2)
    bp[~el]=0.;bpp[~el]=0.
    h,z=p['state'](x).T
    z+=d/2
    ext=np.maximum(m-(d/2+L),0)
    h+=np.minimum(ext,p['extension'])*np.sin(beta)
    z+=np.minimum(ext,p['extension'])*np.cos(beta)
    rad=np.full_like(s,a);rp=np.zeros_like(s);rpp=np.zeros_like(s)
    zp=np.ones_like(s);zpp=np.zeros_like(s)
    if np.any(cap):
        q=(m[cap]-cut)*CAP_RAD/a
        V=CAP_STATE(q);gamma,_,omega=profiles.cap_data(q,1.)
        axial=V[:,2]*a/CAP_RAD
        h[cap]+=axial*np.sin(beta[cap]);z[cap]+=axial*np.cos(beta[cap])
        rad[cap]-=V[:,1]*a/CAP_RAD
        rp[cap]=-np.sin(gamma);rpp[cap]=-omega*CAP_RAD/a*np.cos(gamma)
        zp[cap]=np.cos(gamma);zpp[cap]=-omega*CAP_RAD/a*np.sin(gamma)
    T=j(np.sin(beta))*ev+j(np.cos(beta))*ez
    B=j(np.cos(beta))*ev-j(np.sin(beta))*ez
    cv=np.cos(v);sv=np.sin(v)
    U=j(cv)*B+j(sv)*ey;V=-j(sv)*B+j(cv)*ey
    h1=zp-rad*bp*cv
    X=j(h)*ev+j(z)*ez+j(rad)*U
    Xs=j(sg)*(j(h1)*T+j(rp)*U)
    Xu=j(rad)*V
    Xss=j(zpp-(2*rp*bp+rad*bpp)*cv)*T+j(h1*bp)*B+j(rpp)*U
    Xsu=j(sg)*(j(rad*bp*sv)*T+j(rp)*V)
    Xuu=-j(rad)*U
    if np.any(mid):
        m0=mid;q=(s[m0]+d/2)/d
        f,df,ddf=smoother(q);v0=u[m0]-np.pi*t*(1-f)
        v1=np.pi*t*df/d;v2=np.pi*t*ddf/d**2
        U=np.column_stack([np.cos(v0),np.sin(v0),np.zeros_like(v0)])
        V=np.column_stack([-np.sin(v0),np.cos(v0),np.zeros_like(v0)])
        X[m0]=a*U+j(s[m0])*Z_AXIS
        Xs[m0]=Z_AXIS+a*j(v1)*V;Xu[m0]=a*V
        Xss[m0]=a*(j(v2)*V-j(v1*v1)*U);Xsu[m0]=-a*j(v1)*U;Xuu[m0]=-a*U
    return X,Xs,Xu,Xss,Xsu,Xuu


def summary(p,layout):
    ns,nu,nt=layout;tor=p['poles'];d=p['d'];L=p['length']
    s=np.unique(np.r_[(np.arange(ns)+.5)*2*tor/ns-tor,0.,d/2,d/2+L,
                      d/2+np.array([.25,.5,.75])*E*L,
                      d/2+L+np.array([.1,.5,.9])*p['extension']])
    s=np.unique(np.r_[s,-s]);u=(np.arange(nu)+.031)*2*np.pi/nu
    allrows=[]
    for t in np.linspace(0,1,nt):
        X,A,B,AA,AB,BB=jets(p,s[:,None],u[None,:],t)
        dot=lambda v,w:np.sum(v*w,axis=1)
        N=np.cross(A,B);N/=np.linalg.norm(N,axis=1)[:,None]
        G=np.array([dot(A,A),dot(A,B),dot(B,B)]).T
        II=np.array([dot(AA,N),dot(AB,N),dot(BB,N)]).T
        if t==0:G0=G.copy()
        k=profiles.eigen(II,G);g=profiles.eigen(G,G0)
        tree=cKDTree(X);vals=[];rad=.1*p['D0_upper']
        for sig in [-1,1]:
            dist,ix=tree.query(X+sig*rad*N,k=2)
            ds=np.where(ix[:,0]==np.arange(len(X)),dist[:,1],dist[:,0])
            vals.append(float(rad-ds.min()))
        V=jets(p,np.array([-tor,tor]),np.zeros(2),t)[0]
        outside=np.repeat(abs(s)>d/2,nu)
        allrows.append(dict(t=t,pole_chord=np.linalg.norm(V[1]-V[0]),
              max_abs_k=max(abs(k[0]).max(),abs(k[1]).max()),
              max_relative_error=max(abs(g[0]-1).max(),abs(g[1]-1).max()),
              maximum_rigid_arm_gram_difference=np.max(abs(G[outside]-G0[outside])),
              ordered_balls=vals))
    return allrows


def main():
    cfg=json.load(open(sys.argv[1]));out=Path(sys.argv[2]);good=[]
    for args in product(*cfg['axes']):
        try:
            p=geometry_budget(*args);good.append(p)
        except ValueError:
            continue
    good.sort(key=lambda x:x['score'],reverse=True)
    choices=[]
    for p in good:
        if all(sum(a!=b for a,b in zip(p['parameters'],q['parameters']))>=2 for q in choices):
            choices.append(p.copy())
        if len(choices)==cfg['keep']:break
    worlds=[]
    for a in choices:
        p=a.copy();prepare(p);rows=summary(p,cfg['held'])
        print('ROLLING_ELBOW',json.dumps(a),json.dumps(rows),flush=True)
        worlds.append(dict(budget=a,frames=rows))
    doc=dict(screened=len(good),best=good[:10],worlds=worlds)
    (out/'summary.json').write_text(json.dumps(doc,indent=2)+'\n')
    np.savez_compressed(out/'elbow_material_worlds.npz',controls=np.array([a['parameters'] for a in choices]),
                        times=np.linspace(0,1,cfg['held'][2]))
if __name__=='__main__':
    main()

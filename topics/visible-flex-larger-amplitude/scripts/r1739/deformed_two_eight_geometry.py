"""Geometry of an even two/eight-mode sphere after an exact radial deformation."""
import numpy as np
from scipy.integrate import solve_ivp


def quantities(y, word):
    s, a, w, b, v = word
    y = np.asarray(y)
    T = np.tanh(np.sqrt(s) * y)
    h = 1 - T*T
    def bump(scale):
        z = y / scale
        E = np.exp(-z*z)
        return 1-E, 2*z*E/scale, 2*(1-2*z*z)*E/scale**2
    x, xp, xpp = bump(w)
    z, zp, zpp = bump(v)
    f, fp, fpp = a*x+b*z, a*xp+b*zp, a*xpp+b*zpp
    delta = fpp - 4*T/np.sqrt(s)*fp + fp*fp
    D = (16+12*s)/30*h + (64/60)*delta
    B = .5*h - T*T/s + (16+12*s)/120*h + delta/60
    lc = np.logaddexp(np.sqrt(s)*y, -np.sqrt(s)*y)-np.log(2)
    h2 = np.exp(f-2/s*lc)
    h2p = h2*(fp-2*T/np.sqrt(s))
    e8 = np.exp(-8/s*lc)
    pol = 1-(16/s+3)*T*T
    h8 = e8*pol
    h8p = e8*(-8/np.sqrt(s)*T*pol-2*(16/s+3)*np.sqrt(s)*T*h)
    return D,B,[(2,h2,h2p),(8,h8,h8p)]


def radial(word, n, signed=False):
    s = word[0]
    Ymax = 11+12*np.sqrt(s)
    zt = np.linspace(-1 if signed else 0,1,n)
    y = 2*np.sinh(zt*np.arcsinh(Ymax/2))
    def eq(y, X):
        H,Hp,G,Gp,I = X
        D,B,_ = quantities(y,word)
        return Hp,D*H,Gp,(D-B)*G,1/G**2
    def event(y, X):
        return min(X[0], X[2])-.12
    event.terminal = True
    event.direction = -1
    sol = solve_ivp(eq,(0,Ymax),[1.,0,1.,0,0],rtol=3e-10,atol=3e-12,
                    method='DOP853',dense_output=True,events=event)
    if not sol.success or sol.t[-1]<Ymax-.000001:
        raise ValueError('radial fundamental solution lost positivity')
    H,Hp,G,Gp,I=sol.sol(abs(y))
    for arr in (Hp,Gp,I): arr *= np.sign(y)
    if Hp[-1]<=0 or Gp[-1]/G[-1]<.8/np.sqrt(s):
        raise ValueError('wrong asymptotic order of radial fundamental solution')
    u, v = Gp/G, Hp/H
    D,B,fields = quantities(y,word)
    up, vp = D-B-u*u, D-v*v
    r = H/G
    rp = r*(v-u)
    rpp = r*((v-u)**2+vp-up)
    raw = [(r,rp,rpp,I,1/G**2,-2*u/G**2)]
    for m,h,hp in fields:
        hpp=(D-m**2*B)*h
        A=h/G
        Ap=(hp-u*h)/G
        App=(hpp-2*u*hp+(u*u-up)*h)/G
        J=H*((u-(1-1/m**2)*v)*h-hp/m**2)
        Jp=H*(u-v)*(hp-u*h)
        Jpp=H*((v*(u-v)+up-vp)*(hp-u*h)+(u-v)*(hpp-u*hp-up*h))
        raw.append((A,Ap,App,J,Jp,Jpp))
    return y,raw


def posjet(raw, nq, L, e, e8):
    q=2*np.pi*np.arange(nq)/nq
    r,rs,rss,z,zs,zss=(x[:,None] for x in raw[0])
    one=np.ones((1,nq))
    z0=np.zeros_like(r*one)
    def xyz(x,y,z):
        return np.stack([x+z0,y+z0,z+z0],axis=-1)
    X=np.stack([xyz(r,0,L*z),xyz(rs,0,L*zs),xyz(0,r,0),
                xyz(rss,0,L*zss),xyz(0,rs,0),xyz(-r,0,0)])
    Y=np.zeros_like(X)
    for m,amp,stuff in [(2,e,raw[1]),(8,e8,raw[2])]:
        a,ap,app,j,jp,jpp=(x[:,None] for x in stuff)
        j,jp,jpp=j/L,jp/L,jpp/L
        c=np.cos(m*q)
        h=np.sin(m*q)
        g=m-1/m
        Y+=amp*np.stack([xyz(a*c,-a/m*h,j*c),xyz(ap*c,-ap/m*h,jp*c),
                  xyz(-g*a*h,0,-m*j*h),xyz(app*c,-app/m*h,jpp*c),
                  xyz(-g*ap*h,0,-m*jp*h),xyz(-(m*m-1)*a*c,-g*a*h,-m*m*j*c)])
    return q,X,Y


def invariants(U):
    A,B=U[1:3]
    cr=np.cross(B,A)
    area=np.linalg.norm(cr,axis=-1)
    N=cr/area[...,None]
    d=lambda x,y: np.sum(x*y,axis=-1)
    e,f,g=d(A,A),d(A,B),d(B,B)
    l,m,n=[d(N,w) for w in U[3:]]
    H=(l*g+n*e-2*m*f)/(2*area*area)
    K=(l*n-m*m)/(area*area)
    radius=np.abs(H)+np.sqrt(np.maximum(0,H*H-K))
    return H,K,radius,N


def screen(raw,nq,L,e,e8):
    q,X,Y=posjet(raw,nq,L,e,e8)
    P,M=X+Y,X-Y
    D=float(2*np.max(np.linalg.norm(P[0],axis=-1)))
    hp,kp,cp,_=invariants(P)
    hm,km,cm,_=invariants(M)
    bad=np.minimum(kp,km)*((hp*hm)<0)
    cmax=float(max(cp.max(),cm.max()))
    gate=float(np.maximum(0,bad).max())
    # Eight labelled horizontal-axis points on two reflected latitudes.
    idx=np.arange(4)*nq//4
    def cloud(T):
        r=T[0][:,idx]
        u=np.cos(q[idx])
        v=np.sin(q[idx])
        cart=np.stack([r[:,:,0]*u-r[:,:,1]*v,r[:,:,0]*v+r[:,:,1]*u,r[:,:,2]],axis=2)
        both=np.concatenate([cart,cart*np.array([1,1,-1])],axis=1)
        return both-both.mean(axis=1,keepdims=True)
    A,B=cloud(P),cloud(M)
    cov=np.matmul(A.transpose(0,2,1),B)/8
    sv=np.linalg.svd(cov,compute_uv=False).sum(axis=-1)
    m=np.sqrt(np.maximum(0,((A*A+B*B).sum(axis=-1)).mean(axis=1)-2*sv))
    return dict(D=D,displacement=float(m.max()),ratio=float(m.max()/D),
                curvature_D=cmax*D,opposite_K=gate,
                K_agreement=float(np.max(abs(kp-km))))

import json
import os
from pathlib import Path
from scipy.stats import qmc


def main():
    name=os.environ['JACOBI_SHAPE']
    s={'narrow':.12,'middle':.32,'wide':.66}[name]
    pts=qmc.Sobol(4,scramble=False).random_base2(m=6)
    settings=[[s,0.,.75,0.,2.5]]
    for point in pts:
        a,w,b,v=point
        settings.append([s, -.75+1.45*a, .42+.83*w, -.65+1.45*b, 1.26+1.82*v])
    trials=[]
    rejects=[]
    for j,word in enumerate(settings):
        try:
            y,raw=radial(word,65)
        except ValueError as exc:
            rejects.append([j,str(exc)])
            continue
        for L in [.48,.61,.78,.98,1.25,1.55]:
            for e in [.281,.305,.323,.330]:
                vals=screen(raw,40,L,e,.000035)
                vals.update(index=j,word=word,L=L,e=e,e8=.000035)
                if not all(np.isfinite(vals[k]) for k in ['D','ratio','curvature_D','opposite_K']):
                    raise FloatingPointError(str(vals))
                vals['score']=(1e2*min(1,vals['opposite_K'])+
                    max(0,.2-vals['ratio'])*40+max(0,vals['curvature_D']/10-1)+
                    .009*vals['curvature_D']/10-.002*vals['ratio'])
                trials.append(vals)
    best=sorted(trials,key=lambda x:x['score'])[:12]
    refined=[]
    for rec in best:
        y,raw=radial(rec['word'],195)
        high=screen(raw,160,rec['L'],rec['e'],rec['e8'])
        refined.append(dict(base=rec,fine=high))
    print('CANDIDATES', json.dumps(refined,allow_nan=False),flush=True)
    output=dict(name=name,settings=settings,rejected=rejects,trials=trials,refined=refined)
    Path('jacobi_shape.json').write_text(json.dumps(output,allow_nan=False)+'\n')
    print('RETURN',len(trials),'rejected',len(rejects),'sampled eligible',
          sum(r['opposite_K']<=1e-6 and r['ratio']>=.2 and r['curvature_D']<=10
              for r in trials),flush=True)

if __name__=='__main__':
    main()

"""Full Cartesian corrections of a regular finite twist of the matched sphere.

All eight terminal positions are fixed. The meridional coordinate is proper
distance on the same numerical representative of the certified two-drop
reference. Each correction lives on the entire sphere, including its poles.
"""
import json
from pathlib import Path
import numpy as np
from hard_chord_full_movie import reference
from full_opposite_ring_movie import make, CENTER, RING, PHI

OUT = Path("regular_twist_native")
OUT.mkdir(exist_ok=True)


def model(per, angular, radial, highest):
    m = make(per, angular, radial, highest)
    h = reference(*CENTER, per, True)
    S = m["S"]
    ring = h[0, np.argmin(np.abs(h[1] - RING))]
    assert np.min(np.abs(h[1] - RING)) < 2e-12
    s = np.r_[h[0, 1:], 2*S - h[0, -2:0:-1]]
    s = np.r_[np.repeat(s, angular), 0., 2*S]
    freq = np.pi / (2*S)
    scale = PHI / np.cos(freq*ring)
    m["angle"] = scale*np.cos(freq*s)
    m["angle_s"] = -scale*freq*np.sin(freq*s)
    m["angle_ss"] = -scale*freq**2*np.cos(freq*s)
    return m


def seed(m, t):
    X0, U0, V0, A0, M0, B0 = m["base"]
    angle = t*m["angle"]
    cs, sn = np.cos(angle), np.sin(angle)
    def rot(a):
        b = a.copy()
        b[:, 0] = cs*a[:, 0] - sn*a[:, 1]
        b[:, 1] = sn*a[:, 0] + cs*a[:, 1]
        return b
    r = m["radius"][:, None]
    w = t*m["angle_s"][:, None]
    w2 = t*m["angle_ss"][:, None]
    X, U, V, A, M, B = [rot(v) for v in m["base"]]
    # In (s,q), U is X_s, V is X_q/r, and M,B are unscaled X_sq,X_qq.
    # At the poles the two Cartesian chart columns rotate horizontally;
    # both vertical Hessians keep their original values as eta_s vanishes.
    A[:-2] += (2*w*M + w*w*B + r*w2*V)[:-2]
    M[:-2] += (w*B)[:-2]
    U[:-2] += (w*r*V)[:-2]
    return np.array([X, U, V, A, M, B])


def geometric_state(field, m):
    X, U, V, A, M, B = field
    r = m["radius"]
    cross = np.cross(V, U)*m["orient"][:, None]
    area = np.linalg.norm(cross, axis=1)
    n = cross/np.maximum(area, 1e-25)[:, None]
    dot = lambda v, w: np.einsum("ij,ij->i", v, w)
    E, F, G = dot(U,U), dot(U,V), dot(V,V)
    L, N12, N22 = dot(n,A), dot(n,M)/r, dot(n,B)/r**2
    A2 = np.maximum(area, 1e-25)**2
    H = (G*L-2*F*N12+E*N22)/(2*A2)
    K = (L*N22-N12**2)/A2
    curvature = np.abs(H)+np.sqrt(np.maximum(0., H**2-K))
    support = dot(n,X)
    gram = .5*np.abs(E+G-2)+np.hypot(.5*(E-G),F)
    return n, area, E, F, G, support, curvature, gram


def local_terms(field, m, need):
    X,U,V,A,M,B = field
    n,area,E,F,G,support,curvature,gram = geometric_state(field,m)
    Xc,Uc,Vc,Ac,Mc,Bc = m["cols"]
    r = m["radius"]
    proj = lambda z, c: np.einsum("ij,ijd->id",z,c,optimize=False)
    rows = []
    def append(z, jac=None):
        rows.append((z, jac))
    if need:
        dE,dG = 2*proj(U,Uc), 2*proj(V,Vc)
        dF = proj(U,Vc)+proj(V,Uc)
    else:
        dE=dG=dF=None
    append(E-1.,dE)
    append(np.sqrt(2.)*F,np.sqrt(2.)*dF if need else None)
    append(G-1.,dG)
    fac=.4
    append(fac*np.log(np.maximum(area,1e-15)),
           fac*(G[:,None]*dE+E[:,None]*dG-2*F[:,None]*dF)/
           (2*np.maximum(area,1e-15)[:,None]**2) if need else None)

    def normal_derivative(W,idx):
        nw=n[idx]
        wp=W-nw*np.einsum("ij,ij->i",nw,W)[:,None]
        return (proj(np.cross(U[idx],wp),Vc[idx])+proj(np.cross(wp,V[idx]),Uc[idx]))*(
            m["orient"][idx]/np.maximum(area[idx],1e-25))[:,None]

    active=support<1.55
    if active.any():
        iq=np.flatnonzero(active)
        ds=proj(n[iq],Xc[iq])+normal_derivative(X[iq],iq) if need else None
        append(1.2*(support[iq]-1.55),1.2*ds if need else None)
    # Use sampled normal curvatures in eight tangent directions as smooth
    # penalty rows. The acceptance guard and independent audit compute the
    # full spectral curvature, including directions between these eight.
    for beta in np.pi*np.arange(8)/8:
        c=np.cos(beta);s=np.sin(beta)
        W=c*c*A+(2*c*s/r)[:,None]*M+(s*s/r**2)[:,None]*B
        ii=np.einsum("ij,ij->i",W,n)
        first=c*c*E+2*s*c*F+s*s*G
        raw=np.abs(ii)-.78*first
        iq=np.flatnonzero(raw>0)
        if len(iq):
            J=None
            if need:
                di=(normal_derivative(W[iq],iq)+c*c*proj(n[iq],Ac[iq])
                    +(2*c*s/r[iq])[:,None]*proj(n[iq],Mc[iq])
                    +(s*s/r[iq]**2)[:,None]*proj(n[iq],Bc[iq]))
                J=1.6*(np.sign(ii[iq])[:,None]*di
                       -.78*(c*c*dE[iq]+2*s*c*dF[iq]+s*s*dG[iq]))
            append(1.6*raw[iq],J)
    return (np.concatenate([u for u,_ in rows]),
            np.vstack([j for _,j in rows]) if need else None,
            [area.min(),support.min(),curvature.max(),gram.max()])


def objective(control, m, T, need):
    d=m["cols"].shape[-1];nd=d*T
    v=np.vstack([np.zeros(d),control.reshape(T,d)])
    H=np.zeros((nd,nd)) if need else None
    grad=np.zeros(nd) if need else None
    value=0.
    gate=np.array([1e100,1e100,0.,0.])
    npoint=len(m["radius"])
    for b in range(T):
        for w in (.5,1.):
            t=(b+w)/T
            a=(1-w)*v[b]+w*v[b+1]
            field=seed(m,t)+m["cols"]@a
            y,J,c=local_terms(field,m,need)
            gate[:2]=np.minimum(gate[:2],c[:2]);gate[2:]=np.maximum(gate[2:],c[2:])
            value+=y@y/npoint
            if need:
                K=J.T@J/npoint; g=J.T@y/npoint
                blocks=[(b,w)]+([(b-1,1-w)] if b and w<1 else [])
                for k,u in blocks:
                    sl=slice(k*d,(k+1)*d)
                    grad[sl]+=u*g
                    for ell,vv in blocks:
                        H[sl,ell*d:(ell+1)*d]+=u*vv*K
    reg=np.tile([.001*(1.5+j*j+i*i) for _,j,i,_,_ in m["labels"]],T)
    value+=np.sum((reg*control)**2)
    if need:
        H.flat[::nd+1]+=reg**2
        grad+=reg**2*control
    return value,H,grad,gate


def audit(control,m,T,nt):
    d=m["cols"].shape[-1]
    v=np.vstack([np.zeros(d),control.reshape(T,d)])
    stats=np.array([1e100,1e100,0.,0.])
    maxrows=np.zeros(3)
    worst=None
    for t in np.linspace(0.,1.,nt):
        b=min(int(t*T),T-1); w=t*T-b
        field=seed(m,t)+m["cols"]@((1-w)*v[b]+w*v[b+1])
        _,area,E,F,G,supp,C,gram=geometric_state(field,m)
        maxrows=np.maximum(maxrows,[np.max(np.abs(E-1)),np.max(np.abs(F)),np.max(np.abs(G-1))])
        j=int(np.argmax(gram))
        if gram[j]>=stats[3]:
            worst=[float(t),j]
        stats[:2]=np.minimum(stats[:2],[area.min(),supp.min()])
        stats[2:]=np.maximum(stats[2:],[C.max(),gram[j]])
    return dict(minArea=stats[0],support=stats[1],curvature=stats[2],
                G=stats[3],entry=maxrows.tolist(),worst=worst,
                markCorrection=float(np.max(np.abs(m["A"]@v[-1]))),
                guaranteedMarkRatio=float(2*RING*np.sin(PHI/2)/12.1))


def run(T,per,Q,n,modes,steps):
    m=model(per,Q,n,modes)
    C=m["A"];d=C.shape[1];nd=T*d
    exact=np.pad(C,((0,0),(nd-d,0)))
    lift=C.T@np.linalg.inv(C@C.T)
    control=np.zeros(nd)
    trust=.01
    hist=[]
    for it in range(steps):
        old,H,g,_=objective(control,m,T,True)
        H.flat[::nd+1]+=trust
        sol=np.linalg.solve(H,np.c_[-g,exact.T])
        step=sol[:,0]-sol[:,1:]@np.linalg.solve(exact@sol[:,1:],exact@sol[:,0])
        used=0.
        for w in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
            trial=control+w*step
            trial[-d:]-=lift@(C@trial[-d:])
            val,_,_,gate=objective(trial,m,T,False)
            if val<old and gate[0]>.42 and gate[1]>1.18 and gate[2]<.93:
                used=w;control=trial;break
        trust=min(100.,trust*3.) if not used else max(.0001,trust*.72)
        hist.append([it,old,used,trust])
    fine=model(per*2+10,Q*2,n,modes)
    out=dict(T=T,degree=n,modes=modes,unknowns=nd,train=[per,Q],
             fine=[per*2+10,Q*2,8*T+1],steps=steps,accepted=sum(row[2]>0 for row in hist),
             start=audit(np.zeros(nd),fine,T,8*T+1),end=audit(control,fine,T,8*T+1))
    np.save(OUT/f"coeff_{T}_{modes}.npy",control)
    (OUT/f"history_{T}_{modes}.json").write_text(json.dumps(hist))
    return out


if __name__=="__main__":
    ans=[]
    for budget in ((3,6,16,3,3,20),(5,8,20,4,5,28)):
        row=run(*budget);ans.append(row)
        print("REGULAR-TWIST",json.dumps(row),flush=True)
        (OUT/"mathematics.json").write_text(json.dumps(ans,indent=2))

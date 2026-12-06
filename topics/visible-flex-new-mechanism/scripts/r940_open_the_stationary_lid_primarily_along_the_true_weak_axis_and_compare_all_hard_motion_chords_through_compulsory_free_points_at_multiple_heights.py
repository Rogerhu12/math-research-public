"""True elliptical apertures, their convex rolled lower bodies, and the compulsory neck-point screen."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import differential_evolution
import evaluate as old
from lid import GSPAN
G,T,E,SM=old.G,old.T,old.E,old.SM

def samples(X,N,cut):
    nr,nu=X.shape[:2]
    ii=np.unique(np.r_[np.linspace(0,nr-1,15).astype(int),nr-1])
    jj=np.arange(0,nu,max(1,nu//48))
    times=np.unique(np.r_[np.arange(0,nu//4+1,max(1,nu//48)),nu//4])
    W=X[ii][:,jj].reshape(-1,3);M=N[ii][:,jj].reshape(-1,3)
    phases=[]
    for j in times:
        u=2*np.pi*j/nu
        Z=X[ii][:,(jj+j)%nu].reshape(-1,3).copy()
        xx,yy=Z[:,0].copy(),Z[:,1].copy()
        Z[:,0]=np.cos(u)*xx+np.sin(u)*yy;Z[:,1]=-np.sin(u)*xx+np.cos(u)*yy
        phases.append(Z)
    bounds=[float(np.max(cut[:nr]))]
    return W,M,np.array(phases),bounds[0]
def geometry(X,N,raw,Nraw,B,ax,ay,c,Ls,Hs):
    angles=2*np.pi*np.arange(128)/128
    light=angles[::2];n=np.c_[np.cos(light),np.sin(light)]
    support=np.hypot(ax*n[:,0],ay*n[:,1])+.004+SM+np.maximum(0,-c*n[:,1])
    lower_D=2*(ay+.004+SM)+c+2*(G+2*T)+E
    hx,hy=raw[:,2];bx,by=raw[:,0:2].max(axis=1)
    # Axis two is +y, and both heights are relative to the fixed pole height.
    assert hx>hy and min(bx,by)>0
    ell=ax+.004
    outputs=[]
    changes=[]
    for L in Ls:
        A=L*X
        pos=[A+t*N for t in (-1,0,1)]
        inside=pos[0]
        farxy=np.max(inside[:,:2]@n.T+support,axis=1)/np.cos(np.pi/64)
        farxy+=G-1+T
        z=inside[:,2,None]+Hs
        cap_d=(np.hypot(farxy[:,None],np.maximum(abs(z+1),abs(z+2*(G+T)+E-1))).max(axis=0)+2)
        up_d=2+2*np.max(np.hypot(old.nr(inside[:,:2]),inside[:,2]-.5*(inside[:,2].max()+inside[:,2].min())))
        D=np.maximum(np.maximum(cap_d,up_d),lower_D)
        least=np.full(len(Hs),np.inf)
        for i,j,m in old.pairs:
            V=pos[i+1];zz=V[:,2,None]+Hs
            rd=np.maximum(0,ax-old.nr(V[:,:2]))
            top=np.hypot(rd[:,None],np.maximum(0,zz-j))
            bottom=zz+2*G+E+j
            least=np.minimum(least,np.minimum(top,bottom).min(axis=0)-m)
        delta=L*(hx-hy);br=L*min(bx,by);cd=(delta**2-br**2)/(delta**2+br**2)
        def other(t):
            return .5*((Hs+GSPAN)*(1-t)+L*(hx-t*hy)+(ell+GSPAN)*np.sqrt(max(0.,1-t*t)))
        marked=np.minimum(delta,np.minimum(other(-1),other(cd)))
        d0=np.hypot(L*bx+ell,Hs+L*hx+2*GSPAN+E)
        nx=Nraw[0,0];nz=Nraw[0,2]+1
        dot=(L*bx+ell)*nx+(Hs+L*hx+2*GSPAN+E)*nz
        required=d0*d0/(np.sqrt(dot*dot+(64-nx*nx-nz*nz)*d0*d0)+dot)
        screen=np.minimum.reduce([least,10-D,marked-3,np.full(len(D),1-B/L)])
        for j in range(len(Hs)):
            outputs.append([float(v) for v in (L,Hs[j],ax,ay,c,screen[j],least[j],D[j],marked[j],required[j],1-B/L)])
    returns=np.array(outputs)
    return returns
def compare(row,phases,P0):
    L,H,ax,ay,c,score,hard_gap,D,marked,r0,curv=row
    d=np.floor(1000*r0)/1000-.002
    u=np.arange(96)*2*np.pi/96
    shape=np.stack([ax*np.cos(u),ay*np.sin(u)],axis=1)
    Q=np.concatenate([np.c_[shape,np.full(len(u),z)] for z in (0.,-2*GSPAN-E)])
    Q=np.r_[Q,np.array([[0.,0.,-2*GSPAN-E]])]
    P=L*P0+np.array([0,0,H])
    mm=np.zeros((len(P),len(Q)))
    for f in phases:
        X=L*f+np.array([0,0,H])
        mm=np.maximum(mm,np.sum((X[:,None]-Q[None,:])**2,axis=2))
    def test(z,v,rho):
        Y=np.r_[rho*v,z];dp=old.nr(P-Y);dq=old.nr(Q-Y)
        pi=np.flatnonzero(dp<2*d);qi=np.flatnonzero(dq<2*d)
        if not len(pi) or not len(qi):return -1.,None
        U=2*d*(np.arcsin(dp[pi,None]/(2*d))+np.arcsin(dq[qi][None,:]/(2*d)))
        R=mm[np.ix_(pi,qi)]
        error=(R-U**2)/(R+U**2)
        i,j=np.unravel_index(np.argmax(error),error.shape)
        return float(error[i,j]),[int(pi[i]),int(qi[j]),float(R[i,j]**.5),float(U[i,j])]
    gates=[]
    for theta in (0,20,40,55,65,75,82,90):
        a=np.deg2rad(theta);v=np.array([np.cos(a),np.sin(a)])
        rad=1/np.hypot(v[0]/ax,v[1]/ay);side=np.hypot(v[1]*ax,v[0]*ay)
        for z in d*np.array([.30,.50,.65,.80,1.,1.20,1.40,1.55,1.70]):
            t=z-d
            w=side-np.sqrt(4*d*d-t*t)
            if not (0<=w<d):continue
            low=np.sqrt(d*d-w*w);high=rad-np.sqrt(d*d-t*t)
            if high<low:continue
            rr=np.linspace(low,high,17)
            results=[test(z,v,r) for r in rr]
            price=min(r[0] for r in results)
            gate=dict(theta=theta,z=z,lo=low,hi=high,score=price,
                      price_at_each_radius=[p[0] for p in results],witnesses=[p[1] for p in results])
            gates.append(gate)
    gates.sort(key=lambda g:-g['score'])
    return gates
def run(src,k,out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    with np.load(src) as data:
        j=int(data['selected_circles'][k+2]);X=data['six'][:j+1,0].copy();N=data['frame'][:j+1,...,2].copy()
        X[...,2]*=-1;N[...,:2]*=-1
        W,M,phases,B=samples(X,N,data['curvature_bound'])
    raw=X[-1,[0,X.shape[1]//4]];Nraw=N[-1,[0,X.shape[1]//4]]
    Ls=np.linspace(B+.002,2.63,33);Hs=np.linspace(4.05,5.22,79)
    rows=[]
    for ax in (2.006,2.055,2.11,2.18):
        for ay in (2.56,2.70,2.82,2.96,3.12,3.30,3.52,3.72):
            for c in (.0,.16):
                tab=geometry(W,M,raw,Nraw,B,ax,ay,c,Ls,Hs)
                best=tab[np.argmax(tab[:,5])]
                # Keep the highest weak initial point as a second genuine candidate when the hard gates allow it.
                good=tab[tab[:,5]>.002]
                choices=[best]
                if len(good):
                    high=good[np.argmax(good[:,1]+good[:,0]*raw[1,2])]
                    if not np.array_equal(high,best):choices.append(high)
                for row in choices:rows.append(row)
    arr=np.array(rows);np.savez_compressed(out/'elliptical-geometry-candidates.npz',rows=arr,raw=raw,Nraw=Nraw)
    # First try one leading physical aperture from every major-axis group, with independent high-weak selection.
    selected=[]
    for ay in np.unique(arr[:,3]):
        group=arr[arr[:,3]==ay]
        for merit in (group[:,5],np.where(group[:,5]>0.,group[:,1]+group[:,0]*raw[1,2],-100.)):
            j=np.argmax(merit)
            if merit[j]>-99 and not any(np.array_equal(group[j],r) for r in selected):selected.append(group[j])
    actual=[]
    for row in selected:
        gates=compare(row,phases,W)
        actual.append(dict(row=row.tolist(),leading_gate=gates[0] if gates else None,all_gates=gates))
    (out/'ellipse-aperture-height-windows.json').write_text(json.dumps(actual,separators=(',',':')))
    print('TRUE_WEAK_AXIS_ELLIPTICAL_OPENINGS',k,json.dumps([(a['row'],None if a['leading_gate'] is None else [a['leading_gate'][v] for v in ('theta','z','lo','hi','score')]) for a in actual],separators=(',',':')),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),int(sys.argv[2]),sys.argv[3])

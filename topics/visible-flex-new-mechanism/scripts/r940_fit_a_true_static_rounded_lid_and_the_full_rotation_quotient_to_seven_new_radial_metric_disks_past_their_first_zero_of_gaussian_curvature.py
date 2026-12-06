"""Recover seven new actual disks, fit a stationary lid, and price every full-rotation quotient."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import differential_evolution
R=1.;G=1.002;TAU=.0003;SIDE=.001;C=.035;SM=.0001
# Integrate the first true C2 roll ramp; the last ramp reflects it in pi/4.
from scipy.integrate import quad
ramp=lambda t:TAU/G*(t**3-t**4/2)
g0=TAU*(quad(lambda t:np.cos(ramp(t)),0,1)[0]+quad(lambda t:np.sin(ramp(t)),0,1)[0])
GSPAN=g0+G*(np.cos(TAU/(2*G))-np.sin(TAU/(2*G)))
PAIRS=((-1,0,1),(1,0,1),(0,-1,1),(0,1,1),(-1,1,2),(1,-1,2))
def norm(v):return np.linalg.norm(v,axis=-1)
def lid_outline(rh,z,a,ell,t):
    # Ideal half circle, top annulus and bottom disk. The rounded finite ramp, thin side
    # and eccentric support move these by at most C+SM+2*TAU+SIDE in Hausdorff distance.
    g=G
    top=np.hypot(np.maximum(0,np.maximum(a-rh,rh-ell)),z-t)
    bottom=np.hypot(np.maximum(0,rh-ell),z+2*g+t)
    dz=z+g;h=rh-ell
    circ=np.where(h>=0,abs(np.hypot(h,dz)-(G+t)),np.hypot(h,abs(dz)-(G+t)))
    return np.minimum(top,np.minimum(bottom,circ))-(C+SM+2*TAU+SIDE)
def metrics(v,W,N,point,rays,curv):
    l,a,H=v;ell=a+.004
    X=W*l;X[:,2]+=H
    rho=[];height=[]
    for s in (-1,0,1):
        Z=X+s*N
        rho.append(norm(Z[:,:2]));height.append(Z[:,2])
    cross=[float(lid_outline(rho[s+1],height[s+1],a,ell,t).min())-k for s,t,k in PAIRS]
    rr=rho[0];zz=height[0]
    L=ell+C+SM+G-1+TAU
    ZL=-2*(G+TAU)-SIDE+1;ZH=-1.
    # Disk own diameter by two rigorous forms on supplied samples, width of a centered sphere
    # and enclosure of the inner centers in a finite cylinder.
    zmid=(zz.min()+zz.max())/2
    upD=min(2*np.hypot(rr,zz-zmid).max(),np.hypot(2*rr.max(),np.ptp(zz)))+2
    capD=np.hypot(rr+L,np.maximum(abs(zz-ZL),abs(zz-ZH))).max()+2
    lowerD=np.hypot(2*(ell+SM+G-1+TAU)+C,ZH-ZL)+2
    D=float(max(upD,capD,lowerD))
    pos=point*l
    # Axial marks come in +/- pairs at equal height and exchange vertical coordinates.
    hi,lo=pos[np.argmax(pos[:,2])],pos[np.argmin(pos[:,2])]
    h1,h2=hi[2],lo[2];M=float(h1-h2)
    rr=min(norm(hi[:2]),norm(lo[:2]));ss=(M*M-rr*rr)/(M*M+rr*rr)
    # Below the axial cone threshold the independent fixed rim supplies both vertical supports.
    def low(c):return (H+GSPAN)*(1-c)+h1-c*h2+(ell+GSPAN)*np.sqrt(max(0,1-c*c))
    half=float(min(M,.5*low(-1.),.5*low(ss)))
    # One real pair of distinct inward balls yields a necessary radius for every eventual completion.
    P=X[rays];n=N[rays]
    dirs=np.arange(24)*np.pi/12
    bot=np.stack([ell*np.cos(dirs),ell*np.sin(dirs),np.full_like(dirs,-2*GSPAN-SIDE)],axis=-1)
    d=P[:,None,:]-bot[None,:,:];nn=n.copy();nn[:,2]+=1
    bb=np.sum(d*nn[:,None,:],axis=-1);dd=np.sum(d*d,axis=-1)
    r0=float(np.max(dd/(np.sqrt(bb*bb+(64-np.sum(nn*nn,axis=1))[:,None]*dd)+bb)))
    sur=[min(cross),10-D,half-.3*D,1-curv/l]
    return dict(gate=float(min(sur)),cross=cross,upper_D=upD,cross_D=capD,lower_D=lowerD,
        D=D,upper_shift_height=M,full_O3_lower=half,marked_surplus=half-.3*D,curvature_margin=1-curv/l,
        necessary_radius=r0,static_a=a,height=H,scale=l,upper_points=pos.tolist())
def checksphere(w,normals,a,H,l,require):
    # All lower physical labels include the real stationary opening and flat bottom circles.
    # Eccentric outer arcs are not used for a path witness until explicitly evaluated.
    u=np.arange(48)*2*np.pi/48
    Y=np.concatenate([np.c_[rad*np.cos(u),rad*np.sin(u),np.full(len(u),z)] for rad,z in
                      [(a,0.),(a+.003,0.),(0.,-2*GSPAN-SIDE),(.5*a,-2*GSPAN-SIDE),(a,-2*GSPAN-SIDE)]])
    nu=w.shape[1];angles=np.arange(0,nu//4+1,max(1,nu//32))
    minimum=np.full((w.shape[0]*24,len(Y)),np.inf);maximum=np.zeros_like(minimum)
    base=np.arange(24)*nu//24
    for k in angles:
        t=2*np.pi*k/nu;cs=np.cos(t);ss=np.sin(t)
        z=w[:,(base+k)%nu]*l
        x,y=z[...,0].copy(),z[...,1].copy()
        z[...,0]=cs*x+ss*y;z[...,1]=-ss*x+cs*y;z[...,2]+=H
        d=norm(z.reshape(-1,1,3)-Y[None,:,:])
        minimum=np.minimum(minimum,d);maximum=np.maximum(maximum,d)
    def check(r):
        near=(minimum>0)&(minimum<2*r)
        price=2*r*np.arcsin(np.minimum(1.,minimum/(2*r)))*1.000002
        return dict(count=int(near.sum()),largest=float((maximum-price)[near].max()) if near.any() else None)
    return dict(unit=check(1.),necessary=check(require),tested_label_pairs=int(minimum.size))
def work(src,code,out):
    with np.load(src) as f:
        Z=f['six'][:,0];K=f['K'];N=f['frame'][...,2];B=f['curvature_bound'];cut=f['selected_circles'];s=f['s']
    results=[]
    for cutid in (2,3):
        ix=int(cut[cutid]);curv=float(B[:ix+1].max())
        ii=np.unique(np.r_[np.linspace(0,ix,16).astype(int),ix]);jj=np.arange(0,Z.shape[1],6)
        for sign in (1,-1):
            X=Z[:ix+1].copy();N0=N[:ix+1].copy()
            X[...,2]*=sign;N0[...,:2]*=sign
            W=X[ii][:,jj].reshape(-1,3);NN=N0[ii][:,jj].reshape(-1,3)
            pts=X[-1,[0,X.shape[1]//4]].copy();rays=np.array([len(W)-len(jj),len(W)-len(jj)+len(jj)//4])
            def evaluate(v):return metrics(v,W,NN,pts,rays,curv)
            def fun(v):return -evaluate(v)['gate']
            sol=differential_evolution(fun,[(1.001*curv,1.36*curv),(2.006,3.80),(1.5,5.75)],popsize=8,maxiter=38,
                                       seed=921+cutid+2*sign,tol=.002,polish=False,workers=1)
            fullW=X.reshape(-1,3);fullN=N0.reshape(-1,3);rays=np.arange(len(fullW)-X.shape[1],len(fullW),X.shape[1]//4)
            rec=metrics(sol.x,fullW,fullN,pts,rays,curv)
            rec.update(code=code,sign=sign,cut_index=cutid,cut_s=float(s[ix]),Kout=float(K[ix]),working=float(-sol.fun),
                cross_phase_short_chords=checksphere(X[ii],N0[ii],sol.x[1],sol.x[2],sol.x[0],rec['necessary_radius']))
            results.append(rec)
            print('NEW_RADIAL_DISK_LID_WINDOW',json.dumps(rec,separators=(',',':')),flush=True)
    out.mkdir(parents=True,exist_ok=True);(out/'static-lid-windows.json').write_text(json.dumps(results,separators=(',',':')))
if __name__=='__main__':work(Path(sys.argv[1]),sys.argv[2],Path(sys.argv[3]))

"""Physical Cauchy evolution across a prescribed positive-to-negative curvature sleeve on an exact moving disk."""
from pathlib import Path
import sys,json
import numpy as np
from chart import J,cs,sn,rt,arrays
from scipy.integrate import simpson
out=Path('sleeves');out.mkdir(exist_ok=True)
Q=.054;TOL=.465;WIDTH=.006
def hard(t,r,u):
    lam=6-17*t/3;c=lam+1/lam
    x=r*cs(u);y=r*sn(u);z=lam*x*x+y*y/lam;d=1-c*z;w=rt(d);e=1-r*r
    F=[32*x*(1-r*r/3-2*z*lam/3),32*y*(1-r*r/3-2*z/(3*lam)),-64*z*(1+w+d)/(3*(1+w))]
    N=[2*w*lam*x/e,2*w*y/(lam*e),2*d/e-1]
    return F,N
def hard_frame(t,r,ang):
    u=J(ang,u=np.ones_like(ang));rr=J(r,x=1);F,N=hard(t,rr,u);W=arrays(F,ang.shape);outn=arrays(N,ang.shape)[...,0,:]
    P=32*r*(1-r*r);v=32*(1-r*r);E=W[...,2,:]/P;V=W[...,1,:]/v;N=-outn
    m=np.sum(W[...,4,:]*N,axis=-1)/(v*P)
    k=np.sum(W[...,5,:]*N,axis=-1)/(P*P)
    nn=np.sum(W[...,3,:]*N,axis=-1)/(v*v)
    return W,E,V,N,k,m,nn
def initial(t,ang):
    W,E,V,N,k,m,n=hard_frame(t,Q,ang);sh=(len(ang),)
    P=np.full(sh,32*Q*(1-Q*Q));p=np.full(sh,(1-3*Q*Q)/(1-Q*Q))
    return np.c_[P,p,k,m,W[...,0,:],E,V,N]
def functionK(s,ang,mode):
    d={'radial':.05,'axes':.025+.06*np.cos(2*ang)**2,'focused':.02+.10*np.cos(2*ang)**4}[mode]
    z=np.clip(s/WIDTH,0.,1.);a=z*z*(3-2*z)
    return (1-a)/(256*(1-Q*Q)**4)-a*d*d
def ds(Z,m=1):
    k=1j*np.arange(1+len(Z)//2);k[-1]=0 if m%2 else k[-1]
    return np.fft.irfft((k**m).reshape((-1,)+(1,)*(Z.ndim-1))*np.fft.rfft(Z,axis=0),n=len(Z),axis=0)
def rhs(s,Z,ang,mode):
    P,p,k,m=Z[:,:4].T;F,E,V,N=np.split(Z[:,4:],4,axis=1);K=functionK(s,ang,mode)
    n=(K+m*m)/k;beta=p/P
    km=np.c_[ds(m)/P+beta*(n-k),ds(n)/P-2*beta*m]
    return np.c_[p,-K*P,km,V,m[:,None]*N,n[:,None]*N,-m[:,None]*E-n[:,None]*V]
def measure(s,Z,ang,mode):
    P,p,k,m=Z[:,:4].T;F,E,V,N=np.split(Z[:,4:],4,axis=1);K=functionK(s,ang,mode);n=(K+m*m)/k
    Fu=ds(F);Fsu=ds(V);Fuu=ds(F,2);Fss=n[:,None]*N
    six=np.stack((F,V,Fu,Fss,Fsu,Fuu),axis=1);T=np.stack((V,Fu/P[:,None]),axis=1);G=T@T.swapaxes(-1,-2)
    nor=np.cross(Fu,V);nor/=np.linalg.norm(nor,axis=1)[:,None]
    b=np.c_[np.sum(Fss*nor,axis=1),np.sum(Fsu*nor,axis=1)/P,np.sum(Fuu*nor,axis=1)/P**2]
    B=np.stack([b[:,:2],b[:,1:]],axis=1)
    curv=np.linalg.eigvals(np.linalg.solve(G,B)).real
    return six,-nor,B,dict(g=float(np.max(np.abs(np.linalg.eigvalsh(G)-1))),
        frame=float(np.max(np.abs(Fu-P[:,None]*E))),normal_error=float(np.max(np.abs(nor-N))),
        actual_kmax=float(np.max(np.abs(curv))),max_abs_K_error=float(np.max(np.abs(np.linalg.det(B)/np.linalg.det(G)-K))),
        min_k=float(k.min()),min_outward_Nz=float((-nor[:,2]).min()),minimum_circumference=float(P.min()),K=[float(np.min(K)),float(np.max(K))])
targets=np.r_[0,.0015,.003,.0045,.006,.01,.02,.03,.04,np.arange(.05,.951,.01)]
def flow(t,mode,n):
    ang=np.arange(n)*2*np.pi/n;Z=initial(t,ang);memo=[];world=[];normal=[];form=[];dens=[];physics=[];s=0.
    for goal in targets:
        while s<goal-2e-14:
            P,p,k,m=Z[:,:4].T;K=functionK(s,ang,mode);cur=(K+m*m)/k
            if not np.all(np.isfinite(Z)) or k.min()<.0005 or np.max(np.abs(cur))>2.35:break
            speed=max(1.,float(np.max((np.abs(m)+np.sqrt(np.abs(K)))/(P*k))))
            step=min(goal-s,.0015, .82*2*np.pi/(n*speed),WIDTH/24 if s<WIDTH-1e-13 else .0015)
            r1=rhs(s,Z,ang,mode);r2=rhs(s+step/2,Z+step*r1/2,ang,mode);r3=rhs(s+step/2,Z+step*r2/2,ang,mode)
            r4=rhs(s+step,Z+step*r3,ang,mode);Z+=step*(r1+2*r2+2*r3+r4)/6;s+=step
        if abs(s-goal)>1e-10:break
        try:W,N,B,stats=measure(goal,Z,ang,mode)
        except np.linalg.LinAlgError:break
        if stats['g']>1e-4 or stats['actual_kmax']>2.154:break
        memo.append(dict(s=float(goal),**stats));world.append(W);normal.append(N);form.append(B);dens.append(Z[:,0].copy());physics.append(Z.copy())
    if len(memo)<4:raise ValueError(('lost the immediate two-jet initial value',t,mode,n,memo))
    return np.array(world),np.array(normal),np.array(form),np.array(dens),np.array(physics),memo
def hard_cost():
    ang=np.arange(256)*2*np.pi/256;s=np.linspace(1e-7,Q,193)
    un=[];we=[]
    for r in s:
        pair=[hard_frame(t,r,ang) for t in [0.,1.]];b=[]
        for W,E,V,N,k,m,n in pair:b.append(np.stack([np.c_[n,m],np.c_[m,k]],axis=1))
        det=np.linalg.det(b[0]-b[1]);hs=sum(np.sum((v[0][:,0,:]-[0,0,-1.12+.6*t])*(-v[3]),axis=-1) for v,t in zip(pair,[0,1]))
        ar=2*np.pi*32**2*r*(1-r*r)**2;un.append(ar*det.mean());we.append(ar*np.mean(det*hs))
    return [float(simpson(a,x=s)) for a in [un,we]]
def main():
    mode=sys.argv[1];phases=[0.,.25,.5,.75,1.];data={};sums={}
    for n in [96,192,384]:
        rows=[flow(t,mode,n) for t in phases];minrows=min(len(w[5]) for w in rows)
        sig=[]
        for t,row in zip(phases,rows):
            W,N,B,P,Z,stats=row
            sig.append(dict(t=t,last=stats[-1],max_g=max(v['g'] for v in stats)))
            if n==384:np.savez_compressed(out/f'whole-common-sleeve-{mode}-{t:.2f}.npz',s=targets[:len(W)],u=np.arange(n)*2*np.pi/n,
                   W=W,N=N,Gss=np.ones_like(P),P=P,II=B,orthonormal_inward=Z,phase=t)
        W0,N0,B0,P0,Z0,st0=rows[0];W1,N1,B1,P1,Z1,st1=rows[-1];N=min(len(B0),len(B1))
        det=np.linalg.det(B0[:N]-B1[:N]);support=np.sum((W0[:N,:,0,:]-[0,0,-1.12])*N0[:N]+(W1[:N,:,0,:]-[0,0,-.52])*N1[:N],axis=-1)
        raw=2*np.pi*np.mean(P0[:N]*det,axis=1);weighted=2*np.pi*np.mean(P0[:N]*det*support,axis=1)
        ww=np.trapezoid(weighted,x=targets[:N]);un=np.trapezoid(raw,x=targets[:N])
        fail=targets[minrows-1]
        current=np.stack([r[0][minrows-1,::n//96] for r in rows]);common=np.stack([r[0][len(targets[targets<=.02])-1,::n//96] for r in rows]) if fail>=.02 else None
        data[n]=dict(all_phases_through=float(fail),phases=sig,integrals=[float(un),float(ww)],line_ends=[float(raw[-1]),float(weighted[-1])],positive_area_fraction=float(np.mean(det[-1]>0)))
        if common is not None:
            if sums.get('common') is not None:data[n]['two_jet_difference_at_002']=np.abs(common-sums['common']).max(axis=(0,1,3)).tolist()
            sums['common']=common
    report={'mode':mode,'WIDTH':WIDTH,'original_hard_opposite_integrals':hard_cost(),'grids':data}
    print(json.dumps(report,indent=2));(out/'whole-sleeve-convergence-and-physical-cost.json').write_text(json.dumps(report,indent=2))
if __name__=='__main__':main()

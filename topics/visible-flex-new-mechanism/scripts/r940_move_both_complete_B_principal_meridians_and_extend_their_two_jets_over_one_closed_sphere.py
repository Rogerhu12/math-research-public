"""Continue both entire physical B mirror curves at one metric and extend their jets across each hemisphere."""
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline, BSpline
from scipy.optimize import minimize
import bend
import richer

def profiles(n):
    material=bend.source.load_inputs(),bend.source.raw_layers()[0]
    raw=[]
    for side,knots in enumerate((bend.source.xk,bend.source.yk)):
        x=np.linspace(0,knots[-1],n+1)
        rows=[]
        for grid in np.array_split(x,32):
            p,ds,dtheta=bend.positions(side,grid,129,*material,0.)
            # At x/y, the other horizontal component and z have even parity
            # about the corresponding axis. Use the exact trigonometric degree.
            q=np.linspace(0,np.pi/2,129)
            mat=[]
            for j in (0,-1):
                hor=0 if j==0 else 1
                dq2=[]
                for h in (hor,2):
                    signal=p[:,:,h]
                    if h==1:
                        signal=signal[:,::-1]
                    odd=(h!=2)
                    ext=np.concatenate((signal,(-1)**odd*signal[:,-2:0:-1]),axis=1)
                    ext=np.concatenate((ext,(-1)**odd*ext),axis=1)
                    freq=np.arange(ext.shape[1]//2+1)
                    dd=np.fft.irfft(-freq[None,:]**2*np.fft.rfft(ext,axis=1),axis=1)
                    idx=0 if (j==0 or h==1) else 128
                    dq2.append(dd[:,idx])
                mat.append(np.column_stack((p[:,j,hor],p[:,j,2],ds[:,j,hor],ds[:,j,2],np.linalg.norm(dtheta[:,j,:],axis=1),*dq2)))
            rows.append(np.stack(mat))
        sec=np.concatenate(rows,axis=1)
        raw.append(sec if not side else sec[:,::-1,:])
    # Source half is ordered from waist to pole. Reverse, coorient the trace
    # from the north pole to the waist, and drop the duplicate join.
    cat=np.concatenate((raw[1][:,::-1,:],raw[0][:,-2::-1,:]),axis=1)
    result=[]
    for k in (0,1):
        arr=cat[k]
        x,z,dx,dz,speed,ddx,ddz=arr.T
        sign=np.sign(z[0]-z[-1])
        s=np.r_[0,np.cumsum(np.hypot(np.diff(x),np.diff(z)))]
        T=np.arctan2(-sign*dz,dx)
        # Reverse/orient the two true input clocks independently.
        T[:n+1]+=np.pi if np.cos(T[0])<0 else 0.
        T[n+1:]+=np.pi if np.cos(T[n+1]-T[n])<0 else 0.
        T=np.unwrap(T)
        T-=2*np.pi*round(T[0]/(2*np.pi))
        curv=np.diff(T)/np.diff(s)
        kt=np.sin(T)*(-ddx)/np.maximum(1e-50,speed**2)+sign*np.cos(T)*(-ddz)/np.maximum(1e-50,speed**2)
        kt[0]=kt[1]
        gauss=curv*(kt[:-1]+kt[1:])/2
        result.append((s,T,curv,gauss,arr,sign))
        print('MIRROR_PROFILE',json.dumps(dict(axis=k,L=s[-1],end_angle=T[-1],half_axis=x[-1],pole_height=z[0],waist_height=z[-1],peak_merid_rate=np.max(abs(curv)),gauss=[gauss.min(),gauss.max()],sign_changes=s[1:-1][np.sign(curv[:-1])*np.sign(curv[1:])<0].tolist())),flush=True)
    return result


def radial_parameter(n):
    x=bend.source.xk[-1]
    y=bend.source.yk[-1]
    return np.r_[bend.coordinate(1,np.linspace(0,y,n+1))[0],
                 bend.coordinate(0,np.linspace(0,x,n+1)[-2::-1])[0]]


def prepare(data,d):
    s,T,k,K,arr,sign=data
    ds=np.diff(s)
    L=s[-1]
    b=np.r_[0,0,0,0,0,np.linspace(0,1,12),1,1,1,1,1]
    bm=BSpline(b,np.eye(len(b)-6),5)
    # Compact distance cutoffs leave the shared pole jets and the complete
    # original radial shape next to each mirror waist point unchanged.
    u=1-d
    edge=np.minimum(1,np.minimum(np.maximum(0,(u-.025)/.06),np.maximum(0,(.975-u)/.06)))
    cut=edge**3*(10-15*edge+6*edge**2)
    G=bm(u)*cut[:,None]
    Gm=(G[:-1]+G[1:])/2
    q=K/np.where(abs(k)>1e-10,k,1.)
    return dict(s=s,t=T,k=k,q=q,G=G,Gm=Gm,ds=ds,arr=arr,sign=sign)


def trajectory(P,c):
    g=P['Gm']@c
    turn=P['k']*np.exp(g)
    theta=P['t'][0]+np.r_[0,np.cumsum(P['ds']*turn)]
    mid=(theta[:-1]+theta[1:])/2
    xx=np.r_[0,np.cumsum(P['ds']*np.cos(mid))]
    zz=np.r_[0,np.cumsum(P['ds']*np.sin(mid))]
    return theta,xx,zz,turn,P['q']*np.exp(-g)


def seal(data,d,w,base):
    corrections=[]
    n=w.size//2
    for ax,(P,c) in enumerate(zip(data,(w[:n],w[n:]))):
        t,x,z,k,q=trajectory(P,c)
        t0=P['t'];arr=P['arr'];sg=P['sign']
        old_t=np.column_stack([np.cos(t0),-sg*np.sin(t0)])
        new_t=np.column_stack([np.cos(t),-sg*np.sin(t)])
        old_n=np.column_stack([np.sin(t0),sg*np.cos(t0)])
        new_n=np.column_stack([np.sin(t),sg*np.cos(t)])
        a=arr[:,-2:]
        new_a=np.sum(a*old_t,axis=1)[:,None]*new_t+np.sum(a*old_n,axis=1)[:,None]*np.exp(-(P['G']@c))[:,None]*new_n
        dx=x-arr[:,0]
        dz=sg*(z[-1]-z)-arr[:,1]
        # Eliminate the sampled base integration error at c=0. This also
        # makes every unaltered polar collar an exact translation.
        tb,xb,zb,_,_=trajectory(P,np.zeros_like(c))
        dx-=xb-arr[:,0]
        dz-=sg*(zb[-1]-zb)-arr[:,1]
        corrections.append(np.column_stack([dx,dz,new_a-a]))
    x,y=corrections
    c=np.zeros((len(d),3,7))
    k1=np.array([1,3,5])
    m=np.stack([np.ones(3),k1*np.sin(k1*np.pi/2),-k1**2])
    c[:,0,k1]=np.linalg.solve(m,np.stack([x[:,0],np.zeros(len(d)),x[:,2]])).T
    m=np.stack([np.sin(k1*np.pi/2),k1,-k1*k1*np.sin(k1*np.pi/2)])
    c[:,1,k1]=np.linalg.solve(m,np.stack([y[:,0],np.zeros(len(d)),y[:,2]])).T
    k2=np.array([0,2,4,6]);sg=np.cos(k2*np.pi/2)
    m=np.stack([np.ones(4),sg,-k2**2,-k2**2*sg])
    c[:,2,k2]=np.linalg.solve(m,np.stack([x[:,1],y[:,1],x[:,3],y[:,3]])).T
    # Both root quadratures approximate the same constrained height; project
    # their residual roundoff to one common polar translation within the rigid collar.
    polar=d>.98
    c[polar,2,0]=.5*(x[polar,1]+y[polar,1]);c[polar,2,1:]=0.
    c[polar,:2,:]=0.
    f=CubicSpline(d[::-1],c[::-1],axis=0)
    coef=f(base['d']);der=f(base['d'],1)
    q=base['q'];fr=np.arange(7);phase=q[:,None]*fr
    U=[];V=[];pos=[]
    for h in range(3):
        T=np.sin(phase) if h==1 else np.cos(phase)
        A=fr*(np.cos(phase) if h==1 else -np.sin(phase))
        U.append(der[:,h,:]@T.T);V.append(coef[:,h,:]@A.T);pos.append(coef[:,h,:]@T.T)
    U,V,pos=[np.stack(a,axis=2) for a in (U,V,pos)]
    U=U/base['nx'][:,:,None];V=(V-base['k'][:,:,None]*U*base['nx'][:,:,None])/base['ny'][:,:,None]
    linear,quadratic=bend.tensor(base,U,V)
    g=linear+quadratic
    gram=bend.report(g,base)
    focal=richer.focal(base,base['e']+U,base['f']+V)
    radius=np.linalg.norm(base['P']+pos,axis=2).max()
    return c,gram,focal,radius


def main():
    n=400
    d=radial_parameter(n)
    D=[prepare(q,d) for q in profiles(n)]
    base=bend.physical(103,83,0.,(bend.source.load_inputs(),bend.source.raw_layers()[0]))
    nvar=D[0]['G'].shape[1]
    w=np.zeros(2*nvar);records=[]
    b0=D[0]['arr'][-1,0]
    tbase=[trajectory(P,np.zeros(nvar)) for P in D]
    for shrink in (.0,.1,.25,.45,.60,.70,.80,.90,.95,.995):
        def allv(w):
            return [trajectory(P,c) for P,c in zip(D,(w[:nvar],w[nvar:]))]
        def equality(w):
            x,y=allv(w)
            return [x[0][-1]-tbase[0][0][-1],y[0][-1]-tbase[1][0][-1],
                    x[1][-1]-tbase[0][1][-1]+shrink,(x[2][-1]-tbase[0][2][-1])-(y[2][-1]-tbase[1][2][-1])]
        def inequality(w):
            x,y=allv(w)
            # Every mirror principal rate along every material station. Also
            # keep the inward-offset meridians in their respective half-planes.
            out=[]
            for P,legs in zip(D,(x,y)):
                t,h,z,k,q=legs
                out.extend([3.021-np.abs(k),3.021-np.abs(q),h[8:]-.33067*np.sin(t[8:])+.0001])
            return np.concatenate(out)
        def cost(w):
            v=sum(np.sum(.6*np.diff(c)**2)+np.sum(.12*c*c) for c in (w[:nvar],w[nvar:]))
            legs=allv(w)
            v+=.18*((legs[1][1][-1]-tbase[1][1][-1])/.4)**2
            return v
        sol=minimize(cost,w,method='SLSQP',constraints=[dict(type='eq',fun=equality),dict(type='ineq',fun=inequality)],
                     bounds=[(-3.,3.)]*len(w),options=dict(maxiter=120,ftol=3e-10))
        w=sol.x
        legs=allv(w)
        coef,met,focal,radius=seal(D,d,w,base)
        rec=dict(shortening=shrink,success=bool(sol.success),message=sol.message,
                 eq=max(abs(np.array(equality(w)))),slack=float(inequality(w).min()),
                 half_axes=[b0-shrink,D[1]['arr'][-1,0]+legs[1][1][-1]-tbase[1][1][-1]],
                 leg_peaks=[max(abs(l[3]).max(),abs(l[4]).max()) for l in legs],
                 pole_to_waist=legs[0][2][-1],full_seed_gram=met,full_seed_focal=focal,
                 sampled_radius=radius)
        print('B_TRUE_AXIS_JETS',json.dumps(rec),flush=True);records.append(rec)
        np.savez_compressed('B-full-mirror-return-%.3f.npz'%shrink,d=d,c=coef,w=w)
        Path('B-full-mirror-return.json').write_text(json.dumps(records,indent=2))
        if rec['eq']>.01:break


if __name__=='__main__':
    main()

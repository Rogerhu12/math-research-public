"""Propagate all signed principal-rate bounds on the two complete original B meridians.

Numerical exploration. The interval bounds in this program use sampled source
curvatures and lengths; certification of source intervals is separate.
"""
import json
from pathlib import Path
import numpy as np
import bend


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
        result.append((s,T,curv,gauss))
        print('MIRROR_PROFILE',json.dumps(dict(axis=k,L=s[-1],end_angle=T[-1],half_axis=x[-1],pole_height=z[0],waist_height=z[-1],peak_merid_rate=np.max(abs(curv)),gauss=[gauss.min(),gauss.max()],sign_changes=s[1:-1][np.sign(curv[:-1])*np.sign(curv[1:])<0].tolist())),flush=True)
    return result


def min_cos(a,b):
    v=np.minimum(np.cos(a),np.cos(b))
    return np.where(np.ceil((a-np.pi)/(2*np.pi))<=np.floor((b-np.pi)/(2*np.pi)),-1.,v)


def cone(s,k,K,rad):
    ds=np.diff(s)
    lo=np.where(k>=0,rad*abs(K),-1/rad)
    hi=np.where(k>=0,1/rad,-rad*abs(K))
    A=np.r_[0.,np.cumsum(lo*ds)];B=np.r_[0.,np.cumsum(hi*ds)]
    phimin=max(A[-1],np.pi-B[-1]);phimax=min(B[-1],np.pi-A[-1])
    phis=np.linspace(phimin,phimax,201)
    beta=np.linspace(-np.pi,np.pi,145)[:-1]
    all_cost=[]
    for phi in phis:
        a=np.maximum(A,phi-(B[-1]-B));b=np.minimum(B,phi-(A[-1]-A))
        a=(a[:-1]+a[1:])/2;b=(b[:-1]+b[1:])/2
        all_cost.append(np.sum(min_cos(a[:,None]-beta,b[:,None]-beta)*ds[:,None],axis=0))
    return phis,beta,np.stack(all_cost)


def height_ranges(con,hw):
    phi,b,L=con
    cb=np.cos(b);sb=np.sin(b)
    R=L-hw*cb
    valid=np.all(R[:,abs(sb)<1e-6]<=0,axis=1)
    lower=np.max(R[:,sb>1e-6]/sb[sb>1e-6],axis=1)
    upper=np.min(R[:,sb< -1e-6]/sb[sb< -1e-6],axis=1)
    valid=valid&(lower<=upper)
    valid=valid&valid[::-1]
    if not valid.any():return None
    return [float((lower+lower[::-1])[valid].min()),float((upper+upper[::-1])[valid].max())]


if __name__=='__main__':
    P=profiles(1200)
    con=[cone(s,k,K,.33067) for s,T,k,K in P]
    output=[]
    for j,C in enumerate(con):
        phi,b,L=C
        forward=L[:,np.argmin(abs(b))]
        print('MIRROR_CONE',j,float(np.min(np.maximum(forward,forward[::-1]))),flush=True)
    for x in [.32,.35,.38,.42,.5,.71,1.375]:
        HX=height_ranges(con[0],x)
        permitted=[]
        if HX:
            for y in np.linspace(.3,1.56,253):
                HY=height_ranges(con[1],y)
                if HY and max(HY[0],HX[0])<=min(HY[1],HX[1]):permitted.append(y)
        out=dict(x=x,pole_height=HX,possible_y=[min(permitted),max(permitted)] if permitted else [])
        output.append(out)
        print('MIRROR_COMPATIBILITY',json.dumps(out),flush=True)
    Path('B-full-axis-rates.json').write_text(json.dumps(output,indent=2))

"""Trace true-metric Fermi rays from the entire original B waist, as a numerical screen."""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import simpson

import coupled as src
from cap import positions


def angular(v, odd):
    lo=np.where(np.array([False,True,False])^odd,-1,1)
    hi=np.where(np.array([True,False,False])^odd,-1,1)
    half=np.concatenate([v,v[:,-2:0:-1]*hi],axis=1)
    full=np.concatenate([half,half*np.array([-1,-1,1])],axis=1)
    ff=np.fft.rfft(full,axis=1)
    ff*=1j*np.arange(ff.shape[1])[None,:,None]
    return np.fft.irfft(ff,axis=1)[:,:v.shape[1]]


def fermi(nr,nq):
    mats=src.load_inputs()
    layers=src.raw_layers()[0]
    q=np.linspace(0,np.pi/2,nq)
    v0=np.column_stack([q,np.zeros_like(q),np.zeros_like(q),np.ones_like(q),np.zeros_like(q)])
    stats=dict(margin=10.,jacobian=10.,cos_ratio=10.,max_slope=0.,max_K=-10.,angular_gap=10.)
    seen=np.zeros(nq,dtype=bool)
    exit_location=np.zeros((nq,2))
    meridian={}
    for side,grid in enumerate([np.linspace(0,src.xk[-1],nr+1),np.linspace(src.yk[-1],src.yk[-1]*.10,nr+1)]):
        coord=grid if not side else -grid
        p,X,Y=positions(side,grid,nq,mats,layers)
        if side:
            X=-X
            # dr/dx=-seam[0] in the increasing material coordinates.
            v0[:,1]/=-src.seam[0]
        XX=np.gradient(X,coord,axis=0,edge_order=2)
        XY=angular(X,False); YY=angular(Y,True)
        dot=lambda a,b:np.einsum('...i,...i->...',a,b)
        n=np.cross(X,Y);det=dot(n,n);n/=np.sqrt(det)[:,:,None]
        E,F,G=dot(X,X),dot(X,Y),dot(Y,Y)
        def gamma(A):
            return (G*dot(X,A)-F*dot(Y,A))/det,(E*dot(Y,A)-F*dot(X,A))/det
        ax,bx=gamma(XX);aq,bq=gamma(XY);au,bu=gamma(YY)
        K=(dot(XX,n)*dot(YY,n)-dot(XY,n)**2)/det
        ff=np.stack([E,F,G,-bx,ax-2*bq,2*aq-bu,au,K],axis=1)
        if not side:
            ell=simpson(np.sqrt(G[0]),x=q)
            eq=2*ell/np.pi
        def evaluate(vec,field):
            ang,w,l,J,U=vec.T
            data=[np.interp(ang,q,row) for row in field]
            e,f,g,c0,c1,c2,c3,curv=data
            v=np.sqrt(e+2*f*w+g*w*w)
            out=np.column_stack([w,c0+w*(c1+w*(c2+w*c3)),v,v*U,-v*curv*J])
            return out,curv

        for i,step in enumerate(np.diff(coord)):
            y=v0
            a,curv=evaluate(y,ff[i]); mid=.5*(ff[i]+ff[i+1])
            b,_=evaluate(y+.5*step*a,mid);c,_=evaluate(y+.5*step*b,mid)
            d,_=evaluate(y+step*c,ff[i+1]);v0=y+step*(a+2*b+2*c+d)/6
            # The two vertical mirror geodesics have an exact zero slope.
            v0[0,:2]=[0.,0.];v0[-1,:2]=[np.pi/2,0.]
            active=v0[:,2] <= ell
            newly=(~seen)&(~active)
            exit_location[newly]=np.column_stack([np.full(np.sum(newly),side),np.full(np.sum(newly),grid[i+1])])
            seen|=newly
            if active.any():
                s=v0[active,2];J=v0[active,3]
                stats['margin']=min(stats['margin'],float(np.min((J-np.cos(s/eq))/s**2)))
                stats['jacobian']=min(stats['jacobian'],float(np.min(J)))
                stats['cos_ratio']=min(stats['cos_ratio'],float(np.min(J/np.cos(s/eq))))
                stats['max_slope']=max(stats['max_slope'],float(np.max(abs(v0[active,1]))))
                stats['max_K']=max(stats['max_K'],float(np.max(curv[active])))
                both=active[1:] & active[:-1]
                if np.any(both):
                    stats['angular_gap']=min(stats['angular_gap'],float(np.min(np.diff(v0[:,0])[both])/q[1]))
            if np.all(seen):break
            if not np.isfinite(v0[~seen]).all():raise ValueError('Fermi ray ceased to be graphical')
        meridian[str(side)]=v0[[0,-1],2].tolist()
        if np.all(seen):break
    return dict(nr=nr,nq=nq,ell=ell,eq=eq,stats=stats,seen=int(np.sum(seen)),
                exits=exit_location[::max(1,nq//16)].tolist(),meridian=meridian)


if __name__=='__main__':
    out=[]
    for grid in [(1400,193),(2600,321)]:
        row=fermi(*grid);out.append(row);print('B_FERMI',json.dumps(row),flush=True)
    Path('fermi-screen.json').write_text(json.dumps(out,indent=2))

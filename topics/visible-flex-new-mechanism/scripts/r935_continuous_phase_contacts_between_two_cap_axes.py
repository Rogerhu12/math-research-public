"""All phases for pairs of stationary annular points and two independently spinning cap point clouds."""
import numpy as np


def motion(C,part,ids,positions):
    if part==0:return positions,np.zeros_like(positions),np.zeros_like(positions)
    U,t=C.surface.basis.end(C.surface.q[part-1]);k=U[:,2]
    base=t+((positions-t)@k)[:,None]*k
    x=positions-base
    return base,x,np.cross(k,x)


def all_phases(C,D):
    tau=.1*D;n=(2*C.nr-1)*C.np;nc=len(C.full['caps'][0]['six'])
    groups=[np.arange(0,n),np.arange(n,n+nc),np.arange(n+nc,len(C.Y))]
    ans=[]
    for i,J in enumerate(groups):
        for j,L in enumerate(groups):
            if i==j:continue
            B,V,W=motion(C,j,L,C.Y[L,0])
            for sg in (-1,1):
                best=np.inf;upper=np.inf;where=None;hit=None
                for first in range(0,len(J),max(1,70000//len(L))):
                    I=J[first:first+max(1,70000//len(L))]
                    A,U,T=motion(C,i,I,C.Y[I,0]+sg*tau*C.normal[I])
                    d=A[:,None]-B;u=U[:,None]-V;v=T[:,None]-W
                    def dot(a,b):return np.einsum('...i,...i->...',a,b)
                    uu=dot(u,u);vv=dot(v,v);ab=dot(u,v)
                    m=dot(d,d)+(uu+vv)/2-tau**2;b=2*dot(d,u);c=2*dot(d,v);f=(uu-vv)/2
                    rst=np.hypot(f,ab)
                    lb=m-np.hypot(b,c)-rst
                    # Also use the exact [0,pi] minimum of the first harmonic.
                    end=np.minimum(b,-b);h=np.where(c<=0,-np.hypot(b,c),end)
                    lb=np.maximum(lb,m+h-rst)
                    ii,jj=np.unravel_index(np.argmin(lb),lb.shape)
                    if lb[ii,jj]<best:
                        best=float(lb[ii,jj]);where=[int(I[ii]),int(L[jj])]
                    t=np.mod(np.arctan2(-c,-b),2*np.pi)
                    t=np.where(t<=np.pi,t,np.where(b<0,0.,np.pi))
                    val=m+b*np.cos(t)+c*np.sin(t)+f*np.cos(2*t)+ab*np.sin(2*t)
                    ii,jj=np.unravel_index(np.argmin(val),val.shape)
                    if val[ii,jj]<upper:
                        upper=float(val[ii,jj]);hit=[int(I[ii]),int(L[jj]),float(t[ii,jj])]
                ans.append(dict(source_group=i,target_group=j,sign=sg,lower=best,lower_partner=where,
                                witnessed_upper=upper,witness_at=hit))
    return dict(rows=ans,minimum_lower=min(r['lower'] for r in ans),
                minimum_witnessed_upper=min(r['witnessed_upper'] for r in ans),
                same_group_is_rigid=True,finite_space_only=True,binary_roundoff_certified=False)

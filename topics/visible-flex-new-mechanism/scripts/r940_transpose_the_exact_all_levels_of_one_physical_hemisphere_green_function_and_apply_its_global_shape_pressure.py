"""Transpose the exact all-level PL coarea integral and the physical Dirichlet Green equation."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from complete_green_ranges import solve, integrate

R = .94


class AffineIntegrals:
    """Stable dyadic interval moments against both affine barycentric functions."""
    def __init__(self, levels, left, right):
        self.count = len(levels) - 1
        self.size = 1 << (self.count-1).bit_length()
        self.levels = np.pad(levels, (0, self.size-self.count), mode="edge")
        n = self.size
        self.zero = np.zeros((2*n, 3))
        self.one = np.zeros_like(self.zero)
        width = np.diff(levels)[:, None]
        self.zero[n:n+self.count] = width*(2*left+right)/6
        self.one[n:n+self.count] = width*(left+2*right)/6
        span = 2
        while span <= n:
            ids = np.arange(n//span, 2*n//span)
            starts = np.arange(len(ids))*span
            t0,t1,tm = (self.levels[starts+k] for k in (0,span,span//2))
            q = np.divide(tm-t0,t1-t0,out=np.zeros_like(tm),where=t1>t0)[:,None]
            self.zero[ids] = self.zero[2*ids]+(1-q)*(self.one[2*ids]+self.zero[2*ids+1])
            self.one[ids] = self.one[2*ids+1]+q*(self.one[2*ids]+self.zero[2*ids+1])
            span *= 2

    def query(self, lo, hi):
        """Integrals against 1-t and t on each material triangle's own interval."""
        n = self.size
        total0 = np.zeros((len(lo),3))
        total1 = np.zeros_like(total0)
        left, right = lo+n, hi+n
        width = self.levels[hi]-self.levels[lo]
        span = 1
        def add(nodes, rows):
            begin = (nodes-n//span)*span
            p0 = (self.levels[begin]-self.levels[lo[rows]])/width[rows]
            p1 = (self.levels[begin+span]-self.levels[lo[rows]])/width[rows]
            total0[rows] += (1-p0[:,None])*self.zero[nodes]+(1-p1[:,None])*self.one[nodes]
            total1[rows] += p0[:,None]*self.zero[nodes]+p1[:,None]*self.one[nodes]
        while np.any(left<right):
            rows = np.flatnonzero((left<right)&((left&1)!=0))
            add(left[rows],rows)
            left[rows] += 1
            rows = np.flatnonzero((left<right)&((right&1)!=0))
            right[rows] -= 1
            add(right[rows],rows)
            left //= 2
            right //= 2
            span *= 2
        return total0,total1


def geometry(V,F,u):
    x=V[F]
    d1=x[:,1]-x[:,0]
    d2=x[:,2]-x[:,0]
    c=np.cross(d1,d2)
    norm=np.linalg.norm(c,axis=1)
    b=np.stack((np.cross(d1-d2,c),np.cross(d2,c),np.cross(c,d1)),axis=1)/norm[:,None,None]**2
    grad=np.einsum('nij,ni->nj',b,u[F]-u[F][:,:1])
    return .5*norm,b,grad


def transpose(V,F,u,levels,left,right,na,price):
    area,b,P=geometry(V,F,u)
    g=np.linalg.norm(P,axis=1)
    index=np.searchsorted(levels,u[F])
    order=np.argsort(index,axis=1,kind='stable')
    low,mid,high=np.take_along_axis(index,order,axis=1).T
    if np.any(high==low) or np.any(g<=0) or levels[0]<0:
        raise ArithmeticError("singular level stratum requires independent treatment")
    tree=AffineIntegrals(levels,left,right)
    A0,A1=tree.query(low,mid)
    B0,B1=tree.query(mid,high)
    def weight(w):
        return -2*w[:,0]+w[:,1]/g+g*w[:,2]
    ia,ib=weight(A1),weight(B0)
    il=ia+ib
    weighted=A1+B0
    ig=weighted[:,2]-weighted[:,1]/g**2
    total=levels[high]-levels[low]
    peak=2*area*g/total
    co_g=peak*(ig+il/g)
    bg=np.einsum('nij,nj->ni',b,P)/g[:,None]
    Xload=(il*peak)[:,None,None]*b-(co_g[:,None]*bg)[:,:,None]*P[:,None,:]
    sorted_load=np.zeros((len(F),3))
    sorted_load[:,0]=peak*il/total
    sorted_load[:,2]=-sorted_load[:,0]
    for ascend,(i,j,cs,ts) in enumerate(((mid,high,ib,weight(B1)),(low,mid,weight(A0),ia))):
        du=levels[j]-levels[i]
        ok=du>0
        factor=np.divide(peak,du,out=np.zeros_like(peak),where=ok)
        side=0 if ascend else 1
        sign=-1 if ascend else 1
        sorted_load[:,side] += sign*cs*factor
        sorted_load[:,side+1] += sign*ts*factor
        tie=np.flatnonzero(~ok)
        if len(tie):
            # Symmetric moving coincident levels use the central transverse trace.
            # At the fixed zero boundary these nodal loads are discarded by Dirichlet.
            idx=i[tie]
            mean=(right[np.maximum(idx-1,0)]+left[np.minimum(idx,len(left)-1)])/2
            val=-2*mean[:,0]+mean[:,1]/g[tie]+g[tie]*mean[:,2]
            for k in (side,side+1):
                sorted_load[tie,k] += .5*sign*peak[tie]*val
    local=co_g[:,None]*bg
    np.put_along_axis(local,order,np.take_along_axis(local,order,axis=1)+sorted_load,axis=1)
    rhs=np.bincount(F.ravel(),weights=local.ravel(),minlength=len(V))
    local_k=area[:,None,None]*(b@b.swapaxes(1,2))
    K=coo_matrix((local_k.ravel(),(np.repeat(F,3,axis=1).ravel(),np.tile(F,(1,3)).ravel())),
                 shape=(len(V),len(V))).tocsc()
    adj=np.zeros(len(V))
    adj[na:]=spsolve(K[na:,na:],rhs[na:])
    Q=np.einsum('nij,ni->nj',b,adj[F]-adj[F][:,:1])
    PQ=np.sum(P*Q,axis=1)
    bP=np.einsum('nij,nj->ni',b,P)
    bQ=np.einsum('nij,nj->ni',b,Q)
    Xload-=area[:,None,None]*(PQ[:,None,None]*b-bP[:,:,None]*Q[:,None,:]-bQ[:,:,None]*P[:,None,:])
    G=np.stack([np.bincount(F.ravel(),weights=Xload[:,:,d].ravel(),minlength=len(V)) for d in range(3)],axis=1)
    check=dict(gradient_norm=float(np.linalg.norm(G)),translation=np.sum(G,axis=0).tolist(),
               rotation=np.sum(np.cross(V,G),axis=0).tolist(),dilation=float(np.sum(G*V)),twice_price=2*price,
               reassembled_price=float(np.sum(peak*il)/2),
               adjoint_residual=float(np.max(abs((K@adj-rhs)[na:]))),
               free_collapsed_lower=int(np.sum((low==mid)&(low!=0))),
               free_collapsed_upper=int(np.sum(mid==high)))
    return G,adj,rhs,check


def cost(V,F,na):
    u,g,A,rep=solve(V,F,na)
    levels,left,right,price=integrate(V,F,u,g,A)
    return price['exact_PL_positive_price'],rep['linear_residual']


def support_patch(z,coeff,amplitude,derivative=False):
    V=z['V'].copy()
    N=z['outward']
    j0=len(z['wall_y'])*len(z['s'])
    ring=V[j0:j0+N.shape[0]*N.shape[1]].reshape(N.shape)
    center=ring-R*N
    y=center[:,:,1]
    n=N[:,:,[0,2]]
    horizontal=np.linalg.norm(n,axis=2)
    middle=(y>1.4)&(y<2.9)
    n=n[middle]/horizontal[middle,None]
    T=n[:,::-1]*np.array([-1,1])
    yy=y[middle]
    theta=np.arctan2(n[:,1],n[:,0])
    ky=-N[:,:,1][middle]/horizontal[middle]
    h=np.zeros_like(yy)
    hy=np.zeros_like(yy)
    ha=np.zeros_like(yy)
    for k,c in enumerate(coeff):
        j,m=divmod(k,4)
        a,b=((1.4,2.36),(1.78,2.74),(1.94,2.9))[j]
        q=(yy-a)/(b-a)
        inside=(q>0)&(q<1)
        q=np.clip(q,0,1)
        shape=(4*q*(1-q))**5
        sy=20*(4*q*(1-q))**4*(1-2*q)/(b-a)
        f=.25*np.sin(2*theta)**2*np.cos(2*m*theta)
        ft=np.sin(2*theta)*np.cos(2*theta)*np.cos(2*m*theta)-.5*m*np.sin(2*theta)**2*np.sin(2*m*theta)
        h+=c*shape*f*inside
        hy+=c*sy*f*inside
        ha+=c*shape*ft*inside
    if derivative:
        V.fill(0)
        v=ring[middle]
        nv=-(1+ky**2)**-1.5*hy
        v[:,[0,2]]=h[:,None]*n+ha[:,None]*T+R*(ky*nv)[:,None]*n
        v[:,1]=R*nv
        ring[middle]=v
        return V
    v=ring[middle]
    dy=amplitude*hy
    updated=ky+dy
    dhor=1/np.hypot(1.,updated)-1/np.hypot(1.,ky)
    dvert=ky/np.hypot(1.,ky)-updated/np.hypot(1.,updated)
    v[:,[0,2]]+=amplitude*(h[:,None]*n+ha[:,None]*T)+R*dhor[:,None]*n
    v[:,1]+=R*dvert
    ring[middle]=v
    return V


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    combined=None
    for j,name in enumerate(cfg['members']):
        with np.load(next(root.rglob(name))) as z:
            V=z['V'];F=z['F'];u=z['green'];levels=z['levels']
            na=len(z['s'])
            price=json.loads(str(z['report']))['exact_PL_positive_price']
            G,adj,rhs,report=transpose(V,F,u,levels,z['coarea_left'],z['coarea_right'],na,price)
            report.update(vertices=len(V),faces=len(F),price=price,member=name)
            work=np.array([np.sum(G*support_patch(z,c,0,True)) for c in np.eye(12)])
            report['twelve_support_loads']=work.tolist()
            np.savez_compressed(out/f'all-level-shape-adjoint-{j}.npz',world_load=G,adjoint=adj,level_source=rhs,support_loads=work)
            print('PHYSICAL_ALL_LEVEL_GREEN_TRANSPOSE',json.dumps(report,allow_nan=False),flush=True)
            if abs(report['reassembled_price']-price)>1e-6 or abs(report['dilation']-2*price)>1e-5:
                raise ArithmeticError('all-level assembly or scale identity')
            if combined is None:
                combined=-work/max(np.sum(abs(work)),1e-15)
            slope=float(work@combined)
            if slope>=0:raise ArithmeticError(('noncommon descent',work,slope))
            amplitude=cfg['amplitude']
            values={}
            for step in ([amplitude,-amplitude,.1*amplitude,-.1*amplitude] if j==0 else [amplitude,-amplitude]):
                q,res=cost(support_patch(z,combined,step),F,na)
                values[str(step)]=[q,res]
            fd=(values[str(amplitude)][0]-values[str(-amplitude)][0])/(2*amplitude)
            report.update(common_coefficients=combined.tolist(),slope=slope,FD=fd,values=values,
                          relative_FD_error=abs(fd-slope)/max(abs(slope),1e-8))
            (out/f'physical-adjoint-and-new-world-{j}.json').write_text(json.dumps(report,indent=2)+'\n')
            print('TWO_REAL_OPPOSITE_COMPLETE_SUPPORT_DEFORMATIONS',json.dumps(report,allow_nan=False),flush=True)
            if values[str(amplitude)][0]>=price or report['relative_FD_error']>.025:
                raise ArithmeticError('true two-sided world price audit')

if __name__=='__main__':
    main()

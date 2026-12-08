"""Change the conformal chart of one entire target without changing its intrinsic geometry."""
import json
from fractions import Fraction

import numpy as np
from scipy.linalg import eigh
from scipy.optimize import linprog


class TargetChart:
    def __init__(self, freq, u, gram, area, normalizer):
        self.freq=np.asarray(freq,dtype=int)
        self.u=np.asarray(u,dtype=float)
        self.M=np.asarray(gram,dtype=float)
        self.density_scale=float(area)/float(normalizer)

    def values(self,q):
        phase=(2*np.pi)*(q@self.freq.T)
        cs,sn=np.cos(phase),np.sin(phase)
        cc,ss=np.split(self.u,2)
        u=cs@cc+sn@ss
        grad=(2*np.pi)*((-sn*cc+cs*ss)@self.freq)
        return u,grad

    def metric(self,q,B):
        u,grad=self.values(q)
        inner=np.einsum('...ai,ab,...bj->...ij',B,self.M,B)
        return (self.density_scale*np.exp(u))[:,None,None]*inner


def dilation_spectrum(G,H):
    """Endpoint generalized eigenvalues and their actual material directions."""
    L=np.linalg.cholesky(H)
    L1=np.linalg.inv(L)
    E=L1[None]@G@L1[None].swapaxes(-1,-2)
    eig,vec=np.linalg.eigh(E)
    directions=L1[None].swapaxes(-1,-2)@vec
    scale=np.sqrt(np.einsum('...ij,...ij->...j',directions,directions))
    return eig,directions/scale[...,None,:]


def trig_modes(q,k,direction=None):
    phase=(2*np.pi)*(q@k.T)
    sn,cs=np.sin(phase),np.cos(phase)
    if direction is None:
        return np.column_stack((np.ones(len(q)),cs,sn))
    phase_rate=(2*np.pi)*(direction@k.T)
    return np.column_stack((np.zeros(len(q)),-sn*phase_rate,cs*phase_rate))


def field(q,k,c):
    v=trig_modes(q,k)@c
    D=np.empty((len(q),2,2))
    basis=np.broadcast_to(np.eye(2),(len(q),2,2))
    for j in (0,1):
        D[:,:,j]=trig_modes(q,k,basis[:,:,j])@c
    return v,D


def rigorous_lipschitz(k,c):
    # sup operator-2 <= Frobenius <= sum of all four entry bounds.
    # 6.284>2pi is a rational consequence of pi<355/113.
    f=Fraction
    total=f()
    cc,ss=np.split(c[1:],2)
    for (a,b),v,w in zip(k,cc,ss):
        total+=(abs(int(a))+abs(int(b)))*sum((abs(f(float(x))) for x in np.r_[v,w]),f())
    return total*f(1571,250)


def active_rows(target,k,q,B,G,lo,hi,vecs,limit):
    value_lo,value_hi=1-lo,hi-1
    def select(a):
        at=np.argpartition(a.ravel(),-min(limit,a.size))[-min(limit,a.size):]
        return np.unravel_index(at,a.shape)
    rows,bases=[],[]
    unique=[]
    for which,(data,e) in enumerate(((value_lo,lo),(value_hi,hi))):
        ti,i=select(data)
        # Add each site's more severe phase from a regular subset of all sites.
        extra=np.arange(0,len(q),15,dtype=int)
        t0=np.argmax(data[:,extra],axis=0)
        ti=np.r_[ti,t0]
        i=np.r_[i,extra]
        labels=np.unique(np.column_stack((ti,i)),axis=0)
        ti,i=labels.T
        v=vecs[ti,i,:,which]
        w=np.einsum('...ij,...j->...i',B[i],v)
        mw=w@target.M
        d=np.einsum('ij,ij->i',mw,w)
        u,grad=target.values(q[i])
        phi,dphi=trig_modes(q[i],k),trig_modes(q[i],k,w)
        # d log H[v,v] = grad u · ξ + 2(Mw) · (Dξ w)/(wMw).
        dlog=phi[:,:,None]*grad[:,None,:]+2*dphi[:,:,None]*(mw/d[:,None])[:,None,:]
        pf=1. if which==0 else -1.
        rows.append(pf*e[ti,i,None]*dlog.reshape(len(i),-1))
        bases.append(data[ti,i])
        unique.append(len(i))
    return np.vstack(rows),np.concatenate(bases),unique


def optimize_chart(target,G,material,k,checkpoint,max_steps=18):
    q=np.asarray(material,dtype=float).copy()
    B=np.broadcast_to(np.eye(2),(len(q),2,2)).copy()
    coeff=[]
    events=[]
    nr=1+2*len(k)
    scales=np.r_[1.,np.tile(1+np.linalg.norm(k,axis=1),2)]
    for j in range(max_steps):
        H=target.metric(q,B)
        w,v=dilation_spectrum(G,H)
        lo,hi=w[...,0],w[...,1]
        old=float(max(1-lo.min(),hi.max()-1))
        row,base,unique=active_rows(target,k,q,B,G,lo,hi,v,1900+90*j)
        A=np.column_stack((row,-np.ones(len(row))))
        lim=(.012/scales[:,None])*np.ones((1,2))
        bounds=[(-float(x),float(x)) for x in lim.ravel()]+[(0,None)]
        lp=linprog(np.r_[np.zeros(2*nr),1.],A_ub=A,b_ub=-base,bounds=bounds,method='highs')
        if not lp.success:
            events.append(dict(step=j,status=lp.message,before=old))
            break
        d=lp.x[:-1].reshape(nr,2)
        # Coefficients of each actual accepted increment are frozen binary values.
        # Use exact rationals for the global injectivity and covering margin.
        moves=[]
        for h in 2.**(-np.arange(12)):
            zc=h*d
            L=rigorous_lipschitz(k,zc)
            if L>=Fraction(15,16):
                continue
            vel,D=field(q,k,zc)
            zq=q+vel
            zB=(np.eye(2)+D)@B
            ze,_=dilation_spectrum(G,target.metric(zq,zB))
            sc=float(max(1-ze[...,0].min(),ze[...,1].max()-1))
            moves.append((sc,float(h),float(L),zq,zB,zc))
        if not moves:
            events.append(dict(step=j,before=old,status='outside all certified derivative bounds'))
            break
        sc,h,l,zq,zB,zc=min(moves,key=lambda v:v[0])
        if sc>=old-1.e-9:
            events.append(dict(step=j,before=old,best=sc,status='no accepted nonlinear decrease'))
            break
        events.append(dict(step=j,before=old,after=sc,h=h,L=l,goal=float(lp.fun),rows=unique))
        q,B=zq,zB
        coeff.append(zc)
        checkpoint(coeff,events)
    return dict(steps=len(coeff),events=events),np.asarray(coeff),q,B


def main():
    from pathlib import Path
    path=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    src=np.load(path/'fixed-harmonic-class-complete-fourier-torus-log-density.npz')
    data=np.load(path/'complete-sparse-cartesian-torus-stations-and-shared-positive-tensor.npz')
    target=TargetChart(src['frequencies'],src['coefficients'],np.linalg.inv(src['H']),src['area'],src['normalizer'])
    # A low-frequency two-component map is added at each accepted step. The
    # density, fixed period form, and intrinsic curvature of the target persist.
    k=np.array([(i,j) for i in range(5) for j in range(-4,5) if i>0 or j>0],int)
    dst=out/'complete-positive-chart-of-the-curvature-controlled-harmonic-torus-target.npz'
    result=out/'actual-world-metric-spectral-pricing-after-global-target-chart-design.json'
    def checkpoint(c,e):
        np.savez_compressed(dst,chart_frequencies=k,chart_layers=np.asarray(c),
                            density_frequencies=src['frequencies'],density_coefficients=src['coefficients'],
                            H=src['H'],area=src['area'],normalizer=src['normalizer'])
        result.write_text(json.dumps(dict(history=e),indent=2)+'\n')
        print('actual marked torus intrinsic comparison chart',e[-1],flush=True)
    z=data['sites'];G=data['gram']
    summary,C,q,B=optimize_chart(target,G,z,k,checkpoint)
    checkpoint(list(C),summary['events'])
    w,v=dilation_spectrum(G,target.metric(q,B))
    summary.update(lo=float(w[...,0].min()),hi=float(w[...,1].max()),
                   first_label_count=len(z),phases=len(G),det_min_work=float(np.linalg.det(B).min()))
    summary['inverse_singular_value_lower_factors']=[]
    for c in C:
        p=1-rigorous_lipschitz(k,c)
        summary['inverse_singular_value_lower_factors'].append([p.numerator,p.denominator])
    result.write_text(json.dumps(summary,indent=2)+'\n')
    print('full world registered against one intrinsic target chart',summary['steps'],summary['lo'],summary['hi'],flush=True)


if __name__=='__main__':main()

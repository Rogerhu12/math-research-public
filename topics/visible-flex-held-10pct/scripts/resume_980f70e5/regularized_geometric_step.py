"""Fit fixed-metric strain in the actual two tangent directions and the surface normal, with common clamped ports."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import eigh,solve
from arc_port_jet import sha


def dot(x,y):return np.sum(x*y,axis=-1)


def frames(v,t,vv,vt,tt):
    a=np.cross(v,t);l=np.sqrt(dot(a,a));n=a/l[...,None]
    def dn(b):return (b-dot(n,b)[...,None]*n)/l[...,None]
    return (v,t,n),(vv,vt,dn(np.cross(vv,t)+np.cross(v,vt))),(vt,tt,dn(np.cross(vt,t)+np.cross(v,tt)))


def scalar_modes(theta,modes):
    idx=[(c,m) for c in range(3) for m in modes if c!=1 or m>0];freq=2*np.array([m for c,m in idx])
    sine=np.array([c==1 for c,m in idx]);angle=theta[:,None]*freq
    vals=np.where(sine,np.sin(angle),np.cos(angle))
    d=np.where(sine,np.cos(angle),-np.sin(angle))*freq
    return np.array([c for c,m in idx]),freq,vals,d


def strain(v,t,h,gr,ga):
    x=(v-ga[...,None]*t)/h[...,None];y=t/gr[...,None]
    a=dot(x,x)-1;b=dot(x,y);c=dot(y,y)-1
    return np.stack((a,b,c),-1),abs((a+c)/2)+np.hypot((a-c)/2,b)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('grid','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--radial',type=int,default=32);p.add_argument('--harmonics',default='0,1,2,3,4,5,6,7,8,9,10')
    p.add_argument('--stride',type=int,default=3);p.add_argument('--reg',type=float,default=1e-7)
    p.add_argument('--iterations',type=int,default=9);p.add_argument('--normal-scale',type=float,default=8.);p.add_argument('--edge-widths',default='')
    a=p.parse_args();rec=json.loads(a.grid.with_suffix('.json').read_bytes());assert rec['arrays']==sha(a.grid)
    with np.load(a.grid) as z:
        theta=z['theta'][:len(z['theta'])//4+1];k=z['knots']
        n=len(theta);g=z['target_Gram'][:n]
        v,t,vv,vt,tt=[z[name][:n] for name in ('source_s','source_theta','source_ss','source_st','source_tt')]
    h=np.sqrt(g[...,0]-g[...,1]**2/g[...,2]);gr=np.sqrt(g[...,2]);ga=g[...,1]/g[...,2]
    frame,fs,ft=frames(v,t,vv,vt,tt);normal=frame[2];base,Ebase=strain(v,t,h,gr,ga)
    modes=np.array([int(v) for v in a.harmonics.split(',')]);comp,freq,At,At1=scalar_modes(theta,modes)
    ms=len(comp);sc=np.where(comp==2,a.normal_scale,1.)
    R=np.linspace(k[0],k[-1],a.radial+1)
    if a.edge_widths:
        R=np.unique(np.r_[R,[k[-1]-float(v) for v in a.edge_widths.split(',')]])
        assert R[0]==k[0] and R[-1]==k[-1]
    knots=np.r_[np.repeat(R[0],5),R,np.repeat(R[-1],5)]
    bs=BSpline(knots,np.eye(len(knots)-6),5);B=bs(k)[:,3:-3];D=bs(k,1)[:,3:-3];nb=B.shape[1]
    # Include one real maximum from every radial block in addition to a uniform mesh.
    sel=np.unique(np.r_[0:len(k):a.stride,np.where(k>k[-1]-.12)[0],len(k)-1,[blk[np.argmax(Ebase[:,blk].max(axis=0))] for blk in np.array_split(np.arange(len(k)),a.radial*2)]])
    e=dot(v,v);cross=dot(v,t);gg=dot(t,t)
    c0=[(2*dot(v,vv),dot(vv,t)+dot(v,vt),2*dot(t,vt)),(2*dot(v,vt),dot(vt,t)+dot(v,tt),2*dot(t,tt)),(-2*dot(vv,normal),-2*dot(vt,normal),-2*dot(tt,normal))]
    zero=np.zeros_like(e)
    cs=[(2*e,cross,zero),(2*cross,gg,zero),(zero,zero,zero)]
    ct=[(zero,e,2*cross),(zero,cross,2*gg),(zero,zero,zero)]
    def orth(x,j):
        q,y,z=x;return np.stack(((q-2*ga[:,j]*y+ga[:,j]**2*z)/h[:,j]**2,(y-ga[:,j]*z)/(h[:,j]*gr[:,j]),z/gr[:,j]**2),axis=1)
    rows=[];nv=nb*ms
    for j in sel:
        active=np.where((B[j]!=0)|(D[j]!=0))[0]
        J=np.zeros((n,3,len(active),ms))
        for cc in range(3):
            selm=np.where(comp==cc)[0]
            a0,ds,dt=[orth(tuple(q[:,j] for q in mat[cc]),j) for mat in (c0,cs,ct)]
            for im in selm:
                core=At[:,im,None]*a0+At1[:,im,None]*dt
                J[:,:,:,im]=(core[:,:,None]*B[j,active]+(At[:,im,None]*ds)[:,:,None]*D[j,active])*sc[im]
        idx=(active[:,None]*ms+np.arange(ms)).ravel()
        rows.append((j,idx,J.reshape(n*3,len(idx))))
    def corrected(Q):
        scalar=[];sder=[];tder=[]
        for cc in range(3):
            ii=comp==cc
            scalar.append((At[:,ii]@Q[:,ii].T)@B.T)
            sder.append((At[:,ii]@Q[:,ii].T)@D.T)
            tder.append((At1[:,ii]@Q[:,ii].T)@B.T)
        ds=sum(sder[c][...,None]*frame[c]+scalar[c][...,None]*fs[c] for c in range(3))
        dt=sum(tder[c][...,None]*frame[c]+scalar[c][...,None]*ft[c] for c in range(3))
        return strain(v+ds,t+dt,h,gr,ga)
    Q0=np.zeros((nb,ms))
    best=Ebase.max();bestQ=Q0.copy();weights=np.ones_like(Ebase);hist=[]
    B0=base*1e6
    weight3=np.array([1.,np.sqrt(2),1.])
    for it in range(a.iterations):
        gram=np.zeros((nv,nv));rhs=np.zeros(nv)
        for j,idx,mat in rows:
            if not len(idx):continue
            w=(np.sqrt(weights[:,j])[:,None]*weight3).ravel()
            J=w[:,None]*mat;y=w*B0[:,j].ravel()
            gram[np.ix_(idx,idx)]+=J.T@J;rhs[idx]-=J.T@y
        ridge=a.reg*max(1.,np.mean(gram.diagonal()))
        dg=np.ones((nb,ms))
        derivative=np.max(abs(D),axis=0)[:,None]
        dg[:,comp==2]+=(derivative/32)**4+(freq[None,comp==2]/18)**4
        gram.flat[::nv+1]+=ridge*dg.ravel()
        q=(solve(gram,rhs,assume_a='pos').reshape(nb,ms)*sc)*1e-6
        for fac in (1.,.75,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625):
            trial=bestQ+fac*(q-bestQ)
            _,err=corrected(trial)
            if err.max()<best:best=float(err.max());bestQ=trial
        _,eq=corrected(q)
        _,measured=corrected(bestQ)
        exp=min(12.,2.+it*1.5)
        wnew=(measured/measured.max())**exp
        weights=.4*weights+.6*(.001+wnew)
        hist.append([it,float(eq.max()),best,float(np.max(abs(q))),ridge]);print(hist[-1],flush=True)
        out=a.out.with_suffix('.npz')
        with out.with_suffix('.tmp').open('wb') as f:
            np.savez_compressed(f,coeff=bestQ,knots=knots,components=comp,frequencies=freq,grid=rec['arrays'],
                                shoulder=rec['tensor'],best=best)
        out.with_suffix('.tmp').replace(out)
    result=dict(source=sha(Path(__file__)),grid=sha(a.grid),shoulder=rec['tensor'],fixed_target=rec['fixed_target'],
                raw=sha(out),variables=nv,original_grid=Ebase.max(),corrected_grid=best,radial=len(sel),angular=n,log=hist)
    a.out.write_text(json.dumps(result,indent=2)+'\n');print(result['corrected_grid'])

if __name__=='__main__':main()

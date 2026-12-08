"""Retain actual focal sites and material point pairs for geometry exchange on the three-Gram successor."""
from pathlib import Path
import json
import numpy as np
from registered_contacts import PhysicalState,contacts
from normal_density import Samples,inputs
from class_reserve import interp
from density_mob import Family
from free_density_world import local
from harmonic_world import grid

def contact_rows(ph,h,data,der=True):
    f=data['focal_sites'];b=data['ball_pairs'];d=data['diameter_pairs']
    z=np.vstack([f,b[:,:2],b[:,2:],d[:,:2],d[:,2:]])
    nf,nb,nd=len(f),len(b),len(d)
    o,T,L,dL,_=ph.linear(h);scale=np.sqrt(ph.ref.A/o.density.mean())
    s=Samples(ph.c,z,ph.n,ph.b);raw=s.field(h);W=scale*(raw@L.T)
    X=W[:,0];V=W[:,1:3];N=np.cross(V[:,0],V[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    G=V@V.swapaxes(-1,-2);iG=np.linalg.inv(G)
    W2=W[:,[3,4,4,5]].reshape(-1,2,2,3);B=np.einsum('pi,pabi->pab',N,W2)
    Q=np.linalg.inv(np.linalg.cholesky(G[:nf]))
    k,u=np.linalg.eigh(Q@B[:nf]@Q.swapaxes(-1,-2));j=np.argmax(abs(k),axis=1);idx=np.arange(nf);kap=k[idx,j]
    point=ph.r*abs(kap)
    def chord(start,count):
        i=np.arange(start,start+count);j=i+count
        delta=X[j]-X[i];return i,j,delta,np.sum(delta*delta,axis=1)
    i,j,y,d2=chord(nf,nb);nc=np.sum(N[i]*y,axis=1)
    ball=2*ph.r*abs(nc)/d2
    ii,jj,yd,di2=chord(nf+2*nb,nd);dist=np.sqrt(di2)/ph.cap
    vals=np.r_[point,ball,dist]
    if not der:return vals
    fa=o.density[...,None,None]*(o.inverse@o.T)/(o.density.mean()*o.density.size)
    ds=-.5*ph.deriv(fa,L,dL,T)
    dw=[]
    for m in range(6):
        pre=(s.basis.b[m].toarray()[:,:,None]*ph.n[None])@L.T
        dw.append(scale*(pre+np.einsum('aj,hij->ahi',raw[:,m],dL))+W[:,m,None]*ds[None,:,None])
    dw=np.stack(dw,axis=1)
    vn=np.einsum('pai,pahi->pah',np.broadcast_to(N[:,None],V.shape),dw[:,1:3])
    dn=-np.einsum('pah,pab,pbi->phi',vn,iG,V)
    vec=np.einsum('pji,pj->pi',Q,u[idx,:,np.argmax(abs(k),axis=1)])
    v2=np.einsum('pi,pj->pij',vec,vec)
    d2w=dw[:nf][:,[3,4,4,5]].reshape(nf,2,2,len(h),3)
    dk=np.einsum('pab,pabhi,pi->ph',v2,d2w,N[:nf])+np.einsum('pab,pabi,phi->ph',v2,W2[:nf],dn[:nf])
    dk-=2*kap[:,None]*np.einsum('pab,pahi,pbi->ph',v2,dw[:nf,1:3],V[:nf])
    dy=dw[j,0]-dw[i,0]
    dnc=np.einsum('phi,pi->ph',dn[i],y)+np.einsum('phi,pi->ph',dy,N[i])
    db=2*ph.r*np.sign(nc)[:,None]*dnc/d2[:,None]-2*ball[:,None]*np.einsum('pi,phi->ph',y,dy)/d2[:,None]
    dd=np.einsum('pi,phi->ph',yd,dw[jj,0]-dw[ii,0])/(ph.cap*np.sqrt(di2)[:,None])
    J=np.vstack([ph.r*np.sign(kap)[:,None]*dk,db,dd]);return vals,np.c_[J,np.zeros((len(J),2))]

def main():
    prev=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    src=np.load(prev/'all-three-physical-gram-gauss-newton-controls.npz')
    held=np.load(prev/'held-whole-three-gram-and-one-common-metric.npz')
    base=np.load(prev/'geometry-reserved-canonical-conformal-controls.npz')
    T,C,lam,cap=src['times'],src['coefficients'],float(src['diameter_scale']),float(src['reference_cap'])
    times=held['times'];g=held['geometry'];select=set([0.,1.])
    for axis in (0,1):
        best=[]
        for i in np.argsort(-g[:,axis]):
            t=float(times[i])
            if g[i,axis]<.992:break
            if not best or min(abs(t-x) for x in best)>.014:
                best.append(t);select.add(t)
            if len(best)>=8:break
    fam=Family(prev);ref=None;bank={};report=[];rng=np.random.default_rng(481037)
    for ix,t in enumerate(sorted(select)):
        v=local(C,T,t);ph,ref=inputs(fam,interp(t,base['times'],base['coeff']),t,(89,99),(37,41),grid(7,9).reshape(-1,2),cap,ref)
        ph.r=cap*lam/10;st=PhysicalState.make(ph,v[:-2],ph.r);data=contacts(st,(123,139),t in (0.,1.))
        vals,J=contact_rows(ph,v[:-2],data);nf=len(data['focal']);nb=len(data['ball'])
        wanted=np.r_[data['focal'],data['ball'],data['diameter']/cap]
        err=float(abs(vals-wanted).max());assert err<2.e-8
        if ix in (0,1,len(select)-1):
            direct=rng.normal(size=C.shape[1]-2);direct/=np.linalg.norm(direct);diff=[]
            for ep in (1.e-5,2.e-6):
                a=contact_rows(ph,v[:-2]+ep*direct,data,False);b=contact_rows(ph,v[:-2]-ep*direct,data,False)
                diff.append(float(np.max(abs(J[:,:-2]@direct-(a-b)/(2*ep)))))
            if min(diff)>5.e-5:raise ArithmeticError(('off-grid geometric derivative',diff))
        else:diff=[]
        row=dict(time=t,focal=float(vals[:nf].max()),ball=float(vals[nf:nf+nb].max()),
                 diameter=float(vals[nf+nb:].max()) if len(vals)>nf+nb else None,fd=diff,price_error=err)
        for key in ('focal_sites','ball_pairs','diameter_pairs'):bank[str(ix)+'_'+key]=data[key]
        report.append(row);print('actual off-grid material contacts',row,flush=True)
    np.savez_compressed(out/'three-gram-off-grid-exchange-constraints.npz',times=sorted(select),**bank)
    (out/'true-contact-derivatives-and-independent-prices.json').write_text(json.dumps(report))
if __name__=='__main__':main()

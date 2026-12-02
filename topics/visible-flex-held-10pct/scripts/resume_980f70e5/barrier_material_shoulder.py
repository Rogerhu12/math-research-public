"""Minimize the two-sided spectral-norm barrier of all actual physical Gram rows by a banded Newton step with scalar epigraph."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import solveh_banded
from arc_port_jet import sha
from geometric_gram_step import dot,frames,scalar_modes,strain


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('grid','shoulder','out'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--radial',type=int,default=125);p.add_argument('--harmonics',default='0,1,2,3,4,5,6,7,8')
    p.add_argument('--regularization',type=float,default=3e-7);p.add_argument('--rounds',type=int,default=14)
    p.add_argument('--stride',type=int,default=4);p.add_argument('--adaptive',type=float,default=.65)
    a=p.parse_args();rec=json.loads(a.grid.with_suffix('.json').read_bytes());assert rec['arrays']==sha(a.grid)
    with np.load(a.grid) as z:
        th=z['theta'] if 'quadrant_only' in z.files else z['theta'][:len(z['theta'])//4+1];k=z['knots'];n=len(th);g=z['target_Gram'][:n].copy()
        v,t,vv,vt,tt=[z[name][:n].copy() for name in ('source_s','source_theta','source_ss','source_st','source_tt')]
    h=np.sqrt(g[...,0]-g[...,1]**2/g[...,2]);gr=np.sqrt(g[...,2]);ga=g[...,1]/g[...,2];del g
    F,Fs,Ft=frames(v,t,vv,vt,tt)
    base,e0=strain(v,t,h,gr,ga)
    dens=(1-a.adaptive)+a.adaptive*np.sqrt(e0.max(axis=0)/e0.max())
    cumul=np.r_[0,np.cumsum((dens[1:]+dens[:-1])*.5*np.diff(k))]
    radi=np.interp(np.linspace(0,cumul[-1],a.radial+1),cumul,k)
    edge=np.array([.002,.004,.008,.016,.032,.065,.12,.20,.36,.55])
    radi=np.unique(np.r_[radi,k[-1]-edge]);kn=np.r_[np.repeat(k[0],5),radi,np.repeat(k[-1],5)]
    S=BSpline(kn,np.eye(len(kn)-6),5);D=S(k,1)[:,3:-3];B=S(k)[:,3:-3];nr=len(k);nb=B.shape[1]
    modes=np.array([int(j) for j in a.harmonics.split(',')]);comp,freq,_,_=scalar_modes(th,modes);ms=len(comp)
    assert sha(a.shoulder)==rec['tensor']
    with np.load(a.shoulder) as raw:
        end=raw['physical_end'].item();warp=raw['chart_warp'].item()
    u=np.clip(4*k/end-3,0.,1.);e=warp*(1-u**3*(10-15*u+6*u**2));ep=-120*warp*u**2*(1-u)**2/end
    phi=th[:,None]-.5*np.outer(np.sin(2*th),e);ps=-.5*np.outer(np.sin(2*th),ep);pt=1-np.outer(np.cos(2*th),e)
    def ang(block,ids):
        ph=phi[:,block,None]*freq[ids]
        if comp[ids][0]==1:return np.sin(ph),np.cos(ph)*freq[ids]
        return np.cos(ph),-np.sin(ph)*freq[ids]
    scales=np.where(comp==2,6.,1.);nv=ms*nb
    sel=np.unique(np.r_[0:nr:a.stride,nr-1,np.where(k>k[-1]-.09)[0],[blk[np.argmax(e0[:,blk].max(axis=0))] for blk in np.array_split(np.arange(nr),a.radial*2)]])
    Q=np.zeros((nb,ms));bestQ=Q.copy();best=float(e0.max());history=[];ridge0=a.regularization
    def actual(q):
        ds=np.zeros_like(v);dt=np.zeros_like(t)
        for c in range(3):
            cols=np.flatnonzero(comp==c);p0=B@q[:,cols];p1=D@q[:,cols]
            for j in range(0,nr,64):
                block=slice(j,min(j+64,nr));a0,a1=ang(block,cols)
                u=np.einsum('trm,rm->tr',a0,p0[block]);cp=np.einsum('trm,rm->tr',a1,p0[block])
                us=np.einsum('trm,rm->tr',a0,p1[block])+ps[:,block]*cp;ut=pt[:,block]*cp
                ds[:,block]+=us[...,None]*F[c][:,block]+u[...,None]*Fs[c][:,block]
                dt[:,block]+=ut[...,None]*F[c][:,block]+u[...,None]*Ft[c][:,block]
        V=v+ds;T=t+dt;res,err=strain(V,T,h,gr,ga)
        return V,T,res,err
    rho=np.array([np.max(abs(D),axis=0)]).T
    penal=np.ones((nb,ms));penal[:,comp==2]+=(rho/55)**2+(freq[None,comp==2]/25)**2
    eig=lambda e: ((e[...,0]+e[...,2])*.5+np.sqrt(((e[...,0]-e[...,2])*.5)**2+e[...,1]**2),
                   (e[...,0]+e[...,2])*.5-np.sqrt(((e[...,0]-e[...,2])*.5)**2+e[...,1]**2))
    tau=float(1e6*e0.max()*1.30+.001);sel=np.arange(nr);ns=n*nr
    for it in range(a.rounds):
        V,T,res,err=actual(Q);vals=eig(res*1e6)
        vx=(V-ga[...,None]*T)/h[...,None];tx=T/gr[...,None]
        aa,bb,cc=np.moveaxis(res,-1,0);angle=.5*np.arctan2(2*bb,aa-cc);cs=np.cos(angle);sn=np.sin(angle)
        directs=(np.stack((cs*cs,2*cs*sn,sn*sn),-1),np.stack((sn*sn,-2*cs*sn,cs*cs),-1),np.stack((-cs*sn,cs*cs-sn*sn,cs*sn),-1))
        lam=max(2e-7,.009*.63**(it//2));mu=lam/ns
        im=[1/(tau-e) for e in vals];ip=[1/(tau+e) for e in vals]
        assert min(v.min() for v in im+ip)>0
        weights=[mu*(im[i]**2+ip[i]**2) for i in range(2)]+[2*mu*(im[0]*im[1]+ip[0]*ip[1])]
        cross=[mu*(-im[i]**2+ip[i]**2) for i in range(2)]
        grads=[mu*(im[i]-ip[i]) for i in range(2)]
        tgrad=1-mu*sum(v.sum() for v in im+ip);thess=weights[0].sum()+weights[1].sum()
        band=np.zeros((6*ms,nv));gradient=np.zeros(nv);tc=np.zeros(nv)
        for j in sel:
            active=np.flatnonzero((B[j]!=0)|(D[j]!=0))
            if not len(active):continue
            vv0=vx[:,j];tt0=tx[:,j];hh=h[:,j];rr=gr[:,j];gg=ga[:,j]
            J=np.empty((n,3,len(active),ms))
            for c in range(3):
                ids=np.flatnonzero(comp==c);a0,a1=ang(j,ids);AC=a0[...,None];AT=(a1*pt[:,j,None])[...,None];AS=(a1*ps[:,j,None])[...,None]
                U=F[c][:,j,None,:];US=Fs[c][:,j,None,:];UT=Ft[c][:,j,None,:]
                t0=(AT*U+AC*UT)/rr[:,None,None];ss=AC*U/hh[:,None,None]
                u0=(AS*U+AC*US-gg[:,None,None]*(AT*U+AC*UT))/hh[:,None,None]
                vcore=np.stack((2*dot(vv0[:,None,:],u0),dot(vv0[:,None,:],t0)+dot(tt0[:,None,:],u0),2*dot(tt0[:,None,:],t0)),1)
                vder=np.stack((2*dot(vv0[:,None,:],ss),dot(tt0[:,None,:],ss),np.zeros((n,len(ids)))),1)
                temp=(vcore[:,:,None,:]*B[j,active][None,None,:,None]+vder[:,:,None,:]*D[j,active][None,None,:,None])*scales[ids]
                J[:,:,:,ids]=temp
            idx=(active[:,None]*ms+np.arange(ms)).ravel();raw=J.reshape(n,3,len(idx))
            G=np.zeros((len(idx),len(idx)))
            for i in range(3):
                vv=np.einsum('tc,tcj->tj',directs[i][:,j],raw)
                G+=vv.T@(weights[i][:,j,None]*vv)
                if i<2:
                    gradient[idx]+=vv.T@grads[i][:,j];tc[idx]+=vv.T@cross[i][:,j]
            for u,index in enumerate(idx):band[idx[u:]-index,index]+=G[u:,u]
        ridge=a.regularization*max(1.,np.mean(band[0]));band[0]+=ridge*penal.ravel()
        mat=solveh_banded(band,np.stack((gradient,tc),axis=1),lower=True,overwrite_ab=True,check_finite=False)
        schur=thess-tc@mat[:,1];assert schur>0
        dtau=(-tgrad+tc@mat[:,0])/schur
        dq=(-mat[:,0]-mat[:,1]*dtau).reshape(nb,ms)*scales*1e-6
        def objective(v,t):
            if min((t-abs(z)).min() for z in v)<=0:return np.inf
            return t-mu*sum(np.log(t*t-z*z).sum() for z in v)
        score=objective(vals,tau)
        for step in (1.,.8,.6,.4,.25,.15,.08,.04,.02,.01,.005,.002,.001):
            q1=Q+step*dq;t1=tau+step*dtau
            _,_,res1,e1=actual(q1);v1=eig(res1*1e6);o1=objective(v1,t1)
            if e1.max()<best:best=float(e1.max());bestQ=q1.copy()
            if o1<score:
                Q=q1;tau=t1;break
        history.append([it,float(err.max()),best,tau,lam,float(schur),ridge]);print(history[-1],flush=True)
        out=a.out.with_suffix('.npz')
        with out.with_suffix('.tmp').open('wb') as f:
            np.savez_compressed(f,coeff=bestQ,knots=kn,components=comp,frequencies=freq,grid=rec['arrays'],shoulder=rec['tensor'],best=best,physical_modes=True)
        out.with_suffix('.tmp').replace(out)
    a.out.write_text(json.dumps(dict(source=sha(Path(__file__)),shape=rec['tensor'],grid=sha(a.grid),fixed=rec['fixed_target'],
                                   initial=float(e0.max()),best=best,raw=sha(out),variables=nv,radial_samples=len(sel),history=history),indent=2)+'\n')
if __name__=='__main__':main()

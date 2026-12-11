"""Fit true time-dependent Cartesian fields on the complement of the prescribed rolling patch."""
from pathlib import Path
import json
import sys

import numpy as np
from r940_move_the_entire_free_material_sphere_by_a_positive_flow_and_carry_the_physical_offsets import (
    AccurateSpatial, GlobalFlow, frames, gate_move, load_single, update
)


def sphere_grid(size, offset):
    j = np.arange(size) + .5
    z = 1 - 2*j/size
    u = (j+offset) * np.pi*(3-np.sqrt(5)) + offset
    r = np.sqrt(1-z*z)
    return np.column_stack([r*np.cos(u),z,r*np.sin(u)])


def correction_basis(v, flow, centers, widths):
    frame = frames(v)
    m, dm, good, *_ = flow.chart(v)
    gate = np.ones(len(v))
    dgate = np.zeros((len(v),2))
    eta, grad = flow.mask(m[good])
    gate[good] -= eta
    dgate[good] = -(grad[:, None] @ dm[good] @ frame[good])[:,0]
    # Each polynomial bump and its spatial two-jet vanish at its boundary.
    s = 1 - np.sum((v[:,None,:]-centers[None,:,:])**2,axis=2)/widths**2
    h = np.maximum(s,0.)
    d = 2*np.einsum("ki,nij->nkj",centers,frame)/(widths[None,:,None]**2)
    return gate[:,None]*h**4, gate[:,None,None]*4*h[:,:,None]**3*d + dgate[:,None,:]*h[:,:,None]**4


def uncorrected(v, w, pg, flow, times, rate_steps, entries):
    e = frames(v)
    m,dm,ok,*_ = flow.chart(v)
    points=[]; derivatives=[]; checks=[]
    for t,(z,D) in zip(times,flow.advance(v,times,rate_steps)):
        src=AccurateSpatial(w,pg,t)
        X,_,_,A=src.radial(z)
        A=A@D
        f,df=src.graph(m[ok])
        X[ok]+=f
        A[ok]+=df@dm[ok]
        X,A=gate_move(X,A,t)
        X,A=update(X,A,t,entries)
        points.append(X); derivatives.append(A@e); checks.append(src.last_res<1e-7)
    return np.array(points),np.array(derivatives),np.array(checks).all(axis=0)


def spectral(X,A,norm,psi,dpsi,r):
    B=A@norm
    u,s,vh=np.linalg.svd(B,full_matrices=False)
    residual=2*np.log(s)
    N=np.cross(A[...,0],A[...,1])
    N/=np.linalg.norm(N,axis=1)[:,None]
    d=X[None,:,:]-X[:,None,:]
    d2=np.sum(d*d,axis=2)
    q=2*r*np.einsum("ni,nji->nj",N,d)/np.where(d2>1e-9,d2,np.inf)
    return residual,q,(u,s,vh,N,d,d2)


def interpolate_coefficients(t,times,coeff):
    # A genuine continuous, spatially C2 film at every intermediate time.
    j=int(np.clip(np.searchsorted(times,t,side='right')-1,0,len(times)-2))
    u=np.clip((t-times[j])/(times[j+1]-times[j]),0.,1.)
    w=u**3*(10+u*(-15+6*u))
    return (1-w)*coeff[j]+w*coeff[j+1]


def statistics(res,q):
    return dict(min_ratio=float(np.exp(res.min())),max_ratio=float(np.exp(res.max())),
                peak=float(np.max(np.abs(np.exp(res)-1))),sup_log=float(np.max(abs(res))),
                squared_log=float(np.mean(res**2)),two_foot=float(np.max(abs(q))))


def fit(X0,A0,norm,psi,dpsi,coeff,training,cfg):
    r=cfg['tube_radius']
    def evaluate(c,enabled):
        X=X0[enabled]+psi[enabled]@c
        A=A0[enabled]+np.einsum("nki,kj->nji",dpsi[enabled],c)
        return (X,A,*spectral(X,A,norm[enabled],psi[enabled],dpsi[enabled],r))

    def merit(res,q):
        # Keep both eigenvalues, including the compression end, and price contact over all sampled ordered feet.
        top=np.sort(np.abs(res).ravel())[-30:]
        return np.mean(top**2)+.35*np.mean(res**2)+cfg['contact_weight']*max(0.,np.max(abs(q))-1.0002)**2

    path=[]
    for it in range(cfg['steps']):
        X,A,res,q,data=evaluate(coeff,training)
        u,s,vh,N,d,d2=data
        v=vh.transpose(0,2,1)
        H=(dpsi[training]@norm[training])@v
        J=(2*np.einsum("nki,nji->nikj",H,u)/s[:,:,None,None]).reshape(-1,coeff.size)
        y=res.ravel()
        weight=np.sqrt(.35/len(y)+1./30*(abs(y)>=np.partition(abs(y),-30)[-30]))
        J=weight[:,None]*J; rhs=weight*y
        ind=np.unravel_index(np.argsort(-abs(q).ravel())[:cfg['feet']],q.shape)
        i,j=ind; k=np.abs(q[i,j])>.978; i,j=i[k],j[k]
        if len(i):
            chord=d[i,j];dn=d2[i,j]
            dv=psi[training][j]-psi[training][i]
            correction=np.einsum('nki,ni->nk',dpsi[training][i],(np.linalg.pinv(A[i])@chord[:,:,None])[:,:,0])
            L=(2*r/dn)[:,None,None]*(np.einsum('nk,nj->nkj',dv-correction,N[i])-
                np.einsum('nk,nj->nkj',dv,(q[i,j]/r)[:,None]*chord))
            sign=np.sign(q[i,j]); factor=np.sqrt(cfg['contact_weight']/len(i))
            J=np.vstack([J,factor*sign[:,None]*L.reshape(len(i),-1)])
            rhs=np.r_[rhs,factor*(abs(q[i,j])-.978)]
        J=np.vstack([J,np.sqrt(cfg['ridge'])*np.eye(coeff.size)])
        rhs=np.r_[rhs,np.zeros(coeff.size)]
        step=np.linalg.lstsq(J,-rhs,rcond=1.e-9)[0].reshape(coeff.shape)
        change=max(np.linalg.norm(psi[training]@step,axis=1).max(),1.e-10)
        step*=min(1.,cfg['trust']/change)
        best=merit(res,q)
        for multiplier in [1.,.5,.25,.125,.0625,.03125]:
            proposal=coeff+multiplier*step
            _,_,rr,qq,_=evaluate(proposal,training)
            if merit(rr,qq)<best-1.e-9 and np.max(abs(qq))<=max(1.001,np.max(abs(q))+.0003):
                coeff=proposal
                path.append(dict(iteration=it+1,multiplier=multiplier,**statistics(rr,qq)))
                break
        else:
            break
    return coeff,path


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    p4=Path(sys.argv[2]); pflow=Path(sys.argv[3]); ws=json.loads(Path(sys.argv[4]).read_text())['waists']
    pg=load_single(sys.argv[5]);out=Path(sys.argv[6]);out.mkdir(parents=True,exist_ok=True)
    prev=json.loads((p4/'changed/entire-physical-correction.json').read_text())
    entries=[(np.array(d['center']),d['radius'],np.array(d['matrix']),np.array(d['shift'])) for d in prev['entries']]
    rows=json.loads((pflow/'actual-global-flows.json').read_text())
    baseidx=min((j for j,x in enumerate(rows) if x['physical']==0),
                key=lambda j:(rows[j]['checked']<rows[j]['total']*.98,rows[j]['log_peak']))
    record=rows[baseidx]
    base=np.load(pflow/('last-registered-%d.npz'%(baseidx+1)))
    vtrain=base['v'];p=base['positions'];a=base['differentials']; times=base['times']
    assert p.shape[1]==len(vtrain) and a.shape[-2:]==(3,2)
    flow=GlobalFlow(ws[pg['waist']],pg,*record['flow'])
    vv=sphere_grid(cfg['verification'],.39)
    pv,av,gv=uncorrected(vv,ws[pg['waist']],pg,flow,times,cfg['flow_steps'],entries)
    valid=np.r_[base['valid'],gv];training=np.r_[np.ones(len(vtrain),bool),np.zeros(len(vv),bool)][valid]
    points=np.concatenate([p,pv],axis=1)[:,valid]
    jets=np.concatenate([a,av],axis=1)[:,valid];v=np.vstack([vtrain,vv])[valid]
    nm=np.linalg.inv(np.linalg.qr(jets[0])[1]); B=jets@nm
    eig=np.linalg.svd(B,compute_uv=False)
    candidates=np.where(training)[0][np.argsort(-np.max(abs(np.log(eig[:,training])),axis=(0,2)))]
    centers=list(sphere_grid(cfg['fixed'],.19)); widths=[cfg['broad']]*len(centers)
    chosen=[]
    for i in candidates:
        if all(np.linalg.norm(v[i]-w)>.18 for w in chosen):
            chosen.append(v[i]);centers.append(v[i]);widths.append(cfg['local'])
            if len(chosen)>=cfg['additional']:break
    centers=np.array(centers);widths=np.array(widths)
    psi,dpsi=correction_basis(v,flow,centers,widths)
    cs=np.zeros((len(times),len(centers),3));results=[]
    for j,t in enumerate(times):
        baseline=statistics(*spectral(points[j],jets[j],nm,psi,dpsi,cfg['tube_radius'])[:2])
        if j:
            cs[j],path=fit(points[j],jets[j],nm,psi,dpsi,cs[j],training,cfg)
        else:path=[]
        X=points[j]+psi@cs[j];A=jets[j]+np.einsum('nki,kj->nji',dpsi,cs[j])
        res,q,_=spectral(X,A,nm,psi,dpsi,cfg['tube_radius'])
        _,qi,_=spectral(X[~training],A[~training],nm[~training],psi[~training],dpsi[~training],cfg['tube_radius'])
        row=dict(t=float(t),accepted=len(path),baseline=baseline,full=statistics(res,q),
                 independent=statistics(res[~training],qi),max_physical_change=float(np.max(np.linalg.norm(X-points[j],axis=1))),history=path)
        results.append(row);print(json.dumps({k:x for k,x in row.items() if k!='history'}),flush=True)
        np.savez_compressed(out/'actual-free-sphere-coefficients.npz',coefficients=cs,times=times,centers=centers,widths=widths)
    # New foot directions and new intermediate phases, recomputed on the full physical map.
    vm=sphere_grid(cfg['intermediate'],.731)
    mids=(times[1:]+times[:-1])/2
    xm,am,okm=uncorrected(vm,ws[pg['waist']],pg,flow,np.r_[0.,mids],cfg['flow_steps'],entries)
    vm=vm[okm];xm=xm[:,okm];am=am[:,okm]
    PM,DM=correction_basis(vm,flow,centers,widths)
    IM=np.linalg.inv(np.linalg.qr(am[0])[1])
    intermediate=[]
    for j,t in enumerate(mids,1):
        coef=interpolate_coefficients(t,times,cs)
        Y=xm[j]+PM@coef;A=am[j]+np.einsum('nki,kj->nji',DM,coef)
        res,q,_=spectral(Y,A,IM,PM,DM,cfg['tube_radius'])
        row=dict(t=float(t),valid=len(vm),baseline=statistics(*spectral(xm[j],am[j],IM,PM,DM,cfg['tube_radius'])[:2]),full=statistics(res,q))
        intermediate.append(row);print('intermediate '+json.dumps(row),flush=True)
    (out/'actual-intermediate-phases.json').write_text(json.dumps(intermediate,indent=2))
    (out/'actual-physical-steps.json').write_text(json.dumps(dict(source=record,training=int(training.sum()),independent=int((~training).sum()),rows=results),indent=2))
if __name__=='__main__':main()

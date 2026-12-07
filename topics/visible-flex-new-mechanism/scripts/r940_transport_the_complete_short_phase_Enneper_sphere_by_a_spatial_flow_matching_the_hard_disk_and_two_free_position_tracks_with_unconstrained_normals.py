"""Transport a complete surface by one ambient flow with a native disk and two free position tracks.

A world reference six-jet consists of X, X1, X2, X11, X12, X22 in the
same local coordinates at every time. No time slice is projected or relabeled.
"""
import hashlib
import io
import json
import sys
import time
import zipfile
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree, distance
import address as ad


def rotation(t):
    c,s=np.cos(t),np.sin(t)
    return np.array([[c,-s,0.],[s,c,0.],[0.,0.,1.]])


def cross_matrix(w):
    x,y,z=w
    return np.array([[0.,-z,y],[z,0.,-x],[-y,x,0.]])


Z=cross_matrix([0.,0.,1.])


class Tracks:
    def __init__(self,data):
        self.times=data['times']
        self.x=data['position_targets']
        self.n=data['normal_targets']
        assert np.min(np.linalg.norm(self.n[:-1]+self.n[1:],axis=2))>.05
        centers=np.concatenate([self.at(j,z)[0] for j in range(6)
                                for z in np.linspace(0,1,101)])
        widths=[(.80,.86),(.61,.68),(.44,.50),(.30,.36),(.19,.24),(.12,.15),(.07,.08),(.025,.03),(.005,.008)]
        self.width_scan=[]
        for a,b in widths:
            mx=float(ad.address(centers,a,b)[0].v.max())
            self.width_scan.append((a,b,mx))
            if mx<.60:
                self.width=(a,b)
                break
        else:
            raise ValueError(('free track enters the hard plateau',self.width_scan))

    def at(self,j,z):
        dt=self.times[j+1]-self.times[j]
        t=self.times[j]+z*dt
        pos=(1-z)*self.x[j]+z*self.x[j+1]
        vel=(self.x[j+1]-self.x[j])/dt
        blend=(1-z)*self.n[j]+z*self.n[j+1]
        d=(self.n[j+1]-self.n[j])/dt
        mag=np.linalg.norm(blend,axis=1)
        direction=blend/mag[:,None]
        nd=(d-direction*np.einsum('ni,ni->n',direction,d)[:,None])/mag[:,None]
        R=rotation(t)
        return (pos@R.T,(vel+pos@Z.T)@R.T,direction@R.T,(nd+direction@Z.T)@R.T)

    def parameters(self,j,z):
        centers,vel,N,ndot=self.at(j,z)
        K,_,*hard=ad.address(centers,*self.width)
        H=np.stack([h.v for h in hard],axis=1)
        assert K.v.max()<.75
        free=(vel-K.v[:,None]*H)/(1-K.v[:,None])
        chord=centers[1]-centers[0]
        length=np.linalg.norm(chord)
        e=chord/length
        dv=(free[1]-free[0])/length
        a=np.dot(dv,e)
        B=a*np.outer(e,e)+cross_matrix(np.cross(e,dv))
        assert np.linalg.norm(B@chord+free[0]-free[1])<2e-10
        return centers[0],free[0],B

    def field(self,x,param):
        center,base,B=param
        y=ad.Jet.coords(x)
        d=[v-c for v,c in zip(y,center)]
        K,_,*hard=ad.address(x,*self.width)
        fields=[]
        for k in range(3):
            free=base[k]+sum(di*b for di,b in zip(d,B[k]))
            fields.append(free+K*(hard[k]-free))
        return (np.stack([a.v for a in fields],axis=1),
                np.stack([a.g for a in fields],axis=1),
                np.stack([a.H for a in fields],axis=1))



def rhs(W,tracks,param):
    V,J,H=tracks.field(W[:,0],param)
    out=np.empty_like(W)
    out[:,0]=V
    out[:,1:]=np.einsum('nij,nkj->nki',J,W[:,1:])
    for outslot,a,b in ((3,1,1),(4,1,2),(5,2,2)):
        out[:,outslot]+=np.einsum('nijk,nj,nk->ni',H,W[:,a],W[:,b])
    return out


def integrate(W0,tr,steps,progress=False):
    W=W0.copy()
    result=[W.copy()]
    for j,dt in enumerate(np.diff(tr.times)):
        h=dt/steps
        pars=[tr.parameters(j,k/(2*steps)) for k in range(2*steps+1)]
        for k in range(steps):
            a=rhs(W,tr,pars[2*k])
            b=rhs(W+h*a/2,tr,pars[2*k+1])
            c=rhs(W+h*b/2,tr,pars[2*k+1])
            d=rhs(W+h*c,tr,pars[2*k+2])
            W+=h/6*(a+2*b+2*c+d)
        result.append(W@rotation(-tr.times[j+1]).T)
        if progress:
            print('WHOLE_SHORT_PHASE',j+1,steps,len(W),flush=True)
    return np.stack(result)


def hard_expected(ab,t):
    R=rotation(t)
    abt=ab@R[:2,:2].T
    raw=ad.hard_native(abt[:,0],abt[:,1])@R
    J=R[:2,:2]
    T=np.einsum('nak,ai->nik',raw[:,1:3],J)
    H=raw[:,[3,4,4,5]].reshape(-1,2,2,3)
    H=np.einsum('nabk,ai,bj->nijk',H,J,J)
    w=np.stack([raw[:,0],T[:,0],T[:,1],H[:,0,0],H[:,0,1],H[:,1,1]],axis=1)
    return ad.tangent_gauge(w)[0]


def metrics(W):
    T=W[:,:,1:3]
    G=T@np.swapaxes(T,-1,-2)
    N=np.cross(T[:,:,0],T[:,:,1])
    area=np.linalg.norm(N,axis=-1)
    N=N/np.maximum(area,1e-290)[:,:,None]
    H=np.einsum('tni,tnki->tnk',N,W[:,:,3:])
    H=H[:,:,[0,1,1,2]].reshape(G.shape)
    ev,V=np.linalg.eigh(G)
    I=(V*(1/np.sqrt(np.maximum(ev,1e-40)))[:,:,None,:])@np.swapaxes(V,-1,-2)
    K=np.linalg.eigvalsh(I@H@I)
    M=G.mean(axis=0)
    e,v=np.linalg.eigh(M)
    inv=(v*(1/np.sqrt(np.maximum(e,1e-40)))[:,None,:])@np.swapaxes(v,-1,-2)
    relative=np.linalg.eigvalsh(inv[None]@G@inv[None])
    return G,N,K,area,relative


def report(W,indices,r):
    V=W[:,indices]
    G,N,K,area,relative=metrics(V)
    rows=[]
    for t,w in enumerate(V):
        x=w[:,0]
        inner=x-r*N[t]
        # The world normals of analytic hard and implicit reference agree on the native disk.
        tree=cKDTree(x)
        plus=tree.query(x+r*N[t])[0]
        minus=tree.query(inner)[0]
        opposed=cKDTree(inner).query(x+r*N[t])[0]
        rows.append(dict(time_slot=t,points=len(x),gram=float(np.max(np.abs(np.linalg.eigvalsh(G[t])-1))),
          mean_gram=float(np.max(np.abs(relative[t]-1))),kappa=[float(K[t].min()),float(K[t].max())],
          area_weight_range=[float(area[t].min()),float(area[t].max())],
          inside_diameter=float(np.max(distance.pdist(inner)))+2*r,
          diameter=float(np.max(distance.pdist(x))),normal_ball=[float(plus.min()),float(minus.min())],opposed_centers=float(opposed.min())))
    return rows


def main():
    t0=time.monotonic()
    raw=Path('reference.zip').read_bytes()
    assert hashlib.sha256(raw).hexdigest()=='4ba5f775a7143b334185c8fe250adc5510c6e6793b770d49ec2ebe8b0b0d880f'
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        key=next(n for n in z.namelist() if n.endswith('fixed-relative-34355-whole-world-and-short-phase-material.npz'))
        data=np.load(io.BytesIO(z.read(key)),allow_pickle=False)
    tr=Tracks(data)
    free=data['all_reference_six']
    hard=data['original_exact_hard_six']
    n=len(free)
    ids=np.unique(np.r_[np.arange(0,n,max(1,n//95)),[n-2,n-1]])
    hi=np.arange(0,len(hard),max(1,len(hard)//90))
    probe=np.concatenate([free[ids],hard[hi]])
    true_hard=np.stack([hard_expected(data['original_exact_hard_cartesian'][hi],t) for t in tr.times])
    results=[]
    previous=None
    for steps in (8,16,32,64,128):
        Y=integrate(probe,tr,steps)
        mh=np.linalg.norm(Y[:,len(ids):]-true_hard,axis=-1).max(axis=(0,1))
        discrepancy=None if previous is None else np.linalg.norm(Y-previous,axis=-1).max(axis=(0,1))
        X,N=Y[:,len(ids)-2:len(ids),0],metrics(Y[:,len(ids)-2:len(ids)])[1]
        xe=float(np.linalg.norm(X-tr.x,axis=-1).max())
        ne=float(np.linalg.norm(N-tr.n,axis=-1).max())
        results.append(dict(steps=steps,hard=mh.tolist(),xyz=xe,normal=ne,independent_step_difference=None if discrepancy is None else discrepancy.tolist()))
        print('TRUE_TWO_JET_RATE',json.dumps(results[-1]),flush=True)
        if previous is not None and mh.max()<2e-7 and xe<2e-6 and discrepancy[0]<.001:
            break
        previous=Y
    out=Path('result');out.mkdir(exist_ok=True)
    (out/'integration.json').write_text(json.dumps(dict(widths=tr.width_scan,rate=results),indent=2)+'\n')
    # Keep all hard stations for an analytic angle check and both complete source layouts.
    # The work is chunked to avoid large temporary differentiated cutoff arrays.
    pieces=[]
    W0=np.concatenate([free,hard])
    for i in range(0,len(W0),1450):
        pieces.append(integrate(W0[i:i+1450],tr,steps,True))
    W=np.concatenate(pieces,axis=1)
    htrue=np.stack([hard_expected(data['original_exact_hard_cartesian'],t) for t in tr.times])
    herr=np.linalg.norm(W[:,n:]-htrue,axis=-1).max(axis=(0,1))
    cg=np.unique(np.r_[data['coarse_ids'],[n-2,n-1],np.arange(n,len(W0),2)])
    held=np.unique(np.r_[data['independent_ids'],[n-2,n-1],np.arange(n,len(W0))])
    r=.435
    reps=[report(W,s,r) for s in (cg,held)]
    G,N,K,area,M=metrics(W)
    S=np.linalg.norm(W[:,n-1,0]-W[:,n-2,0],axis=-1)
    macro=np.abs(S-S[0])/2
    pos=np.linalg.norm(W[:,n-2:n,0]-tr.x,axis=-1)
    nor=np.linalg.norm(N[:,n-2:n]-tr.n,axis=-1)
    pursuit=[]
    for slot in range(len(tr.times)):
        pair=W[slot,n-2:n,0]
        normals=N[slot,n-2:n]
        row=[]
        for p in (0,1):
            delta=pair[1-p]-pair[p]
            tang=delta-np.dot(delta,normals[p])*normals[p]
            tangent=tang/max(np.linalg.norm(tang),1e-30)
            radius_grid=np.linspace(0,.6,201)
            end_upper=np.linalg.norm(delta-radius_grid[:,None]*tangent,axis=1)+radius_grid**2/(2*r)
            best=np.argmin(end_upper)
            low_intrinsic=(S[0]*np.sqrt((1-1e-6)/(1+1e-6))-radius_grid[best])
            row.append(dict(ordered=p,walk=float(radius_grid[best]),upper=float(end_upper[best]),lower_intrinsic=float(low_intrinsic),
              required_outer=2*r if low_intrinsic>=np.pi*r else 2*r*np.sin(low_intrinsic/(2*r))))
        pursuit.append(row)
    np.savez_compressed(out/'seven-time-whole-34355-short-phase-ambient-flow.npz',W=W,G=G,N=N,K=K,area=area,
      relative_to_mean=M,source_six=W0,coarse=cg,held=held,mark_indices=[n-2,n-1],hard_start=n,
      native_hard_ab=data['original_exact_hard_cartesian'],times=tr.times,targets=tr.x,target_normals=tr.n,
      widths=tr.width,steps=steps,macro_lower=macro,mark_position_error=pos,mark_normal_error=nor)
    summ=dict(seconds=time.monotonic()-t0,independent_rate=results,width_scan=tr.width_scan,steps=steps,
      analytic_hard_error=herr.tolist(),marks_xyz=float(pos.max()),marks_normal=float(nor.max()),
      macro_lower=macro.tolist(),two_point_tangent_pursuit=pursuit,track_normals='diagnostic difference only; no normal is prescribed',metrics=reps,reference_initial_focal=float(np.max(abs(K[0]))),
      all_shapes='explicit fixed implicit reference; complete hard native disk has its own exact six jets',
      continuous_source_initial_shape='the same ambient map also restricts to the separately certified relative C2 starting sphere; its jets are not substituted by this numerical reference')
    (out/'summary.json').write_text(json.dumps(summ,indent=2)+'\n')
    print('REAL_SEVEN_SHORT_PHASE_RETURN',json.dumps(summ),flush=True)

if __name__=='__main__':
    main()

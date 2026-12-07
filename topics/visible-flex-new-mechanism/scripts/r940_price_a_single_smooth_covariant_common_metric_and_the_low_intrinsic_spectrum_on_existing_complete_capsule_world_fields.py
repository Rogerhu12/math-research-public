"""Compare all actual phase pairs, exhibit smooth common metric candidates and read low intrinsic Ritz values."""
from pathlib import Path
from itertools import combinations
import json,time
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh
from scipy.interpolate import RegularGridInterpolator
def pair(A,B):
    a=A[...,0,0];b=A[...,0,1];c=A[...,1,1]
    e=B[...,0,0];f=B[...,0,1];g=B[...,1,1]
    da=a*c-b*b;db=e*g-f*f;prod=db/da
    tr=(c*e-2*b*f+a*g)/da
    top=(tr+np.sqrt(np.maximum(0.,tr*tr-4*prod)))/2
    low=prod/top
    return np.stack([low,top],axis=-1),prod,tr
def assemble(g,keep,powers):
    m,n=g.shape[:2];lower=np.zeros(n);phase=np.zeros((n,2),dtype=np.int16)
    norm=np.zeros((len(powers),n));total=np.zeros((len(powers),n,2,2));wg=np.zeros((m,m))
    for i,j in combinations(range(m),2):
        ev,r,tr=pair(g[i],g[j]);L=np.log(ev);v=np.max(abs(L),axis=-1)
        f=v>lower;lower=np.maximum(v,lower);phase[f]=[i,j];wg[i,j]=v.max()
        if i not in keep or j not in keep:continue
        sr=np.sqrt(r)
        mid=(g[j]+sr[:,None,None]*g[i])/np.sqrt(tr+2*sr)[:,None,None]
        for k,p in enumerate(powers):
            w=np.cosh(p*L).sum(axis=-1)
            norm[k]+=w;total[k]+=w[:,None,None]*mid
    return total/norm[:,:,None,None],lower,phase,wg
def cal(g,y,keep,p):
    ev=pair(y[None],g)[0]
    # Trace powers are analytic symmetric functions of a positive definite matrix, also at repeated eigenvalues.
    a=(np.mean(ev[keep]**p,axis=(0,2)))**(1/p)
    b=(np.mean(ev[keep]**(-p),axis=(0,2)))**(-1/p)
    metric=y*((a+b)/2)[:,None,None]
    vals=pair(metric[None],g)[0]
    return metric,vals
def R(w):return [float(w.min()),float(w.max())]
def total(w,p):return float(abs(w[p]-1).max())
def ritz(x,u,g,Nx,Nu):
    # Integrate a reconstruction of the recorded metric. The additional spatial meshes do not create new physical jets.
    a=len(x);b=len(u);gg=g.reshape(a,b,2,2).copy();f=np.sin(np.pi*x)
    gg[:,:,0,1]/=f[:,None];gg[:,:,1,0]/=f[:,None];gg[:,:,1,1]/=f[:,None]**2
    xx=np.r_[0,x,1];uu=np.r_[u[-1]-1,u,u[0]+1];q=np.concatenate([gg[:1],gg,gg[-1:]],axis=0)
    q=np.concatenate([q[:,-1:],q,q[:,:1]],axis=1)
    interp=RegularGridInterpolator((xx,uu),q)
    ix,iu=np.meshgrid(np.arange(Nx),np.arange(Nu),indexing='ij');ix=ix.ravel();iu=iu.ravel()
    def node(i,j):
        return np.where(i==0,0,np.where(i==Nx,1+(Nx-1)*Nu,1+(i-1)*Nu+j%Nu))
    nv=2+(Nx-1)*Nu
    ids=np.stack([node(ix,iu),node(ix+1,iu),node(ix,iu+1),node(ix+1,iu+1)],axis=1)
    Sm=np.zeros((len(ids),4,4));Mm=np.zeros_like(Sm)
    for a in (.5-.5/np.sqrt(3),.5+.5/np.sqrt(3)):
        for b in (.5-.5/np.sqrt(3),.5+.5/np.sqrt(3)):
            z=np.stack([(ix+a)/Nx,(iu+b)/Nu],axis=1)
            G=interp(z);s=np.sin(np.pi*z[:,0]);G[:,0,1]*=s;G[:,1,0]*=s;G[:,1,1]*=s*s
            wt=np.sqrt(np.linalg.det(G))/(4*Nx*Nu)
            F=np.array([(1-a)*(1-b),a*(1-b),(1-a)*b,a*b]);df=np.array([[-(1-b)*Nx,-(1-a)*Nu],[(1-b)*Nx,-a*Nu],[-b*Nx,(1-a)*Nu],[b*Nx,a*Nu]])
            Sm+=wt[:,None,None]*(df[None]@np.linalg.inv(G)@df.T[None])
            Mm+=wt[:,None,None]*np.outer(F,F)
    ii=np.broadcast_to(ids[:,:,None],Sm.shape).ravel();jj=np.broadcast_to(ids[:,None,:],Sm.shape).ravel()
    S=sparse.coo_matrix((Sm.ravel(),(ii,jj)),shape=(nv,nv)).tocsr();M=sparse.coo_matrix((Mm.ravel(),(ii,jj)),shape=(nv,nv)).tocsr()
    vals,V=eigsh(S,k=10,M=M,sigma=-.002,which='LM',tol=1e-10,v0=np.linspace(.37,.93,nv))
    err=np.linalg.norm(S@V-M@(V*vals),axis=0)/np.maximum(1.,np.linalg.norm(S@V,axis=0))
    return dict(mesh=[Nx,Nu],eigenvalues=vals.tolist(),linear_residual=float(err.max()),area=float(M.sum()))
def run(path,outdir):
    data=np.load(path)
    if 'full_material' in data:q=data['full_material'];w=data['world_six'];ts=data['held_times'];n=38*62
    elif 'registered_positions' in data:q=data['registered_positions'];w=data['world_six'];ts=data['time'];n=33*53
    else:raise ValueError(path)
    if not np.array_equal(q[:,:n],np.broadcast_to(q[0,:n],q[:,:n].shape)):raise ArithmeticError('the registered material sites differ in time')
    q=q[0,:n];w=w[:,:n];U=w[:,:,1:3,:];G=U@U.transpose(0,1,3,2)
    keep=np.unique(np.round(np.linspace(0,len(ts)-1,9)).astype(int));test=np.setdiff1d(np.arange(len(ts)),keep)
    material=np.arange(n);fit=material[(material*37)%5!=0];held=np.setdiff1d(material,fit)
    center_weights=(1,4,12,28);scales=(4,12,32,64)
    mats,lb,phases,allpairs=assemble(G,keep,center_weights)
    records=[];candidates=[]
    for i,wp in enumerate(center_weights):
        for p in scales:
            y,v=cal(G,mats[i],keep,p)
            err=abs(v-1);score=float(np.max(err[keep][:,fit]))
            row=dict(weight_power=wp,scale_power=p,training=score,held_material_on_kept_phases=float(np.max(err[keep][:,held])),
                     independent_times=float(np.max(err[test])),all=float(np.max(err)),minmax=R(v),mean_error=float(np.sqrt(np.mean((v-1)**2))))
            records.append(row);candidates.append(y)
    k=min(range(len(records)),key=lambda j:records[j]['training'])
    picked=candidates[k];pv=pair(picked[None],G)[0];il=int(np.argmax(lb));px=lb[il]
    lower=float(np.tanh(px/2))
    ci=np.unravel_index(np.argmax(abs(pv-1)),pv.shape)
    spec={}
    x=np.unique(q[:,0]);u=np.unique(q[:,1]);assert len(x)*len(u)==n
    for name,i in (('initial',0),('middle',len(ts)//2),('terminal',len(ts)-1)):
        spec[name]=[ritz(x,u,G[i],nx,nu) for nx,nu in ((12,20),(22,36),(36,56))]
    summary=dict(file=path.name,time_count=len(ts),points=n,training_times=ts[keep].tolist(),full_phase_pair_lower=lower,
        lower_witness=dict(material=q[il].tolist(),phases=ts[phases[il]].tolist(),thompson_distance=float(px),most_separated_times=np.unravel_index(int(np.argmax(allpairs)),allpairs.shape)),
        selected=records[k],all_smooth_candidates=records,upper_witness=dict(material=q[ci[1]].tolist(),time=float(ts[ci[0]])),
        spectrum=spec,scope='Pair lower and explicit common metric upper are evaluated on saved finite fields. The smooth candidate defines an SPD tensor in every true material chart. Ritz estimates integrate interpolated saved coefficients and do not constitute certified spectral enclosures.')
    summary['lower_witness']['most_separated_times']=list(map(int,summary['lower_witness']['most_separated_times']))
    outdir.mkdir(parents=True,exist_ok=True)
    (outdir/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    np.savez_compressed(outdir/'actual-smooth-candidate-common-tensor-and-all-time-pair-bounds.npz',x=q,metric=picked,ratio_eigenvalues=pv,thompson_pair_lower=lb,time_pair=phases,times=ts)
    print('SMOOTH_CAPSULE_COMMON_METRIC_AND_LOW_SPECTRUM',json.dumps(dict(input=path.name,lower=lower,lower_witness=summary['lower_witness'],upper=records[k],
       Ritz_initial=spec['initial'][-1]['eigenvalues'][1:5],Ritz_final=spec['terminal'][-1]['eigenvalues'][1:5])),flush=True)
def main():
    p=list(Path('input').rglob('*.npz'));files=[a for a in p if 'matched-true-longitudes' in a.name or 'joint-variable-initial-physical-capsule' in a.name]
    if not files:raise IOError('required capsule world fields missing')
    for i,a in enumerate(sorted(files)):run(a,Path('result',str(i)))
if __name__=='__main__':main()

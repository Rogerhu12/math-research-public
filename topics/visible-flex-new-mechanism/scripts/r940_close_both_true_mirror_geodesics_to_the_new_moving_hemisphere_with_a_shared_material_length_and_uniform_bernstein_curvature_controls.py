"""Fit both material mirror geodesics to the same moving round core with a single physical length in each mirror across all anchors."""
import json
import sys
import time
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.special import comb
import r940_fit_a_complete_nonflat_polar_disk_to_the_actual_closed_rectifying_rim_with_exact_two_jet_sewing_and_joint_full_triangle_metric_updates as cap

R=1.05
N=18
nodes,weights=np.polynomial.legendre.leggauss(36);nodes=(nodes+1)/2;weights/=2
index=np.arange(N+1);B=comb(N,index)[None,:]*nodes[:,None]**index*(1-nodes[:,None])**(N-index)
def endpoints(lam,beta):
    rim=cap.Rim(lam);F=rim.jet([cap.W],[beta])[:,0]
    e=np.array([0.,np.sin(beta),np.cos(beta)])
    pos=np.array([F[0,0],(F[0]-np.array([0.,0,cap.native.disk.HEIGHT]))@e])
    V=np.array([F[1,0],F[1]@e])
    A=np.array([F[3,0],F[3]@e])
    k=(V[0]*A[1]-V[1]*A[0])/np.linalg.norm(V)**3
    center=6.25+1.75*(1-lam)/.98
    return np.array([center,R])-pos,np.arctan2(V[1],V[0]),k,pos,V
def solve_group(data,sign,trial_L,radius):
    nf=len(data);stepmax=1/radius;n=N;sz=n-3
    # Unknowns include the shared length and each anchor's internal Bernstein angle controls.
    dim=1+nf*sz;base=np.zeros((nf,n+1));D=np.zeros((nf,n+1,dim))
    for j,(delta,gamma,k,_,_) in enumerate(data):
        base[j,0:2]=gamma;D[j,1,0]=k/n;D[j,-2,0]=1/(R*n)
        D[j,2:-2,1+j*sz:1+(j+1)*sz]=np.eye(sz)
    def coeff(y):return base+np.einsum('ijk,k->ij',D,y)
    # All bounds are affine since the common arclength multiplies the maximum curvature.
    curD=np.diff(D,axis=1)*n;curB=np.diff(base,axis=1)*n
    boundD=np.zeros_like(curD);boundD[:,:,0]=stepmax
    mat=np.concatenate([(boundD-curD).reshape(-1,dim),(boundD+curD).reshape(-1,dim),D.reshape(-1,dim),-D.reshape(-1,dim)])
    b=np.r_[-curB.ravel(),curB.ravel(),(np.pi/2-.007+base).ravel(),(np.pi/2-.007-base).ravel()]
    def inequalities(y):return b+mat@y
    target=np.stack([z[0] for z in data]);Ds=np.einsum('qn,ink->iqk',B,D)
    def objective(y):
        co=coeff(y);angles=co@B.T;s=np.sin(angles);c=np.cos(angles)
        mean=np.stack([c@weights,s@weights],axis=1);res=y[0]*mean-target
        jac=np.stack([np.einsum('ij,j,ijk->ik',-s,weights,Ds),np.einsum('ij,j,ijk->ik',c,weights,Ds)],axis=1)*y[0]
        jac[:,:,0]+=mean
        return .5*float((res**2).sum()),np.einsum('ij,ijk->k',res,jac),res
    y=np.zeros(dim);y[0]=trial_L;p=np.linspace(0,1,n+1)
    for j,(delta,angle,k,_,_) in enumerate(data):
        chord=np.arctan2(delta[1],delta[0]);v=(1-p)*angle+4*p*(1-p)*(chord-.5*angle)+sign*.60*np.sin(2*np.pi*p)
        y[1+j*sz:1+(j+1)*sz]=np.clip(v[2:-2],-1.53,1.53)
    bound=[(max(np.linalg.norm(target,axis=1))+.0001,10.)]+[(-1.564,1.564)]*(dim-1)
    ans=minimize(lambda y:objective(y)[:2],y,method='SLSQP',jac=True,bounds=bound,
            constraints=[dict(type='ineq',fun=inequalities,jac=lambda y:mat)],options=dict(ftol=2e-15,maxiter=300,disp=False))
    err=objective(ans.x)[2];co=coeff(ans.x)
    return dict(L=float(ans.x[0]),endpoint_error=float(abs(err).max()),max_k_control=float(abs(np.diff(co,axis=1)*n/ans.x[0]).max()),
        min_cosine_bound=float(np.cos(abs(co).max())),status=str(ans.message),iterations=int(ans.nit)),co

def main(cfg,out):
    out.mkdir(exist_ok=True);start=time.perf_counter();phases=cfg['phases'];report=[]
    for plane in (0,1):
        d=[endpoints(l,plane*np.pi/2) for l in phases]
        rows=[]
        for radius in cfg['radii']:
            selected=None
            for sign,L in ((-1,7.0),(1,7.0),(-1,8.2),(1,8.2)):
                r,c=solve_group(d,sign,L,radius)
                if selected is None or r['endpoint_error']<selected[0]['endpoint_error']:selected=(r,c)
                if r['endpoint_error']<1e-7:break
            r,c=selected;r.update(plane=plane,radius=radius);rows.append(r)
            np.savez_compressed(out/f'mirror-physical-tangent-{plane}-{radius}.npz',coeff=c,length=r['L'],phase=phases,start=np.stack([q[3] for q in d]),goal_delta=np.stack([q[0] for q in d]))
            print('COMMON_CAPPED_MERIDIAN',json.dumps(r),flush=True)
            if r['endpoint_error']<1e-7:break
        report.append(rows)
    (out/'summary.json').write_text(json.dumps(dict(rows=report,seconds=time.perf_counter()-start))+'\n')
if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))

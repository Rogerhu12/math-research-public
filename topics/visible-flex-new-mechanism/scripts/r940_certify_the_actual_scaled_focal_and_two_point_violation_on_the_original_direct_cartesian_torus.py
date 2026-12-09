"""Validate the worst saved-time focal and tangent-ball ratios on the
original direct world at the necessary radius D0/10. Recover the actual
material positions, then integrate the raw area and evaluate rational jets."""
from pathlib import Path
from fractions import Fraction as F
from math import comb
import json
import numpy as np
from scipy.sparse import csr_matrix
from scipy.interpolate import BSpline
from scipy.linalg import eigh
from scipy.spatial import cKDTree
from flint import arb,ctx
from forward_bounds import I
from certify_complete_areas_and_material_motion import gauss10,moments,at,fr,ai

FILE='full_quantized_registered_cartesian_torus_before_its_exact_area_normalization.npz'
ORD=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
def jets(C,q):
    b=BSpline.basis_element(np.arange(7.),extrapolate=False);sh=C.shape[:2];ii=[];w=[]
    for k,n in enumerate(sh):
        v=q[:,k]*n;i=np.floor(v).astype(int)[:,None]+np.arange(-2,4)
        ii.append(i%n);w.append([b(v[:,None]-i+3,nu=j)*n**j for j in range(3)])
    inds=(ii[0][:,:,None]*sh[1]+ii[1][:,None,:]).reshape(-1)
    return np.stack([csr_matrix(((w[0][i][:,:,None]*w[1][j][:,None,:]).ravel(),inds,36*np.arange(len(q)+1)),shape=(len(q),np.prod(sh)))@C.reshape(-1,3) for i,j in ORD],axis=1)

def frame(W):
    T=W[:,1:3];N=np.cross(T[:,0],T[:,1]);rho=np.linalg.norm(N,axis=1);N/=rho[:,None]
    G=T@T.transpose(0,2,1);H=(W[:,3:]*N[:,None]).sum(axis=-1);II=H[:,[0,1,1,2]].reshape(-1,2,2)
    Q=np.linalg.inv(np.linalg.cholesky(G));k,V=np.linalg.eigh(Q@II@Q.transpose(0,2,1))
    return N,k,Q.transpose(0,2,1)@V

def cp(v,w):return np.array([v[(i+1)%3]*w[(i+2)%3]-v[(i+2)%3]*w[(i+1)%3] for i in range(3)],object)
def main():
    ctx.prec=192;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    data=np.load(p/FILE);co=data['controls'];times=data['time'];den=int(data['denominator']);st=data['sampled']
    area=json.loads((p/'globally-bounded-initial-and-terminal-areas-of-the-direct-cartesian-torus.json').read_text())['all_records'][-1]
    diam=json.loads((p/'full_initial_diameter_of_the_direct_dyadic_torus.json').read_text())
    r=arb(diam['complete_initial_diameter_lower'])/10;A0max=arb(area['areas'][0][1]);q=np.stack(np.meshgrid(*[(np.arange(n)+.759)/n for n in (73,83)],indexing='ij'),axis=-1).reshape(-1,2)
    targets=np.unique(np.r_[0,st[np.argmax(st[:,5]),0],st[np.argmax(st[:,6]),0],1])
    gauss=gauss10();records=[];worst=0.
    for t in targets:
        j=np.clip(np.searchsorted(times,t,side='right')-1,0,len(times)-2)
        d=(F(float(t))-F(float(times[j])))/(F(float(times[j+1]))-F(float(times[j])))
        X0=co[j];X1=co[j+1];diff=X1-X0
        C=(X0.astype(float)+float(d)*diff)/den
        exactI=(I(X0.astype(float))+ai(fr(d))*I(diff.astype(float)))/den
        W=jets(C,q);X=W[:,0];N,K,V=frame(W);a,b=np.unravel_index(np.argmax(abs(K)),K.shape)
        row=st[np.argmin(abs(st[:,0]-t))];snum=row[2];R=int(data['dnum'])/int(data['dden'])/10
        tree=cKDTree(X);bk=(-1.,0,0,0)
        for sign in (-1,1):
            _,ix=tree.query(X+sign*R/snum*N,k=21);dd=X[ix]-X[:,None];ds=(dd*dd).sum(axis=2)
            v=2*R/snum*sign*np.einsum('ijk,ik->ij',dd,N)/np.maximum(ds,1e-22);v[ds<1e-11]=-np.inf
            i,l=np.unravel_index(np.argmax(v),v.shape)
            if v[i,l]>bk[0]:bk=(float(v[i,l]),i,int(ix[i,l]),sign)
        if t==0:scaleupper=arb(1);Amin=arb(area['areas'][0][0])
        elif t==1:scaleupper=arb(area['full_scale'][1]);Amin=arb(area['areas'][1][0])
        else:
            Amin,_=moments(exactI,gauss,1)
            scaleupper=(A0max/Amin).sqrt().upper()
        def precise(z,k=(0,0)):
            A=at(X0,z,den,k);B=at(X1,z,den,k)
            return np.asarray([a+fr(d)*(b-a) for a,b in zip(A,B)],object)
        T=np.array([precise(q[a],k) for k in ORD[1:3]],object);N0=cp(*T);nn=(N0@N0).sqrt()
        v=np.array([fr(F(float(x))) for x in V[a,:,b]],object);v=v/max(abs(x) for x in v)
        U=np.asarray([precise(q[a],k) for k in ORD[3:]],object)
        dir2=np.array([v[0]**2,2*v[0]*v[1],v[1]**2],object)@U;T0=v@T
        focal=(r*abs(dir2@N0)/(nn*(T0@T0)*scaleupper)).lower()
        _,i,k,sg=bk
        nb=cp(precise(q[i],(1,0)),precise(q[i],(0,1)));D=precise(q[k])-precise(q[i])
        ball=(2*r*abs(nb@D)/((nb@nb).sqrt()*(D@D)*scaleupper)).lower()
        records.append(dict(t=float(t),knot=bool(t in times),interpolation=[d.numerator,d.denominator],true_focal_necessary_ratio_lower=str(focal),
           true_tangent_ball_necessary_ratio_lower=str(ball),focal_material=q[a].tolist(),ball_material_pair=[q[i].tolist(),q[k].tolist()],
           covered_raw_area_lower=str(Amin),necessary_radius_lower=str(r),is_strict_obstruction=bool(focal>1 or ball>1)))
        print('strict-direct-focal-or-tangent-ball',records[-1],flush=True)
    rr=dict(world='original integer model',results=records)
    (out/'true_scaled_focal_and_tangent_ball_extrema_at_the_selected_original_spline_times.json').write_text(json.dumps(rr,indent=2))
if __name__=='__main__':main()

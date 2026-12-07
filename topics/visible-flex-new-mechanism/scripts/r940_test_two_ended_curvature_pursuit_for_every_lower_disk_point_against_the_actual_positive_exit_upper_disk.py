"""Minimax support for two independently turning unit-speed curves, all receiver disk points."""
from pathlib import Path
import json
import numpy as np

def projection(x,a):
    n=np.linalg.norm(x,axis=-1)
    return x*np.minimum(1,a/np.maximum(1.e-100,n))[...,None]

def receiver_dual(P,N,r,a,H,iterations=46):
    # min_{|q|<=a} max_{tau=+-} |q-C_tau|^2+z_tau^2.
    # The derivative of the dual in the plus weight is f_plus(q)-f_minus(q).
    P=P.reshape(-1,3);N=N.reshape(-1,3)
    C=P[:,:2,None]+r*N[:,:2,None]*np.array([1.,-1.])[None,None,:]
    C=C.transpose(0,2,1)
    Z=(np.abs(P[:,2,None]-H+r*N[:,2,None]*np.array([1.,-1.]))+r)**2
    def price(t):
        m=t[:,None]*C[:,0]+(1-t[:,None])*C[:,1]
        q=projection(m,a)
        f=((C-q[:,None,:])**2).sum(2)+Z
        return f,q
    lo=np.zeros(len(P));hi=lo+1.
    for j in range(iterations):
        t=(lo+hi)/2;f,q=price(t);slope=f[:,0]-f[:,1]
        lo=np.where(slope>0,t,lo);hi=np.where(slope<=0,t,hi)
    t=(lo+hi)/2;f,q=price(t)
    dual=(t*f[:,0]+(1-t)*f[:,1])**.5
    primal=np.max(f,axis=1)**.5
    return dual,primal,t,q

def main():
    out=Path('out');out.mkdir(exist_ok=True)
    data=np.load(next(Path('retained').rglob('actual-positive-exit-complete-disk.npz')))
    c=json.loads(Path('input.json').read_text());r,a,H=c['r'],c['a'],c['height']
    F,N=data['six'][:,:,0],data['normal'];nr,na=F.shape[:2]
    dual,upp,mu,ql=receiver_dual(F,N,r,a,H)
    shape=(nr,na);du=dual.reshape(shape);ids=np.argsort(dual)[:12]
    P,s,u=data['P'],data['s'],data['u']
    rim=F[-1];at=np.array([0,na//8,na//4,3*na//8,na//2])
    def row(ii):
        i,j=np.unravel_index(ii,shape);x=F[i,j];n=N[i,j];q=np.r_[ql[ii],H];d=x-q
        dirs=np.array([d+r*(p*n+z*np.array([0.,0.,-1.])) for p in (-1,1) for z in (-1,1)])
        w=dirs[np.argmax(np.linalg.norm(dirs,axis=1))];w/=np.linalg.norm(w)
        jend=(j+na//8)%na;z=F[i,jend]
        rot=np.sqrt(.5);end=np.array([rot*(z[0]+z[1]),rot*(z[1]-z[0]),z[2]])
        return dict(ij=[int(i),int(j)],P=float(P[i]),u=float(u[j]),X=x.tolist(),N=n.tolist(),q=q.tolist(),mu=float(mu[ii]),axis=w.tolist(),clearance=float(dual[ii]-4*r),end=float(np.linalg.norm(end-q)))
    bound=float(np.linalg.eigvalsh(data['shape']).__abs__().max())
    # Finite centers plus a stated allowance (not an ODE enclosure).
    radius=(np.max(np.diff(s))/2+P[-1]*np.pi/na)
    coarse=float(du[::2,::2].min()-4*r)
    info=dict(r=r,full_disk_bound=a,all_upper_points=int(nr*na),
        minimum_support_margin=float(dual.min()-4*r),max_dual_gap=float((upp-dual).max()),
        coarse_min_margin=coarse,moving_cell_arclength_allowance=float(radius),
        allowance_using_2p26=float((1+r*2.26)*radius),sample_shape_peak=bound,
        worst=row(int(ids[0])),three_rim_axes=[row(int((nr-1)*na+j)) for j in at],
        point_cloud_status='Support minimum over the whole lower disk at every upper sample. The upper nodes are stored numerical ODE positions/normals.')
    if info['max_dual_gap']>1.e-9:raise ValueError(info)
    np.savez_compressed(out/'all-receiver-pursuit-bounds-and-attaining-points.npz',dual=du,upper=upp.reshape(shape),critical_weight=mu.reshape(shape),receiver_xy=ql.reshape(nr,na,2),P=P,s=s,u=u,all_rim_six=data['six'][-1],all_rim_normal=N[-1])
    (out/'all-initial-tangent-support-summary.json').write_text(json.dumps(info,indent=2))
    print('POSITIVE_EXIT_TWO_ENDS',json.dumps(info),flush=True)
if __name__=='__main__':main()

"""Resolve the full previous sphere's normal-support and focal conditions with one physical anisotropic ray field."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from joined_material import member

def frames(z):
    W=z['W6'];ss,ws,cs=[tuple(z[n]) for n in ('strip_shape','side_shape','cap_shape')]
    a=np.prod(ss[:-2],dtype=int);b=a+np.prod(ws[:-2],dtype=int)
    blocks=[W[:a],W[a:b],W[b:]];N=[];principal=[];parts=[]
    for j,v in enumerate(blocks):
        n=np.cross(v[:,1],v[:,2]);area=np.linalg.norm(n,axis=1);n/=area[:,None]
        if j<2:
            m=ss[1] if j==0 else ws[1]
            orient=np.sum(n[:m,[0,2]]*v[:m,0][:,[0,2]],axis=1)
        else:
            m=len(z['s']);orient=n[-m:,1]
        sign=np.sign(np.median(orient))
        if min(sign*orient)<=0:raise ArithmeticError(('missing reference orientation',j,min(sign*orient)))
        n*=sign
        aa=(v[:,1]**2).sum(axis=1);bb=(v[:,2]**2).sum(axis=1);ab=np.sum(v[:,1]*v[:,2],axis=1)
        l,m,k=[np.sum(n*v[:,i],axis=1) for i in (3,4,5)]
        h=(bb*l+aa*k-2*ab*m)/(2*area**2);K=(l*k-m*m)/area**2
        d=np.sqrt(np.maximum(0.,h*h-K))
        N.append(n);principal.append(np.stack((h+d,h-d),axis=1));parts.append(np.full(len(v),j,dtype=np.int8))
    return W[:,0],np.vstack(N),np.vstack(principal),np.concatenate(parts),ss,ws,cs

def optimal(V,N,r):
    G=N*(V-r*N)
    ids=np.arange(0,len(V),max(1,len(V)//3000))
    # Normalize one diagonal coefficient to one. Positivity of the other two makes every flow ray complete.
    active=np.unique(ids)
    for it in range(10):
        sol=linprog([0.,0.,-1.],A_ub=np.column_stack((-G[active,1],-G[active,2],np.ones(len(active)))),
                    b_ub=G[active,0],bounds=[(.002,2.),(.08,4.),(None,None)],method='highs')
        if not sol.success:raise ArithmeticError(sol.message)
        b,c,m=sol.x;values=G@np.array([1.,b,c]);ind=int(np.argmin(values))
        if values[ind]>=m-2e-7:break
        k=min(200,len(V)-1)
        active=np.unique(np.r_[active,np.argpartition(values,k)[:k]])
    return [1.,float(b),float(c)],values,len(active),it+1

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    for grid in range(2):
        for shape in ('guaranteed','finite_screen'):
            with np.load(member(root,f'whole-free-transition-ambient-physical-trial-{shape}-{grid}.npz')) as z:
                V,N,K,part,ss,ws,cs=frames(z);t=float(z['t'])
            rad=np.linalg.norm(V,axis=1);imax=int(np.argmax(rad))
            r=(9.315360609+2*t)*.1;A,p,ac,it=optimal(V,N,r)
            afixed=np.array([1.,1/32,1.])
            fixed=(N*(V-r*N))@afixed
            worst=np.argmax(np.max(abs(K),axis=1));imin=np.argmin(p)
            # Radius permitted at each point before signed curvature or ray transversality reaches equality.
            rr=np.sum(N*V*A,axis=1)/np.sum(N*N*A,axis=1)
            lim=np.minimum(rr,1/np.maximum(np.max(abs(K),axis=1),1e-20))
            rep=dict(shape=shape,r=r,initial_point_diameter_by_reflection=2*rad[imax],optimal_A=A,
                     worst_support=float(p[imin]),fixed_one_over_32=float(fixed.min()),worst_abs_k=float(np.max(abs(K[worst]))),
                     pointwise_radius_limit=float(lim.min()),active=ac,iterations=it,
                     support_id=int(imin),focal_id=int(worst),maximum_radius_id=imax,xyz_focal=V[worst].tolist(),
                     xyz_support=V[imin].tolist(),principal_focal=K[worst].tolist(),max_radius_xyz=V[imax].tolist(),
                     distinct_pieces=[dict(region=j,min_support=float(p[part==j].min()),min_fixed_support=float(fixed[part==j].min()),
                     radius_limit=float(lim[part==j].min()),max_abs_k=float(np.max(abs(K[part==j])))) for j in range(3)])
            np.savez_compressed(out/f'whole-sphere-radial-flow-witness-and-focal-reserves-{shape}-{grid}.npz',
                                A=A,r=r,position=V,normal=N,principal=K,region=part,support=p,fixed_support=fixed,
                                radius_limit=lim,strip_shape=ss,side_shape=ws,cap_shape=cs)
            print('ALL_WORLD_NORMAL_RAY_AND_FOCAL_RESERVES',grid,json.dumps(rep),flush=True)
if __name__=='__main__':main()

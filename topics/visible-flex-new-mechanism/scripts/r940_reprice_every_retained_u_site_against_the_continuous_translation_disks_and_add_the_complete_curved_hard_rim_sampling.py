"""A changed finite U definition. Every former weighted site is repriced before incorporating boundary supporting sites."""
from pathlib import Path
import sys,json
import numpy as np
from scipy.spatial import cKDTree
import body
R=1.005;h=body.HEIGHT
def mirror(x):
    q=x.copy();q[:,2]=2*h-q[:,2];return q
def rim_points():
    t=np.unique(np.r_[np.linspace(0.,.93,257),np.linspace(.93,.99,129),np.linspace(.99,1.,65)])
    t=t[:-1].tolist()+[1.]
    t=np.array(t);a=(1+t**128)**(-1./128);x=[];y=[]
    for sx in (-1.,1.):
        for sy in (-1.,1.):
            for xx,yy in ((3.3*a,t*a),(3.3*t*a,a)):
                x.append(sx*xx);y.append(sy*yy)
    xy=np.unique(np.column_stack((np.concatenate(x),np.concatenate(y))),axis=0)
    j,n=body.cartesian(xy[:,0],xy[:,1],1.);p=j[:,0];a=p-(R+1.e-8)*n
    cp=np.linspace(0.,2*np.pi,1025)[:-1];U=[]
    for z in (-body.LENGTH,body.LENGTH):
        j,n=body.cylinder(z+0*cp,cp)
        U.append(j[:,0]-(R+1.e-8)*n)
    return np.vstack((a,mirror(a),*U)),xy
def grids():
    # Exact geometry uses the complete rectangular extension of the superellipse; it is a conservative guard.
    x=np.unique(np.r_[np.linspace(-3.3,3.3,2201),np.linspace(3.19,3.23,85),np.linspace(-3.23,-3.19,85),
                      -3.22,-3.21,-3.20,0.,3.20,3.21,3.22])
    y=np.unique(np.r_[np.linspace(-1.,1.,521),np.linspace(.845,.875,61),np.linspace(-.875,-.845,61),
                      -.87,-.86,-.85,0.,.85,.86,.87])
    # Separable axis data; avoid 24-point quadrature repeated at each Cartesian pair.
    f=body.planar_generator(x,body.X_SWITCH,body.K,1.);g=body.planar_generator(y,body.Y_SWITCH,body.BETA,body.EPS/body.BETA)
    P=[];N=[]
    for start in range(0,len(x),80):
        sl=slice(start,start+80)
        xx,yy=np.meshgrid(f[0][sl],g[0],indexing='ij');z=f[1][sl,None]+g[1][None,:];O=np.zeros_like(z)
        # Negative normalized cross product of the two unit material generators.
        n=np.stack((O+f[3][sl,None]*g[2][None,:],O+f[2][sl,None]*g[3][None,:],
                      O-f[2][sl,None]*g[2][None,:]),axis=-1)
        n/=np.linalg.norm(n,axis=2)[:,:,None];P.append(np.stack((xx,yy,z),axis=-1).reshape(-1,3));N.append(n.reshape(-1,3))
    p=np.vstack(P);n=np.vstack(N);return p+R*n,p-R*n,x,y
def reprice(path,out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True);src=np.load(path);A=src['true_centers'];w=src['weights']
    outside,inside,x,y=grids();xp=np.vstack((A,mirror(A)))
    corrected_distance=[]
    for p in (outside,inside):
        d=cKDTree(p).query(xp)[0].reshape(2,-1).min(axis=0)
        # Includes an interpolation bound for |p(x,y)-A|^2 plus a margin for an independent integer pair verifier.
        corrected_distance.append(np.maximum(0.,d*d-.00037))
    db,da=corrected_distance
    rr=np.hypot(A[:,0],A[:,1]-body.OFFSET);z=abs(A[:,2]-h)
    dc=(rr-body.CYLINDER_RADIUS-R)**2+np.maximum(0.,z-body.LENGTH)**2
    de=np.maximum(0.,body.CYLINDER_RADIUS+R-rr)**2+z*z
    inner=(rr-body.CYLINDER_RADIUS+R)**2+np.maximum(0.,z-body.LENGTH)**2
    # Numerical guard here has extra .0001 squared power on each disk and .00001 at the cylinder.
    roof=np.minimum.reduce([w*w,(db-2*R*R-.0001)/2,(dc-2*R*R-1.e-5)/2,(de-2*R*R-1.e-5)/2])
    assert roof.min()>.95
    upper=np.minimum(np.sqrt(roof),R+.68*np.sqrt(np.minimum(da,inner)))
    tree=cKDTree(A);outw=upper.copy();cone=.68
    neighborhood=(upper.max()-upper.min())/cone+1.e-6
    for start in range(0,len(A),280):
        dest=A[start:start+280];nb=tree.query_ball_point(dest,neighborhood)
        for k,ids in enumerate(nb):
            j=start+k;outw[j]=np.min(upper[ids]+cone*np.linalg.norm(A[ids]-A[j],axis=1))
    added,xy=rim_points();Aa=np.vstack((A,added));ww=np.r_[outw,np.full(len(added),R)]
    # Dense directed checks and the exact regular solver can recover all three inputs separately.
    np.savez_compressed(out/'new-u-weights-and-the-physical-rim-supports.npz',true_centers=Aa,weights=ww,
                         old_count=len(A),new_rim=added,rim_material_xy=xy,parent_weight=w,
                         checked_upper_weight=upper,nearest_disk_squared_lower=db,nearest_inside_squared_lower=da)
    np.column_stack((Aa,ww)).astype('<f8').tofile(out/'sites.bin')
    np.savez_compressed(out/'true-rectangular-node-coordinate-grid.npz',x=x,y=y)
    rec=dict(old=len(A),new=len(ww),rim_sites=len(added),grid=[len(x),len(y)],minimum_weight=float(ww.min()),
             largest_weight_discount=float(np.max(w-outw)),largest_square_discount=float(np.max(w*w-outw*outw)),
             old_weight_changed=int((outw<w-1.e-12).sum()),nearest_exterior_after=float(np.min(db-2*outw*outw-2*R**2)),
             cylinder_clear=float(np.min(dc-2*outw*outw-2*R**2)),virtual_clear=float(np.min(de-2*outw*outw-2*R**2)))
    (out/'repaired-weights.json').write_text(json.dumps(rec,separators=(',',':')))
    print('NEW_TRUE_RIM_REFERENCE',json.dumps(rec,separators=(',',':')),flush=True)
if __name__=='__main__':reprice(*sys.argv[1:])

"""Every normal meridian has a strictly increasing oblique physical projection when the radius tensor is positive. This supplies a bracket for each spatial mesh point without a multivariate Gauss inverse."""
import json,hashlib,sys
from pathlib import Path
import numpy as np
from r940_price_all_spatial_meridians_and_the_harmonic_disk_on_the_real_equal_axis_length_convex_cap import Actual,start_angle,triangulate,solve_maps
from r940_complete_the_stronger_elliptic_waist_by_rolling_the_actual_two_meridians_and_matching_all_normal_radii_at_the_positive_rim import sphere,vecdot

def position(W,phi,lat,ub,e):
    X,h,N,E,V,err=W.S.normal_map(phi,lat,ub,e)
    if np.any(W.coef):
        d=W.C.data(phi,lat,e)@W.coef;h+=d;X=X+d[:,0,None]*N+d[:,1,None]*E+d[:,2,None]*V
    return X,h,N,E,V
def develop(W,n,m,initial=None):
    u=2*np.pi*np.arange(n)/n;th=start_angle(W,u);F=W.S.co[0](th);N0=np.cross(W.S.co[0](th,1),W.S.co[1](th));N0/=np.linalg.norm(N0,axis=1)[:,None]
    phi=np.arctan2(N0[:,1],N0[:,0]);ub,edge=W.S.rim(phi);b=edge['b'][:,0];mid=(b+np.pi/2)*.5
    _,_,axis=sphere(phi,mid);tip,h,nt,_,_=position(W,np.array([0.]),np.array([np.pi/2]),*W.S.rim(np.array([0.])))
    den=vecdot(np.broadcast_to(tip,F.shape)-F,axis);assert den.min()>0
    frac=np.arange(m)/m;ii=np.tile(np.arange(n),m);q=np.repeat(frac,n)
    low=b[ii].copy();high=np.full(n*m,np.pi/2);ell=low+q*(high-low);active=np.ones(n*m,bool)
    if initial is not None:ell=np.clip(np.asarray(initial),low,high).copy()
    Xall=np.zeros((len(q),3));Nall=Xall.copy();speed=np.zeros(len(q));res=np.full(len(q),1e100);Rmin=np.full(len(q),1e100)
    for it in range(64):
        ids=np.flatnonzero(active)
        if not len(ids):break
        for chunk in np.array_split(ids,max(1,(len(ids)+255)//256)):
            js=ii[chunk];l=ell[chunk];ed={k:v[js] for k,v in edge.items()}
            X,H,N,E,V=position(W,phi[js],l,ub[js],ed);p=vecdot(X-F[js],axis[js])-q[chunk]*den[js]
            tangent=H[:,4,None]*E+H[:,5,None]*V;vel=H[:,5]*np.cos(l-mid[js])
            if np.min(vel)<=0:raise ArithmeticError('finite oblique projection lost monotonicity')
            Xall[chunk],Nall[chunk]=X,N;res[chunk]=abs(p);speed[chunk]=den[js]*np.linalg.norm(tangent,axis=1)/vel
            Rmin[chunk]=.5*(H[:,3]+H[:,5]-np.hypot(H[:,3]-H[:,5],2*H[:,4]))
            good=abs(p)<3e-9;active[chunk[good]]=False
            left=p>=0;high[chunk[left]]=l[left];low[chunk[~left]]=l[~left]
            new=l-p/vel;lo=low[chunk];hi=high[chunk];safe=(new>lo+.035*(hi-lo))&(new<hi-.035*(hi-lo));ell[chunk]=np.where(good,l,np.where(safe,new,(lo+hi)/2))
    # At the pole calculate the limiting radial velocity separately for every incoming normal longitude.
    et={k:v for k,v in edge.items()};l=np.full(n,np.pi/2);xp,Hp,NP,E,V=position(W,phi,l,ub,et)
    vp=den*np.linalg.norm(Hp[:,4,None]*E+Hp[:,5,None]*V,axis=1)/(Hp[:,5]*np.cos(l-mid))
    allspeed=np.vstack((speed.reshape(m,n),vp));lengths=(.5*(allspeed[0]+allspeed[-1])+allspeed[1:-1].sum(axis=0))/m
    return np.vstack((Xall,tip)),np.vstack((Nall,nt)),triangulate(n,m),lengths,ell,dict(max_projection_residual=res.max(),misses=int((res>8e-8).sum()),minimum_sample_radius=Rmin.min(),min_denominator=den.min(),pole_spread=np.linalg.norm(xp-tip,axis=1).max())
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());inp=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    files={hashlib.sha256(f.read_bytes()).hexdigest():f for f in inp.rglob('*.npz')};rows=[];members=[]
    for sha in cfg['members']:
        sc=next(f for f in files.values() if f.name==f'boundary-only-elliptic-rolling-cap-with-actual-equal-meridians-{sha[:8]}-0.15.npz')
        W=Actual(np.load(files[sha]),np.load(sc))
        for n,m in cfg['grids']:
            X,N,tri,L,ell,q=develop(W,n,m);u=2*np.pi*np.arange(n)/n
            areas=.5*np.linalg.norm(np.cross(X[tri[:,1]]-X[tri[:,0]],X[tri[:,2]]-X[tri[:,0]]),axis=1)
            row=dict(state=sha,grid=[n,m],length_range=[L.min(),L.max()],axes=L[[0,n//4]].tolist(),length_harmonics=[abs(2*np.mean(L*np.exp(1j*j*u))) for j in [2,4,6,8]],minimum_area=areas.min(),D=2*np.linalg.norm(X,axis=1).max(),**q)
            U=np.zeros((len(X),2));fn=out/f'obliquely-registered-physical-cap-{sha[:8]}-{n}-{m}.npz'
            if row['misses']==0 and areas.min()>1e-18:
                a,U=solve_maps(X,tri,n,m);row.update(a)
            np.savez_compressed(fn,position=X,normal=N,tri=tri,harmonic=U,latitude=ell,meridian_lengths=L)
            members.append([fn.name,hashlib.sha256(fn.read_bytes()).hexdigest()]);rows.append(row);print(json.dumps(row),flush=True)
            (out/'complete-oblique-physical-and-harmonic-meridian-prices.json').write_text(json.dumps(dict(rows=rows,members=members)))
if __name__=='__main__':main()

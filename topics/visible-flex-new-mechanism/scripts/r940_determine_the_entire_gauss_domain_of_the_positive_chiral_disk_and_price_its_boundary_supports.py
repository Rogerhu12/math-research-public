"""Price the complete outgoing spherical Gauss boundary before filling its positive side."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from flint import arb,ctx
ctx.prec=192
Q=lambda a,b:arb(a)/b
def U(x):return np.nextafter(float(arb(x).upper()),np.inf)
def D(x):return np.nextafter(float(arb(x).lower()),-np.inf)

def certify():
    h=Q(141,500);w=Q(1,625000);d=Q(70281,100000);a=1/Q(3143,1000)
    b=Q(101810,100000)/(Q(241,1000)**2-Q(13424,100000)**2).sqrt()
    end=Q(3459,1000)*w;angle=b*d*d*h+end
    tz=b*d**3*h*h/2+end
    q=d*(b-a)/2+Q(2030,100000)
    k=1/(b+Q(28884,1000000))
    az=(angle.cos()-q*tz)*k
    dn=a*(b*d*d*h).cos()-b*d*d*h*h/2
    ip=Q(996,1000)**2*Q(49,100)*(h-2*(1-(-125*h).exp())/125+(1-(-250*h).exp())/250)
    nz=-dn*ip+end
    assert az>Q(12,100) and nz<Q(-18,1000)
    return dict(Vz=D(angle.cos()),Tz=U(tz),q=U(q),gauss_azimuth_derivative=D(az),outward_normal_vertical_upper=U(nz))


def rearranged_moments(reference, port, graph, az):
    """Comonotone and countermonotone normal moments on the known Gauss domain."""
    from r940_close_the_actual_chiral_parabolic_radial_metric_with_a_positive_rotational_disk_and_certify_its_reference_tube import Reference
    ref=Reference(float(reference["meridional_k"]))
    X=port["terminal_six"][:,0];T=port["terminal_frame"][:,0]
    Jstar,p=port["terminal_radial"];flux=.5*2*np.pi*np.mean(np.cross(X,Jstar*T),axis=0)
    directions=np.vstack((np.eye(3),[[np.cos(a)*np.sin(t),np.sin(a)*np.sin(t),np.cos(t)]
                          for a in np.arange(12)*np.pi/6 for t in np.arange(1,8)*np.pi/8]))
    result=[]
    for nr,nu,nz in [(512,96,68),(1536,192,100)]:
        r=(np.arange(nr)+.5)/nr
        J,Z,p1,s1,k,l,c,lp,H,f0,bg=ref.values(r)
        K=k*l; weights=2*np.pi*K*c*c*r/nr
        if np.min(weights)<=0:raise ValueError("positive disk quadrature")
        iso=np.argsort(1/K);cum=np.r_[0.,np.cumsum(weights[iso])]/np.sum(weights)
        phi=az[0]+2*np.pi*(np.arange(nu)+.27)/nu
        low=graph(phi)[:,None]; zz=low+(1-low)*(np.arange(nz)[None,:]+.5)/nz
        h=np.sqrt(1-zz**2)
        nn=np.stack((h*np.cos(phi)[:,None],h*np.sin(phi)[:,None],zz),axis=2).reshape(-1,3)
        ww=np.broadcast_to(2*np.pi*(1-low)/(nu*nz),(nu,nz)).ravel()
        moments=[]; density=(1/K)[iso];area=float(np.sum(weights))
        for e in directions:
            y=nn@e;idx=np.argsort(y); wc=ww[idx];sc=np.r_[0.,np.cumsum(wc)]/np.sum(wc)
            def pair(sc,yy):
                # Integrate the piecewise constant quantile exactly on its joint partition.
                xy=np.unique(np.clip(np.r_[cum,sc],0,1));mid=.5*(xy[:-1]+xy[1:])
                i=np.minimum(len(density)-1,np.searchsorted(cum[1:],mid))
                j=np.minimum(len(yy)-1,np.searchsorted(sc[1:],mid))
                return float(area*np.sum(np.diff(xy)*density[i]*yy[j]))
            lo=pair(1-sc[::-1],y[idx[::-1]]); hi=pair(sc,y[idx])
            moments.append([lo,float(flux@e),hi])
        moments=np.array(moments);marg=np.minimum(moments[:,1]-moments[:,0],moments[:,2]-moments[:,1])
        worst=np.argmin(marg)
        result.append(dict(grid=[nr,nu,nz],gauss_measures=[area,float(ww.sum())],
                           intrinsic_area=float(np.sum(weights/K)),vector_area=flux.tolist(),
                           component_windows=moments[:3].tolist(),worst_direction=directions[worst].tolist(),
                           worst_three=moments[worst].tolist(),least_window_margin=float(marg[worst])))
    return result

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    path=next(root.rglob("actual-chiral-parabolic-port-for-the-positive-disk.npz"))
    pa=np.load(path);X=pa["terminal_six"][:,0];T,V,Ni=pa["terminal_frame"].transpose(1,0,2)
    N=-Ni;k,m,nn=pa["terminal_II"].T;q=m/k;J,p=pa["terminal_radial"];u=pa["u"];n=len(u)
    az=np.unwrap(np.arctan2(N[:,1],N[:,0]));du=2*np.pi/n
    slope=J*k*(V[:,2]-q*T[:,2])/(1-N[:,2]**2)
    area=np.sum((1-N[:,2])*slope)*du
    na=np.r_[az,az[0]+2*np.pi];nz=np.r_[N[:,2],N[0,2]]
    if np.min(np.diff(na))<=0:raise ValueError("sampled normal ordering")
    graph=CubicSpline(na,nz,bc_type="periodic")
    bins=np.array([1,2,4,8,16,32,64,128,256,512,n//2+1])
    mins=np.full(len(bins)-1,np.inf);foots=np.zeros((len(mins),2),int)
    bad=0;min_short=np.inf;min_dir=np.inf;eligible=0
    for a in range(0,n,cfg["block"]):
        ids=np.arange(a,min(n,a+cfg["block"]));j=ids[:,None];i=np.arange(n)[None,:]
        dot=np.clip(N[ids]@N.T,-1,1);den=1-dot
        sep=np.minimum((j-i)%n,(i-j)%n)
        Xdot=np.sum(X[ids]*N[ids],axis=1)[:,None]-N[ids]@X.T
        ratio=np.divide(Xdot,den,out=np.full_like(den,np.inf),where=den>1e-13)
        for h,(lo,hi) in enumerate(zip(bins[:-1],bins[1:])):
            tmp=np.where((sep>=lo)&(sep<hi),ratio,np.inf);ix=np.unravel_index(tmp.argmin(),tmp.shape)
            if tmp[ix]<mins[h]:mins[h]=tmp[ix];foots[h]=[int(ids[ix[0]]),int(ix[1])]
        # A sampled normal arc inside the northern domain is only a diagnostic.
        # Restrict the test to separated pairs and verify each of nine interior nodes.
        keep=(sep>=16)&(dot>-.9999)
        for t in np.linspace(.1,.9,9):
            if not keep.any():break
            ii,jj=np.nonzero(keep);v=(1-t)*N[ids[ii]]+t*N[jj]
            v/=np.linalg.norm(v,axis=1)[:,None]
            phi=az[0]+np.mod(np.arctan2(v[:,1],v[:,0])-az[0],2*np.pi)
            keep[ii,jj]=v[:,2]>graph(phi)+2e-6
        if keep.any():
            eligible+=int(keep.sum());min_short=min(min_short,float(np.min(Xdot[keep])))
            min_dir=min(min_dir,float(np.min(ratio[keep])))
            bad+=int(np.sum(Xdot[keep]<=0))
    # Along the whole polar-normal meridian the inward rolling support comparison is valid.
    # This gives a necessary physical support even if a nonconvex completion is allowed elsewhere.
    unit=np.stack((np.cos(az),np.sin(az),np.zeros(n)),axis=1)
    rolling=[]
    for rr in (.271,.284,.29,.30):
        Y=X-rr*N; yh=np.sum(Y*unit,axis=1); yz=Y[:,2]
        optimal=np.arctan2(yz,yh); bnd=np.arcsin(N[:,2])
        lat=np.clip(optimal,bnd,np.pi/2)
        width=2*(rr+yh*np.cos(lat)+yz*np.sin(lat)); iii=int(np.argmax(width))
        rolling.append(dict(r=rr,pair_diameter=float(width[iii]),index=iii,from_lat=float(bnd[iii]),
                            maximizing_lat=float(lat[iii]),center_distance=float(2*(rr+np.linalg.norm(Y,axis=1).max()))))
    O=cfg["trial_radius"]
    y=X-O*N
    # Look up the support gradients of the rounded convex-hull candidate on the
    # measured entire spherical domain; the pocket below the rim is omitted.
    nr,nt=cfg["sphere_grid"];ph=az[0]+2*np.pi*(np.arange(nt)+.373)/nt
    low=np.arcsin(graph(ph));cost=[];support=[];owner=[];Dmax=0.
    for i in range(nr):
        l=low+(np.pi/2-low)*(i+.61)/nr
        nn=np.stack((np.cos(l)*np.cos(ph),np.cos(l)*np.sin(ph),np.sin(l)),axis=1)
        val=nn@y.T;ix=val.argmax(axis=1);XX=y[ix]+O*nn
        Dmax=max(Dmax,float(2*np.max(np.linalg.norm(XX,axis=1))))
        support.append(np.min(np.sum(nn*(XX-.284*nn)*np.array([1,1,.01]),axis=1)))
        owner.append(ix)
    report=dict(proof=certify(),port=hashlib.sha256(path.read_bytes()).hexdigest(),sampled_normal_z=[float(N[:,2].min()),float(N[:,2].max())],
        sampled_gauss_angle_derivative=[float(slope.min()),float(slope.max())],spherical_area=area,intrinsic_area=2*np.pi*(1+p),
        contact_separations=bins.tolist(),rolling_radius_bins=mins.tolist(),contact_feet=foots.tolist(),
        diagonal_radius=[float(np.min(1/(k*(1+q*q)))),float(np.max(1/(k*(1+q*q))))],
        sampled_accessible_pairs=eligible,sampled_wrong_signed_supports=bad,sampled_short_arc_support=None if not eligible else min_short,
        sampled_accessible_radius=None if not eligible else min_dir,trial_radius=O,parabolic_rolling_meridian_width=rolling,rounded_seam_hull_centered_D=Dmax,
        rounded_seam_hull_weighted_support=float(min(support)))
    ref_path=next(root.rglob("long-positive-chiral-reference-and-registered-parabolic-data.npz"))
    ref_data=np.load(ref_path)
    assert str(ref_data["parent"])==hashlib.sha256(path.read_bytes()).hexdigest()
    report["positive_gauss_rearrangement"]=rearranged_moments(ref_data,pa,graph,az)
    print(json.dumps(report),flush=True)
    np.savez_compressed(out/"actual-parabolic-gauss-domain-and-candidate-hull-contacts.npz",u=u,azimuth=az,
                        normal=N,center=y,position=X,owners=np.asarray(owner),feet=foots)
    (out/"degree-one-positive-cap-domain-and-physical-boundary-prices.json").write_text(json.dumps(report,indent=2))

if __name__=="__main__":main()

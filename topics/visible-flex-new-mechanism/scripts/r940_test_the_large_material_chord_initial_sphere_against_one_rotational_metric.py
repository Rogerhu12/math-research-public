"""Test one actual macro initial sphere, retaining its ordinary equatorial mirror.

This computes physical angular arclength coordinates before comparing a
rotational target. It changes no physical position and claims no flex.
All reported global extrema are finite-grid numerical evidence.
"""
from r940_move_the_entire_thick_sphere_by_three_coupled_cubic_world_coordinate_maps import *
from scipy.integrate import cumulative_simpson, simpson
from scipy.optimize import minimize_scalar
import resource

def number_at(values,D):
    idx=np.unravel_index(np.argmax(values),values.shape)
    return dict(value=float(values[idx]),v=float(D.N.v[idx[0]]),
                angle=float(D.N.phi[idx[1]]) if len(idx)>1 else None)

def common_diagonal_price(E,h):
    # Angular arclength has already made the second entry exactly one.
    q=float(np.mean(E));E=np.asarray(E)/q;h=np.asarray(h)/np.sqrt(q)
    hh=h*h
    C=E[:,None]+E[None,:]
    DD=E[:,None]-E[None,:]-hh[:,None]+hh[None,:]
    FF=hh[:,None]+hh[None,:]
    exact=(DD+np.sqrt(DD*DD+4*C*FF))/(2*C)
    fixed=float(exact.max());pair=np.unravel_index(exact.argmax(),exact.shape)
    lower=float((E.max()-E.min())/(E.max()+E.min()))
    if hh.max()<1.e-27:
        return dict(fixed_angular=fixed,free_lower=lower,free_upper=fixed,
                    witness=list(map(int,pair)),meridian=(E.max()+E.min())*q/2,angular=1.)
    last=None;upper=fixed
    for _ in range(39):
        err=(lower+upper)/2
        def gap(z,ret=False):
            A=2*err*z/(1+err);B=2*err*(1-z)/(1-err)
            lo=np.max((E+hh/B)/(1+err));hi=np.min((E-hh/A)/(1-err))
            return (lo,hi,A) if ret else lo-hi
        sol=minimize_scalar(gap,bounds=(1.e-12,1-1.e-12),method='bounded',
                            options=dict(xatol=2.e-13,maxiter=120))
        if sol.fun<=0:
            upper=err;lo,hi,A=gap(sol.x,True)
            last=((lo+hi)*q/2,(1-A)/(1-err))
        else:lower=err
    if last is None:last=(float(E.mean()*q),1.)
    return dict(fixed_angular=fixed,free_lower=lower,free_upper=upper,
                witness=list(map(int,pair)),meridian=last[0],angular=last[1])

def first_pose(setup,old,plan,x,az,rad):
    D=Domain(setup,setup.sites,az,rad)
    V=basis(D,old,False)
    rec=next(iter(corrected(D,V,plan,x,2)))
    Y=np.asarray(rec[2],dtype=float)
    assert Y.shape==(6,3,len(D.N.v),len(D.N.phi)),Y.shape
    phi=np.asarray(D.N.phi);v=np.asarray(D.N.v)
    assert abs(phi[0])<1.e-14 and abs(phi[-1]-np.pi/2)<1.e-14
    assert v[0]==0 and v[-1]<1
    X=Y[0].transpose(1,2,0)
    U=Y[1].transpose(1,2,0)*D.N.L
    Vang=Y[2].transpose(1,2,0)*((1-v)*D.N.C)[:,None,None]
    UV=Y[4].transpose(1,2,0)*(D.N.L*(1-v)*D.N.C)[:,None,None]
    speed=np.linalg.norm(Vang,axis=-1)
    speed_v=np.sum(Vang*UV,axis=-1)/speed
    s=cumulative_simpson(speed,x=phi,axis=1,initial=0)
    sv=cumulative_simpson(speed_v,x=phi,axis=1,initial=0)
    length=s[:,-1];lengthv=sv[:,-1]
    assert np.min(length)>0
    theta_v=-(sv-s*(lengthv/length)[:,None])/speed
    Uarc=U+Vang*theta_v[...,None]
    unit=Vang/speed[...,None]
    E=np.sum(Uarc*Uarc,axis=-1);h=np.sum(Uarc*unit,axis=-1)
    normal=np.sum(U*U,axis=-1)-np.sum(U*unit,axis=-1)**2
    assert np.min(normal)>0 and np.max(abs((E-h*h)-normal))<5.e-12*max(1.,E.max())
    mean=simpson(E*speed,x=phi,axis=1)/length
    aa=E/mean[:,None]-1;bb=h/np.sqrt(mean[:,None])
    mean_err=.5*abs(aa)+np.sqrt(.25*aa*aa+bb*bb)
    nmin=normal.min(axis=1);nmax=normal.max(axis=1)
    invariant=(nmax-nmin)/(nmax+nmin)
    rawE=np.sum(U*U,axis=-1);rawF=np.sum(U*Vang,axis=-1);rawG=speed**2
    rawmeanE=simpson(rawE,x=phi,axis=1)/(np.pi/2)
    rawmeanG=simpson(rawG,x=phi,axis=1)/(np.pi/2)
    ar=rawE/rawmeanE[:,None]-1
    cr=rawG/rawmeanG[:,None]-1
    br=rawF/np.sqrt(rawmeanE*rawmeanG)[:,None]
    rawerr=abs(.5*(ar+cr))+np.sqrt(.25*(ar-cr)**2+br*br)
    order=np.argsort(-mean_err.max(axis=1))
    selected=sorted(set([0,len(v)-1,*map(int,order[:12]),
                         *[int(np.argmin(abs(v-a))) for a in (.1,.25,.5,.7,.85,.95,.99)]]))
    prices=[]
    for j in selected:
        p=common_diagonal_price(E[j],h[j]);p.update(v=float(v[j]),index=j)
        p["normal_lower"]=float(invariant[j]);p["mean_upper"]=float(mean_err[j].max())
        p["witness_angles"]=[float(phi[i]) for i in p["witness"]]
        prices.append(p)
    witness=int(np.argmax(invariant))
    axes=[float(X[0,0,0]),float(X[0,-1,1])]
    point_sha=hashlib.sha256(Y.astype('<f8').tobytes()).hexdigest()
    out=dict(angles=az,radial_per_span=rad,radial_points=len(v),
             initial_jet_sha256=point_sha,ordinary_waist_axes=axes,
             waist_axis_difference=axes[0]-axes[1],
             sampled_twice_radius=2*float(np.linalg.norm(X,axis=-1).max()),
             raw_mean_target=number_at(rawerr,D),
             arclength_mean_target=number_at(mean_err,D),
             same_parallel_normal_lower=dict(value=float(invariant[witness]),v=float(v[witness]),
                 first_angle=float(phi[normal[witness].argmin()]),
                 second_angle=float(phi[normal[witness].argmax()])),
             angular_quarter_length=[float(length.min()),float(length.max())],
             arclength_meridian_shift=float(abs(theta_v).max()),
             chosen_latitude_prices=prices,
             peak_memory_mib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024)
    np.savez_compressed('macro-initial-'+str(az)+'.npz',
                        Y=Y,v=v,phi=phi,L=D.N.L,C=D.N.C)
    print('MACRO_INITIAL_ROTATION',json.dumps(out),flush=True)
    return out

def main():
    cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
    setup=Files(cfg,af);plan=[]
    for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
    raw=np.load('lifted-pressure.npz',allow_pickle=False)['x']
    assert hashlib.sha256(raw.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
    x=np.zeros((143,raw.shape[1]));x[::2]=raw;x[1::2]=.5*(raw[1:]+raw[:-1])
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
    old=dict(knots=[setup.sites[i] for i in fine],angular=40)
    result=[]
    for az,rad in ((240,3),(384,5)):
        result.append(first_pose(setup,old,plan,x,az,rad))
    Path('macro-initial-rotation.json').write_text(json.dumps(result,indent=2))
    print('MACRO_INITIAL_COMPLETE',hashlib.sha256(Path('macro-initial-rotation.json').read_bytes()).hexdigest(),flush=True)
if __name__=='__main__':main()

"""Compare physical shaping and true polar-geodesic shaping on the same hard disks."""
import hashlib
import json
import sys
import time
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from r938_build_a_quarter_symmetric_radial_annulus_from_both_archived_negative_smyth_rims import Rim,Surface,dot
from r938_trace_geodesic_polar_labels_and_jacobi_fields_on_one_inverse_smyth_world import trace,interpolate
from r938_register_an_entire_star_annulus_and_fix_a_shared_two_jet_radial_metric import Chart,Reference,read


def swap(X):return X[..., [1,0,2]]*np.array([1.,-1.,-1.])


def rings(r,g,grid):
    i=np.unique(np.linspace(1,len(g['X'])-2,grid[0]).astype(int))
    j=np.arange(0,g['X'].shape[1],max(1,g['X'].shape[1]//grid[1]))
    def gather(key,base):
        d=r.source[base]
        return np.concatenate([d,swap(d),g[key][i[:,None],j].reshape(-1,3)])
    return gather('X','cloud_X'),gather('N','cloud_N')


def pairs(X,N,r):
    C=X-r*N;ns=len(X);closest=np.inf;D=0.;Dc=0.;hi=np.full(2,-np.inf);close=0;worst=[None,None]
    for i in range(0,ns,48):
        E=X[None,:,:]-X[i:i+48,None,:];sq=dot(E,E)
        FF=C[None,:,:]-C[i:i+48,None,:]
        Dc=max(Dc,float(np.max(dot(FF,FF))));D=max(D,float(np.max(sq)))
        J=np.arange(len(E)); good=sq>1e-10;good[J,i+J]=False
        close+=int((~good).sum())-len(E)
        nd=np.einsum('ij,ikj->ik',N[i:i+48],E)
        ratio=np.divide(sq,2*abs(nd),out=np.full_like(sq,np.inf),where=good&(abs(nd)>1e-18))
        closest=min(closest,float(np.min(ratio)))
        for jj,z in enumerate([1,-1]):
            # Stable rationalization of r-|D-zrN|.
            num=2*z*r*nd-sq;den=r+np.sqrt(np.maximum(0,r*r-num))
            val=num/den;val[~good]=-np.inf
            a,b=np.unravel_index(np.argmax(val),val.shape)
            if val[a,b]>hi[jj]:hi[jj]=float(val[a,b]);worst[jj]=[i+int(a),int(b)]
    return dict(point_count=ns,pairs=ns*(ns-1),unresolved_below_1e_minus_5=close,
                D_lower=np.sqrt(D),required_D_if_inner_balls_fit=np.sqrt(Dc)+2*r,
                pair_radius_upper=closest,ordered_penetration=hi.tolist(),worst_labels=worst)


def shapes(r,g):
    # Per-sector extrema retain isolated physical peaks in the shaping objective.
    k=np.array([v.max() for l in np.array_split(g['kap'],8,axis=0) for v in np.array_split(l,8,axis=1)])
    s=np.array([v.min() for l in np.array_split(g['support'],8,axis=0) for v in np.array_split(l,8,axis=1)])
    ph=np.arange(32)*np.pi*(3-np.sqrt(5));zz=1-2*(np.arange(32)+.5)/32
    dirs=np.stack([np.sqrt(1-zz**2)*np.cos(ph),np.sqrt(1-zz**2)*np.sin(ph),zz],axis=-1)
    # All saved hard centers participate, together with the fresh world.
    X,N=rings(r,g,(15,44));W=np.ptp((X-.29*N)@dirs.T,axis=0)
    return np.r_[.28*np.maximum(0,k-3.35),1.5*np.maximum(0,.305-s),
        2*np.maximum(0,W-(2.88-.58)),10*min(0,g['min_k']-.28),
        .05*np.maximum(0,k-1.8)]


def seam(r,g):
    u=r.source['u'];p=r.angles(u);t=r.vz(u);w=r.vp(u);a=r.az(u);b=r.ap(u)
    # Direct cylindrical derivatives evaluated on the held grid. State
    # which errors include interpolation of the measured physical grid.
    def one(end):
        x=np.full(len(p),float(end));ph=p if not end else p-np.pi/2
        j={k:interpolate(g[k],x,ph) for k in ['X','Xx','Xu','XX','XU','UU']}
        uu=1+r.tau(u,1);u2=r.tau(u,2)
        T=j['Xx']*t[:,None]+j['Xu']*(w if not end else -w)[:,None]
        E=j['Xu']*uu[:,None]
        A=(j['XX']*(t*t)[:,None]+j['XU']*((-2 if end else 2)*t*w)[:,None]+
           j['UU']*(w*w)[:,None]+j['Xx']*(-a if end else a)[:,None]+j['Xu']*b[:,None])
        EU=(j['XU']*(t*uu)[:,None]+j['UU']*((-1 if end else 1)*w*uu)[:,None]+
              j['Xx']*r.vz(u,1)[:,None]+j['Xu']*((-1 if end else 1)*r.vp(u,1))[:,None])
        EE=j['UU']*(uu*uu)[:,None]+j['Xu']*u2[:,None]
        want=[r.xfun(u),r.tfun(u),r.xfun(u,1),r.afun(u),r.tfun(u,1),r.xfun(u,2)]
        if end:want=[sign*swap(v) for sign,v in zip([1,-1,1,1,-1,1],want)]
        return [float(np.max(np.linalg.norm(y-x,axis=1))) for x,y in zip(want,[j['X'],T,E,A,EU,EE])]
    return [one(0),one(1)]


def public(g):
    ids=np.unravel_index(np.argmax(g['kap']),g['kap'].shape)
    return dict(kappa=float(g['kap'][ids]),location=[int(x) for x in ids],
       norm=float(np.max(np.linalg.norm(g['X'],axis=-1))),support=float(min(g['support'].ravel())),
       min_k=g['min_k'],Krange=[float(g['K'].min()),float(g['K'].max())])


def main():
    tic=time.perf_counter_ns();cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2])
    donorfile=Path('restored-hard-rim.npz')
    assert hashlib.sha256(donorfile.read_bytes()).hexdigest()==cfg['donor_sha256']
    r=Rim(np.load(donorfile),cfg['spectrum']);S=Surface(r,*cfg['basis'])
    low=np.r_[.70,np.full(S.n-1,-.64)];high=np.r_[1.54,np.full(S.n-1,.64)]
    init=np.r_[1.06,np.zeros(S.n-1)];zs=[init];cost=[]
    xc=np.linspace(0.,1.,cfg['work'][0]);n=cfg['work'][1]
    for rays,budget in zip([False,True],cfg['fit_steps']):
        def res(z):
            g=S.geometry(xc,n,z);v=shapes(r,g)
            if rays:
                _,rr,_=trace(r,g,*cfg['work_rays'])
                v=np.r_[v,cfg['ray_weight']*np.clip(rr,-8,8)]
            return np.r_[v,.07*z[1:]]
        before=res(zs[-1]);sol=least_squares(res,zs[-1],bounds=(low,high),max_nfev=budget,
              x_scale='jac',loss='soft_l1',diff_step=2e-5,ftol=1e-6,xtol=1e-6)
        zs.append(sol.x);cost.append(dict(ray_fit=rays,nfev=sol.nfev,njev=sol.njev,
                               initial_norm=float(np.linalg.norm(before)),final_norm=float(np.linalg.norm(sol.fun))))
    cases=[]
    for it,z in enumerate(zs):
        rows=[];ref=None;chart=Chart(r,cfg['chart_length'])
        initial=S.geometry(np.linspace(0,1,67),160,z)
        if initial['min_k']<=.16: raise ValueError('cannot measure a clipped radial world')
        ref=Reference(chart,initial)
        np.savez_compressed(out/('star-state-'+str(it)+'.npz'),params=z,basis=S.basis,
          k_rim=r.ends,phi=r.ph,material_u=r.source['u'],reference_lambda=ref.a,
          reference_P=ref.b,reference_ends=ref.data,chart_width=chart.d,chart_length=chart.L)
        for ir,(nx,nu,nray,nh,phase) in enumerate(cfg['held']):
            x=np.linspace(0.,1.,int(nx));g=S.geometry(x,int(nu),z)
            if g['min_k']<=.16:raise ValueError('held grid outside radial positivity guard')
            result,_,tr=trace(r,g,int(nray),int(nh),cfg['arc_limit'],phase,True)
            mm=np.linspace(0.,1.,int(nx))
            mm[1:-1]+=phase/(len(mm)-1)
            report=read(chart,g,ref,mm,int(nray)*2,phase)
            rows.append(dict(world=public(g),geodesics=result,registered_metric=report))
            if ir==len(cfg['held'])-1:
                np.savez_compressed(out/('measured-rays-'+str(it)+'.npz'),**tr)
                xx,nn=rings(r,g,cfg['balls'])
                balls=pairs(xx,nn,.29)
                np.savez_compressed(out/('physical-cloud-'+str(it)+'.npz'),X=xx,N=nn)
        endgrid=S.geometry(np.array([0.,1.]),cfg['seam_angles'],z)
        cases.append(dict(name=['initial','physical','physical_and_ray'][it],iterations=cost[it-1] if it else None,
              angles_for_hard_jet_read=cfg['seam_angles'],hard_jet_error=seam(r,endgrid),
              chart_width=chart.d,held=rows,balls=balls))
        print('STAR_ANNULUS_CASE',json.dumps(cases[-1],allow_nan=False),flush=True)
    info=dict(hard_rim=r.diag,cases=cases,costs=cost,new_world_fits=2,new_donor_integrations=0,
        old_shape_fit_replayed=0,shaping_coordinates='physical world longitude and affine physical latitude between hard rims',
        scope='Finite enclosed radial surfaces. The geodesic chart stops at first caustic or exit. All-point reach and uniform metric estimates remain independent.',
        elapsed_ns=time.perf_counter_ns()-tic)
    (out/'summary.json').write_text(json.dumps(info,indent=2,allow_nan=False)+'\n')
    print('INVERSE_STAR_WHOLE',json.dumps(info,allow_nan=False),flush=True)


if __name__=='__main__':main()

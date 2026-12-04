"""Evaluate the full positive physical strip and one genuinely registered common radius and lapse."""
import hashlib
import json
import sys
import time
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline,BPoly
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
from r938_build_a_quarter_symmetric_radial_annulus_from_both_archived_negative_smyth_rims import Rim,dot
from r938_measure_the_full_quarter_swapped_radial_smyth_annulus_and_its_true_polar_geodesics import rings,pairs,seam,public
from r938_trace_geodesic_polar_labels_and_jacobi_fields_on_one_inverse_smyth_world import trace
from r938_use_a_strictly_positive_radius_on_the_physical_height_strip_of_the_two_moderate_smyth_rims import Strip
from r938_measure_real_equal_arclength_latitudes_and_one_common_transverse_lapse_on_the_moderate_polar_world import Registration,frozen_read


def phase(X,Y,r):
    a,b=cKDTree(X).query_pairs(2*r,output_type='ndarray').T
    d=np.linalg.norm(X[b]-X[a],axis=1);l=np.linalg.norm(Y[b]-Y[a],axis=1)
    valid=d>1e-5
    if not np.any(valid):return dict(count=0,excess=None)
    a,b,d,l=[z[valid] for z in (a,b,d,l)]
    u=2*r*np.arcsin(np.minimum(1,d/(2*r)));i=int(np.argmax(l-u))
    return dict(count=len(a),excess=float(l[i]-u[i]),pair=[int(a[i]),int(b[i])],
                direct=float(d[i]),quarter=float(l[i]),distortion_upper=float(u[i]),
                X=[X[a[i]].tolist(),X[b[i]].tolist()],Y=[Y[a[i]].tolist(),Y[b[i]].tolist()])


def old_axis(A,r):
    a=A['curves'];n=a.shape[1];idx=np.arange(4*n)
    report=phase(a.reshape(-1,3),a.reshape(-1,3)[(idx+n)%(4*n)],r)
    if report['count']:
        report['labels']=[[i//n,float(A['s'][i%n])] for i in report['pair']]
    return report


def capsule(X,N,H,M,r):
    # Each labeled moving ball watches both its closest soft and hard competitors.
    pts=np.r_[X,H];norm=np.r_[N,M]
    tree=cKDTree(pts);res=[]
    for sign in (-1.,1.):
        center=X+sign*r*N
        ds,ids=tree.query(center,k=3)
        d0=np.linalg.norm(pts[ids]-X[:,None],axis=-1)
        ds=np.where(d0>1e-5,ds,np.inf)
        res.append(np.maximum(0,r-ds.min(axis=1)))
    return np.r_[res[0],res[1]]


def residual(w,reg,r,par,nx,nu,hard):
    x=np.linspace(0,1,nx);g=w.geometry(x,nu,par)
    _,(dr,f,P,l,X,Y)=reg.evaluate(x,nu,par)
    p=g['X'].reshape(-1,3);N=g['N'].reshape(-1,3)
    k=g['kap'].ravel()
    pos=lambda a:np.maximum(0.,a)
    # The quarter images are measured at the actual equal-length material labels.
    ph=phase(X.reshape(-1,3),Y.reshape(-1,3),.27)
    b=capsule(p,N,*hard,.27);q=g['X'];Dc=q-.27*g['N']
    dif=np.linalg.norm(q-q[::-1,nu//4:nu//4+1],axis=-1)
    centers=np.linalg.norm(Dc-Dc[::-1,nu//4:nu//4+1],axis=-1)+.54
    return np.r_[np.clip(dr.ravel(),-8,8),np.clip(2*f.ravel(),-8,8),
        .22*np.minimum(pos(k-3.65),40),.13*pos(k-3.65).max(),
        25*b,20*pos(dif.ravel()-2.69),20*pos(centers.ravel()-2.69),
        14*max(0.,ph['excess'] or 0.),.1*par]


def reference(x,p,l,reg,r):
    fields=[]
    for a,first,second in [(p,reg.L*float(r.source['v']),-reg.L**2*float(r.source['K'])*float(r.source['P'])),
               (l,0.,0.)]:
        v=(a+a[::-1])/2
        edge=float(r.source['P']) if len(fields)==0 else reg.L
        v[[0,-1]]=edge;log=np.log(v)
        cs=CubicSpline(x,log);d=cs(x,1);d2=cs(x,2)
        d[0]=first/edge;d[-1]=-first/edge
        d2[[0,-1]]=second/edge-(first/edge)**2
        fields.append(BPoly.from_derivatives(x,np.stack([log,d,d2],axis=1)))
    return fields


def hardpos(r):
    H=r.source['cloud_X'];N=r.source['cloud_N'];n=len(H)
    flip=lambda a:a[:,[1,0,2]]*[1,-1,-1]
    return np.r_[H,flip(H)],np.r_[N,flip(N)]


def hard_clear(w):
    h=w.source['cloud_X'];R=np.linalg.norm(h[:,:2],axis=-1);ids=R>.015
    h=h[ids];R=R[ids];phi=np.arctan2(h[:,1],h[:,0])
    val=h[:,2]/R**w.lam-w.Y(phi)
    return float(val.min())


def indexfree(o):
    if isinstance(o,np.ndarray):return o.tolist()
    if isinstance(o,np.generic):return o.item()
    raise TypeError(type(o).__name__)


def main():
    st=time.perf_counter_ns();cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2])
    raw=Path('restored-moderate-rim.npz')
    assert hashlib.sha256(raw.read_bytes()).hexdigest()==cfg['donor_sha256']
    data=np.load(raw);r=Rim(data,cfg['spectrum']);hard=hardpos(r)
    axis=np.load('restored-paid-moderate-axis.npz')
    def snap():
        report['elapsed_ns']=time.perf_counter_ns()-st
        (out/'summary.json').write_text(json.dumps(report,indent=2,default=indexfree,allow_nan=False)+'\n')
    report=dict(input=cfg['donor_sha256'],paid_axis_new_witnesses={},charts=[],fits=[],worlds=[],status='entered',
        previous_scientific_repeats=0,new_polar_developments=0,new_axis_developments=0)
    for radius in cfg['charge_radii']:
        report['paid_axis_new_witnesses'][str(radius)]=old_axis(axis,radius)
    snap()
    par=np.asarray(cfg['initial_control']);rank=[]
    hsub=(hard[0][::cfg['hard_stride']],hard[1][::cfg['hard_stride']])
    for alpha in cfg['powers']:
        try:w=Strip(r,alpha,cfg['floor']);reg=Registration(w,cfg['L'])
        except ValueError as e:report['charts'].append(dict(power=alpha,invalid=str(e)));continue
        residual0=residual(w,reg,r,par,*cfg['work'],hsub)
        score=float(np.linalg.norm(residual0))
        report['charts'].append(dict(**w.diagnostics,chart_width=reg.width,hard_cloud_clearance=hard_clear(w),initial_norm=score))
        rank.append((score,alpha,w,reg))
    if not rank:raise ValueError('No ordered height chart shares both real boundary collars')
    _,alpha,w,reg=min(rank,key=lambda z:z[0]);states=[par.copy()]
    for i,(nx,nu,budget) in enumerate(cfg['fits']):
        fn=lambda c:residual(w,reg,r,c,nx,nu,hsub)
        sol=least_squares(fn,par,bounds=np.asarray(cfg['bounds']),max_nfev=budget,
            loss='soft_l1',x_scale='jac',diff_step=3e-5,xtol=1e-6,ftol=1e-6)
        par=sol.x;states.append(par.copy())
        report['fits'].append(dict(new_params=par.tolist(),nfev=sol.nfev,njev=sol.njev,cost=sol.cost))
        snap()
    for i,v in enumerate(states):
        nx,nu=cfg['clock'];x=np.linspace(0,1,nx)
        co,H=reg.evaluate(x,nu,v,True);pr,lr=reference(x,H['P'],H['lapse'],reg,r)
        clockref=dict(nodes=x,logP=pr.c,logLapse=lr.c)
        reads=[]
        for nt,np_,shift in cfg['held']:
            rawx=np.linspace(0,1,nt);xx=rawx.copy();xx[1:-1]+=shift/(nt-1)
            g=w.geometry(xx,np_,v);D=public(g);D.pop('min_k')
            D.update(minimum_radius=g['min_radius'],minimum_area=g['min_area'])
            metrics,model=reg.evaluate(xx,np_,v,True)
            fm=frozen_read(xx,model['E'],model['F_over_P'],lambda s:np.exp(pr(s)),lambda s:np.exp(lr(s)),model['P'])
            subx=np.linspace(0,len(xx)-1,min(len(xx),36)).astype(int)
            subu=np.arange(0,np_,max(1,np_//84))
            SX=model['X'][subx[:,None],subu].reshape(-1,3);SY=model['Xphase'][subx[:,None],subu].reshape(-1,3)
            pp=phase(SX,SY,.27)
            reads.append(dict(shape=D,moving_arclength=metrics,frozen_gram=fm,finite_quarter=pp))
        z,N=rings(r,g,cfg['balls']);balls=pairs(z,N,.27)
        boundary=seam(w,w.geometry(np.array([0.,1.]),4096,v))
        raygrid=w.geometry(np.linspace(0,1,cfg['ray_layout'][0]),cfg['ray_layout'][1],v)
        rays,_,rf=trace(w,raygrid,*cfg['ray_opts'],True)
        np.savez_compressed(out/('new-ordered-physical-world-and-frozen-reference-'+str(i)+'.npz'),
            par=v,power=alpha,floor=cfg['floor'],chart_width=reg.width,chart_arc=reg.L,
            rim_angle=r.theta,rim_height=w.Y.c,logrim=w.f.c,logrim_t=w.b.c,logrim_tt=w.c.c,
            chart_t_s=w.i0.c,chart_t_ss=w.i1.c,**clockref)
        np.savez_compressed(out/('physical-quarter-geodesics-'+str(i)+'.npz'),**rf)
        rec=dict(ordinal=i,params=v.tolist(),clock_training=co,held=reads,both_sided_balls=balls,
                 hard_boundary=boundary,polar_geodesics=rays)
        report['worlds'].append(rec);snap()
        print('ORDERED_MODERATE_REAL_WORLD',json.dumps(rec,default=indexfree,allow_nan=False),flush=True)
    report['status']='complete';snap()
    print('ORDERED_MODERATE_SUMMARY',json.dumps(report,default=indexfree,allow_nan=False),flush=True)


if __name__=='__main__':main()

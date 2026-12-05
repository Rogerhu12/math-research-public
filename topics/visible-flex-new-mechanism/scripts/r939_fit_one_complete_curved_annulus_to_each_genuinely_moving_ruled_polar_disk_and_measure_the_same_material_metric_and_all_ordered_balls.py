"""Pay the new all-time rim estimate, carry both spectral resolutions, and change one true free join per cap."""
import argparse
import hashlib
import json
import time
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from flint import arb,ctx
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
import r939_extend_the_complete_continuously_moving_intrinsically_displaced_spindle_disks_into_one_common_flat_ruled_annulus_through_a_positive_curvature_taper as donor
import r939_join_every_registered_end_of_a_finitely_bending_cone_to_two_varying_spindle_caps_and_the_same_protected_wide_waist as join
import r939_build_three_full_curved_joining_surfaces_for_a_macroscopic_two_pole_motion_after_fitting_both_components_of_the_solid_waist_and_the_three_cone_placements as previous
g=join.g
S=join.S
a=donor.a


def bump(s,L):
    v=g.Jet((s/L-.025)/.95,1/(.95*L));b=(4*v*(1-v)).power(3)
    b.a[:,(v.a[0]<=0)|(v.a[0]>=1)]=0.
    return b


def deform(W,s,u,L,pars):
    B=bump(s,L);U=g.Jet(u,0.,1.);X,Y,Z=(g.Jet.array(W[...,i]) for i in range(3))
    q=B*(pars[0]+pars[1]*(2*U).cos()+pars[2]*(4*U).cos())
    twist=B*(pars[3]+pars[4]*(2*U).sin());cs,sn=twist.cos(),twist.sin()
    height=B*pars[5];amp=q.exp()
    return np.stack(((amp*(cs*X-sn*Y)).a,(amp*(sn*X+cs*Y)).a,(Z+height).a),axis=-1)


def metric(W):
    V=np.moveaxis(W[1:3],0,-1)
    return np.einsum('...ij,...ik->...jk',V,V)


def small_balls(W,hard,r):
    X=W[0].reshape(-1,3);N=np.cross(W[2],W[1]).reshape(-1,3)
    N=N/np.maximum(np.linalg.norm(N,axis=1),1e-15)[:,None]
    X=np.vstack((X,hard[0]));N=np.vstack((N,hard[1]))
    X=np.vstack((X,X*[1,1,-1]));N=np.vstack((N,N*[1,1,-1]))
    tree=cKDTree(X);ordinals=np.arange(len(X))
    result=[]
    for sg in (-1,1):
        d,idx=tree.query(X+sg*r*N,k=2);ds=np.where(idx[:,0]!=ordinals,d[:,0],d[:,1])
        result.extend(np.sort(np.partition(np.maximum(0.,r-ds),-6)[-6:]))
    return result


def ranked(values,n=6):
    a=np.abs(np.asarray(values)).ravel()
    return np.sort(np.partition(a,-n)[-n:])


def spectral_world(shell,lower,u0,L,width,flat,opts,ns,nu,shift):
    final=width+flat
    def top(s,u):
        W=np.empty((6,)+s.shape+(3,));sf=s.ravel();uf=u.ravel()
        D=W.reshape(6,-1,3)
        for value in np.unique(sf):
            use=sf==value;D[:,use]=donor.invert_radial(shell.point(final+L-value,uf[use]))
        return W
    w0=lower(np.zeros_like(u0),u0);w1=top(np.full_like(u0,L),u0)
    left,right=g.Edge(u0,w0),g.Edge(u0,w1)
    leg=join.spectral.SpectralLeg(left,right,L,opts)
    seam=opts['seam']
    grid=np.unique(np.r_[L*np.linspace(0.,1.,ns),seam*np.arange(1,19)/8,L-seam*np.arange(1,19)/8])
    s,u=np.meshgrid(grid,2*np.pi*(np.arange(nu)+shift)/nu,indexing='ij')
    sh=s.shape;sf,uf=s.ravel(),u.ravel()
    # Physical ring functions are evaluated in bounded blocks to avoid dense angle matrices.
    rows=[]
    for i in range(0,len(sf),420):
        q,d=leg.field(sf[i:i+420]/L,uf[i:i+420])
        rows.append(q*np.array([1.,1/L,1.,1/L**2,1/L,1.])[:,None,None])
    raw=np.concatenate(rows,axis=1);true=raw.copy()
    l=sf<=2*seam;h=sf>=L-2*seam
    true[:,l]=lower(sf[l],uf[l]);true[:,h]=top(sf[h],uf[h])
    W=join.old.legs.maskblend(true,raw,sf,L,seam,2*seam)
    W=join.old.legs.maskblend(W,true,sf,L,L-2*seam,L-seam).reshape((6,)+sh+(3,))
    dif=[np.max(abs(W[:,0]-lower(s[0],u[0])),axis=(1,2)),
         np.max(abs(W[:,-1]-top(s[-1],u[-1])),axis=(1,2))]
    return W,s,u,[v.tolist() for v in dif],leg.certificate


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());plan=cfg['ruled_motion'];ctx.prec=128
    args.out.mkdir(exist_ok=True);start=time.perf_counter_ns();doc=dict(status='enclosing all phases of the compensated spherical cap',stages=[])
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start;(args.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def save(name,**arrays):
        p=args.out/name;np.savez_compressed(p,**arrays);data=p.read_bytes()
        return dict(name=name,bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
    def read(k):
        pin=cfg['native'][k];p=args.input/'native'/pin['name'];d=p.read_bytes()
        if len(d)!=pin['bytes'] or hashlib.sha256(d).hexdigest()!=pin['sha256']:raise ValueError('Changed hard shoulder')
        with np.load(p,allow_pickle=False) as z:return dict(z)
    write()
    try:
        doc['entire_shape']=donor.enclose_shape(a(F(102,100)),a(F(71,100)));write()
        n=read('samples');ring=cfg['shifted']['ring'];src,_=S.donor.ends.gate.base.build.trace_table(n,1.,ring,1/512)
        doc['ring23_arclength']=float(n['t'][ring])
        def lower(s,u):
            z=s.ravel();v=u.ravel()
            return np.concatenate([src(1/512+z[i:i+64],v[i:i+64]) for i in range(0,len(z),64)],axis=1).reshape((6,)+s.shape+(3,))
        width,flat=plan['width'],plan['flat'];L=plan['free_length'];opts=plan['options']
        uu=np.arange(420)*2*np.pi/420
        old=np.moveaxis(n['jets'][:ring+1:2,:,::max(1,len(n['u'])//92)],1,0).reshape(6,-1,3)
        oldN=S.parent.diam.fit.W.geometry(old)[0];tc=plan['times']
        full=[];fine=[];hard=[];coarse=[]
        for j,t in enumerate(tc):
            rec=dict(t=t,resolutions=[]);doc['stages'].append(rec)
            compare=None;shell=None
            for nf,steps in plan['resolutions']:
                sh=donor.Shell(t,nf,steps,width);ang=2*np.pi*np.arange(137)/137
                U=sh.point(width+flat,ang)
                G=metric(U);P=sh.p0+sh.v*flat;C=np.diag([1,1/P]);val=np.linalg.eigvalsh(C@G@C)
                rec['resolutions'].append(dict(angles=nf,taper_steps=steps,P=sh.p0,v=sh.v,initial_K_residual=sh.initial_gauss_residual,
                   developed_edge_error=sh.rim_development_error,ending_metric_peak=float(np.max(abs(val-1))),
                   ending_jet_comparison=None if compare is None else np.max(abs(U-compare),axis=(1,2)).tolist()))
                shell=sh;compare=U;write()
            ang=2*np.pi*np.arange(91)/91
            radii=np.r_[np.linspace(-shell.cp.S*shell.cp.cut,0,19)[:-1],
                          width*np.arange(0,shell.steps+1,max(1,shell.steps//8))/shell.steps,np.linspace(width+.01,width+flat,15)]
            pts=[];normals=[];signals=[]
            for d in radii:
                if d < -shell.cp.S*shell.cp.cut+1e-8:
                    X,N=shell.cp.samples(np.zeros(1),np.zeros(1));pts.append(X[0]);normals.append(N);continue
                T=shell.point(d,ang);N=np.cross(T[1],T[2]);N/=np.linalg.norm(N,axis=1)[:,None]
                pts.append(T[0]);normals.append(N)
                zz=T[0,:,2]
                signals.append((float(np.linalg.norm(T[0],axis=1).max()),float((zz-.30*abs(N[:,2])).min())))
            X,N=np.concatenate(pts),np.concatenate(normals)
            h=(np.vstack((old[0],X)),np.vstack((oldN,N)));hard.append(h)
            rec['sampled_hard_maximum_radius']=max(z[0] for z in signals)
            rec['sampled_hard_minimum_offset_height']=min(z[1] for z in signals)
            rec['hard_field']=save(f'one-full-moving-ruled-cap-{j}.npz',X=X,N=N,S_outer=compare,angles=2*np.pi*np.arange(137)/137)
            for l,(ns,na) in enumerate(plan['layouts']):
                W,s,u,ends,positive=spectral_world(shell,lower,uu,L,width,flat,opts,ns,na,.29*l)
                if l==0:full.append((W,s,u));coarse.append((W[:,::3,::4].copy(),s[::3,::4],u[::3,::4]))
                else:fine.append((W,s,u))
                rec.setdefault('interface_jets',[]).append(ends);rec['ordered_graph']=positive
            write()
        # Fully physical perturbations at three times use one tensor at each original material mark.
        # The compact radial map is included whenever it is active at an endpoint.
        def real(pr,data):
            out=[]
            for j,(W,s,u) in enumerate(data):
                V=deform(W,s,u,L,pr.reshape(len(tc),6)[j])
                if j==0:V,_=join.radial_image(V,np.zeros(3),1.488,.0105)
                out.append(V)
            return out
        def read_geom(Y,ds,allpairs):
            ret=[]
            for W,h in zip(Y,hard):
                meas=S.parent.actual(W,h,0.)
                ret.append(meas)
            return ret
        reduced=[(h[0][::5],h[1][::5]) for h in hard];rad=.2997
        def residual(pr):
            Y=real(pr,coarse);mom=[metric(q) for q in Y];G=(mom[0]+mom[-1])/2
            C=np.linalg.inv(np.linalg.cholesky(G+1e-13*np.eye(2)))
            rows=[]
            for W,h,gm in zip(Y,reduced,mom):
                vals=np.linalg.eigvalsh(C@gm@np.swapaxes(C,-1,-2));v=.5*np.log(np.maximum(vals,1e-10))
                rows.extend((v*.035).ravel());rows.extend(ranked(v))
                _,_,_,curv,_=S.parent.diam.fit.W.geometry(W)
                rows.extend(.09*ranked(np.maximum(0,abs(curv)*rad-1)))
                rows.extend(2.4*np.asarray(small_balls(W,h,rad)))
            rows.extend(.14*pr)
            return np.asarray(rows)
        zero=np.zeros(6*len(tc));sol=least_squares(residual,zero,bounds=(-plan['control_bound'],plan['control_bound']),
             max_nfev=plan['steps'],ftol=1e-5,xtol=1.5e-5,gtol=1e-5)
        doc['fit']=dict(evaluations=int(sol.nfev),cost=float(sol.cost),parameters=sol.x.reshape(len(tc),6).tolist(),
             initial_cost=float(np.linalg.norm(residual(zero))**2/2));write()
        for key,x in [('original',zero),('changed',sol.x)]:
            result=[];doc[key]=result
            for l,data in enumerate((full,fine)):
                Y=real(x,data)
                row=dict(common=previous.spectrum(Y),physical=read_geom(Y,data,True),fields=[])
                for j,(W,(_,s,u)) in enumerate(zip(Y,data)):
                    row['fields'].append(save(f'{key}-one-curved-join-{j}-{l}.npz',W=W,s=s,u=u))
                result.append(row);write()
        doc['status']='complete';doc['scope']='The all-time spindle rim inequality is interval certified. Full ruled-disk continuation for a sufficiently short fixed positive taper follows from the separately stated analytic existence and rolling support argument. The explicit numerical taper, optimized free join, common tensor, and geodesic/normal-ball grids are finite measurements.';write()
    except BaseException as exc:
        doc.update(status='partial',issue=repr(exc));write();raise

if __name__=='__main__':main()

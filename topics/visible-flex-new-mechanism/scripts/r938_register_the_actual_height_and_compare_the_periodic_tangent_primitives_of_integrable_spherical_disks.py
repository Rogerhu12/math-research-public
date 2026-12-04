"""Test integrable disjoint sphere ellipses at fixed original material labels and fixed metric."""
import json
from pathlib import Path
import sys
import time
import traceback
import numpy as np
from scipy.interpolate import BPoly
from scipy.optimize import brentq
from r938_twist_disjoint_equal_area_ellipses_of_the_registered_gauss_sphere_in_closed_form import Ellipse, EllipseFamily, EllipticFrame, Shear
from r938_register_the_polar_height_and_every_latitude_period_by_finite_area_maps_of_the_true_gauss_sphere import height_and_period, shape, whole
from r938_repair_the_returning_small_core_gauss_latitude_and_register_the_actual_height_of_both_tangent_columns import file_info, differential, inspect_ends, radial_samples

TAU=2*np.pi


def radial_cuts(S):
    cuts=list(S.breaks)+list(S.base.turn)+list(S.C.coordinate(S.C.knots))
    for si,a,b in S.ranges:
        i=int(si);g=S.base.segments[i];ya,yb=S.base.turn[i:i+2]
        for x in (a,b):
            if x==0 or x==1:
                cuts.append(ya if x==0 else yb)
            else:
                target=g.ta+x*g.d
                cuts.append(brentq(lambda y:float(S.radial([y])[2][0]-target),ya,yb))
    return np.unique(cuts)


def layout(S,cuts,spec):
    n,order,nu,shift=spec;nu=int(nu)
    x=np.unique(np.r_[cuts,np.linspace(0,S.T,int(n))])
    nodes,weights=np.polynomial.legendre.leggauss(int(order))
    y=((x[1:]+x[:-1])[:,None]/2+np.diff(x)[:,None]*nodes/2).ravel()
    dy=(np.diff(x)[:,None]*weights/2).ravel()
    u=TAU*(np.arange(nu)+shift)/nu
    arrays={k:[] for k in ('theta','z','phi','dt','dz','P')}
    for idx in np.array_split(np.arange(len(y)),max(1,len(y)//15)):
        W=S.evaluate(y[idx,None],u[None,:])
        N=W['N'].reshape(-1,3);nu0=W['N_u'].reshape(-1,3);ny0=W['N_y'].reshape(-1,3)
        z=N[:,2];dt=np.column_stack((np.cross(N,nu0)[:,2],np.cross(N,ny0)[:,2]))/(1-z*z)[:,None]
        vals=(np.arctan2(N[:,1],N[:,0]),z,W['phi'].ravel(),dt,np.column_stack((nu0[:,2],ny0[:,2])),np.repeat(S.radial(y[idx])[1],nu))
        for key,val in zip(arrays,vals):arrays[key].append(val)
    return dict(**{k:np.concatenate(v) for k,v in arrays.items()},y=y,dy=dy,u=u,nu=nu)


def height(G,M,amps,off):
    th,z,p=G['theta'],G['z'],G['phi']
    for o,a in zip(M,amps):
        th,z,p,_=o.pull(th,z,p,None,a)
    c,per=height_and_period(G,th,z,p,off)
    return c,per


def read(G,M,amps,off):
    th,z,p=G['theta'],G['z'],G['phi'];d=G['dt'],G['dz']
    for o,a in zip(M,amps):
        th,z,p,d=o.pull(th,z,p,d,a)
    c,per=height_and_period(G,th,z,p,off)
    curl,B=shape(G,th,z,p,d)
    return dict(centroid=c.tolist(),period=per,curl=curl,normal=B)


def primitive(Y,U,values,P):
    # Same Fourier reconstruction for both tangent columns. The mean of Uu is recorded.
    # pr is the periodic zero-mean angular primitive in radians of the material field.
    k=np.fft.fftfreq(len(U),d=1/len(U));inv=np.zeros(len(k),complex)
    ii=k!=0
    if len(k)%2==0:ii[len(k)//2]=False
    inv[ii]=1/(1j*k[ii])
    def pr(v):
        return np.fft.ifft(np.fft.fft(v,axis=1)*inv[None,:,None],axis=1).real
    uu=values['Uu'];uy=values['Uy'];flow=values['curl']
    mean=uu.mean(axis=1,keepdims=True)
    Xu=uu-mean;D=pr(flow);Xy=uy+D
    col=np.stack((Xu,Xy),axis=-1)/P[:,None,None,None]
    spec=np.linalg.eigvalsh(col.swapaxes(-1,-2)@col)
    err=np.max(abs(spec-1),axis=-1);i,j=np.unravel_index(np.argmax(err),err.shape)
    return dict(maximum_relative_gram=float(err[i,j]),station=[float(Y[i]),float(U[j])],
                largest_auxiliary_gradient_correction=float(np.max(np.linalg.norm(D,axis=-1)/P[:,None])),
                smallest_squared_stretch=float(spec[...,0].min()),largest_squared_stretch=float(spec[...,1].max()),
                true_numerical_period=float(TAU*np.linalg.norm(mean,axis=-1).max()))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());inp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    opt=cfg['ellipses'];doc=dict(status='enter',schemes=[],finalists=[],held=[],prior_implicit_steps=0,prior_LP=0,prior_spatial_solves=0);start=time.perf_counter_ns()
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;q=out/'partial.tmp';q.write_text(json.dumps(doc,allow_nan=False)+'\n');q.replace(out/'summary.json')
    try:
        save();inputs={}
        for k,val in cfg['input_objects'].items():
            q=inp/val['name']
            if file_info(q)!=val:raise ValueError('Different input '+k)
            inputs[k]=q
        F=Shear.load(inputs['frame'],inputs['parent'])
        with np.load(inputs['rims'],allow_pickle=False) as rim:
            ends=[rim['independent_left'],rim['independent_right']];ang=rim['independent_u']
            off=rim['left'][0].mean(axis=0)-rim['right'][0].mean(axis=0)+np.array(json.loads(inputs['summary'].read_text())['pose']['pole'])
        basis=BPoly.from_power_basis(F.base.h.f).c
        limits=[]
        for vec in (F.base.segments[0].zA,F.base.segments[-1].zB):
            a=basis@vec;limits.append([float(a.min()),float(a.max())])
        cuts=radial_cuts(F);G=layout(F,cuts,opt['screen'])
        baseline=read(G,[],[],off);doc.update(original=cfg['input_objects']['parent'],baseline=baseline,finite_hard_graph_height=limits,radial_cuts=cuts.tolist());save()
        pool=[];target=opt['height'];window=opt['height_window']
        for i,specs in enumerate(opt['schemes']):
            M=EllipseFamily(specs,np.zeros(len(specs))).orbits
            if any(o.z0-o.B<=limits[0][1] or o.z0+o.B>=limits[1][0] for o in M):
                raise ValueError('Ellipse reaches a finite hard Gauss graph')
            aa=np.linspace(-np.pi,np.pi,opt['amplitudes']);baseh=baseline['centroid'][2]
            drops=[]
            for o in M:
                hs=[height(G,[o],[a],off)[0][2]-baseh for a in aa]
                drops.append(np.array(hs))
            all_h=np.array(baseh)
            for d in drops:all_h=all_h[...,None]+d
            ii=np.argsort(abs(all_h-target).ravel())[:opt['probes_per_scheme']]
            # Also include actual sign changes across adjacent amplitudes of the last orbit.
            # For a fixed prefix every displacement belongs to a disjoint support.
            trials=[]
            for flat in ii:
                idx=list(np.unravel_index(flat,all_h.shape));vals=aa[idx].copy()
                trials.append(vals)
                pre=sum(d[j] for d,j in zip(drops[:-1],idx[:-1]))
                for b in (idx[-1]-1,idx[-1]+1):
                    if b<0 or b>=len(aa):continue
                    ha=baseh+pre+drops[-1][idx[-1]]-target;hb=baseh+pre+drops[-1][b]-target
                    if ha*hb<0:
                        root=brentq(lambda x:height(G,[M[-1]],[x],off)[0][2]+pre-target,*sorted([vals[-1],aa[b]]),xtol=1e-8)
                        v=vals.copy();v[-1]=root;trials.append(v);break
            distinct={}
            for v in trials:distinct.setdefault(tuple(np.round(v,8)),v)
            rows=[]
            for v in distinct.values():
                r=read(G,M,v,off);r['amplitudes']=v.tolist()
                r['analytic_map_norm_upper']=max(o.sphere_jacobian_bound(a) for o,a in zip(M,v))
                rows.append(r)
            def ranking(r):
                h=r['centroid'][2];gap=max(window[0]-h,h-window[1],0.)
                return (gap>0,gap,np.log1p(r['normal'])+np.log1p(r['curl'])+r['period'],abs(h-target))
            keep=sorted(rows,key=ranking)[:opt['rank_per_scheme']]
            # Keep the full independent-amplitude response, including the signed physical range.
            doc['schemes'].append(dict(case=i,specs=specs,amplitudes=aa.tolist(),single_orbit_height_changes=[x.tolist() for x in drops],
                sampled_additive_height_range=[float(all_h.min()),float(all_h.max())],new_trials=rows,retained=keep))
            pool.extend((i,r['amplitudes']) for r in keep);save()
        H=layout(F,cuts,opt['selection'])
        for i,v in pool:
            M=EllipseFamily(opt['schemes'][i],v).orbits;r=read(H,M,v,off)
            r.update(case=i,amplitudes=v,analytic_map_norm_upper=max(o.sphere_jacobian_bound(a) for o,a in zip(M,v)))
            doc['finalists'].append(r)
        save()
        selected=sorted(doc['finalists'],key=ranking)[:opt['retained']]
        held=layout(F,cuts,opt['held_height']);Y=np.unique(np.r_[radial_samples(F.base.F,opt['read_rows']),cuts,.02167627341654471])
        for j,r in enumerate(selected):
            i=r['case'];v=r['amplitudes'];X=EllipticFrame(F,opt['schemes'][i],v);M=X.map.orbits
            name=out/('complete-integrable-elliptic-gauss-frame-%d.npz'%j)
            X.archive(name,cfg['input_objects']['parent']['sha256'],cfg['input_objects']['frame']['sha256'])
            h=read(held,M,v,off);h.update(selection=r,definition=file_info(name),whole=[],rims=inspect_ends(X,ends,ang),
                finite_difference=differential(X,F.T*(np.arange(1,18)+.313)/19,TAU*(np.arange(17)*.121+.372),8e-7))
            doc['held'].append(h);save()
            for m,(nu,shift) in enumerate(opt['read_angles']):
                U=TAU*(np.arange(nu)+shift)/nu
                sh,vals=whole(X,Y,U)
                sh['periodic_primitive']=primitive(Y,U,vals,X.radial(Y)[1]);h['whole'].append(sh)
                if m==len(opt['read_angles'])-1:
                    field=out/('held-field-integrable-sphere-ellipses-%d.npz'%j);np.savez_compressed(field,y=Y,u=U,**vals);h['fields']=file_info(field)
                save()
        doc.update(status='complete_integrable_sphere_disks',scope='Only the complete finite frame is changed. Every ellipse fixes both source collars, has one closed rotation, and has an analytical sphere derivative bound. Height, periods, the primitive tangent columns and the projected metric are independent finite reads. Complete C2 position, curvature and the normal tube require additional work.');save()
    except BaseException as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
    finally:print('INTEGRABLE_SPHERE_DISKS_RESULT',json.dumps(doc,allow_nan=False),flush=True)


if __name__=='__main__':main()

"""Read the larger native endpoint once and fit genuinely signed, closed spatial mirror pairs on one radial metric."""
import hashlib
import itertools
import json
import sys
import time
import traceback
from pathlib import Path

import numpy as np
import r938_construct_both_signed_mirror_meridians_and_their_common_signed_gauss_radius_for_the_larger_marked_waist as signed


def plain(o):
    if isinstance(o,dict):return {k:plain(v) for k,v in o.items()}
    if isinstance(o,(list,tuple)):return [plain(v) for v in o]
    if isinstance(o,np.ndarray):return o.tolist()
    if isinstance(o,np.generic):return o.item()
    return o


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());arena=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    d=cfg['operator'];start=time.perf_counter_ns()
    doc=dict(status='entered',cases=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start
        p=out/'next.json';p.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    def emit(k,v):
        print('SIGNED_LARGER_WAIST_MERIDIANS',k,json.dumps(plain(v),allow_nan=False),flush=True)
    def archive(name,**kw):
        p=out/name;np.savez_compressed(p,**kw)
        with p.open('rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
        return dict(name=p.name,bytes=p.stat().st_size,sha256=sha)
    try:
        with np.load(arena/d['restart']) as f:
            frame=f['frame'];lmn=f['shape_lmn'];Pj,vj,ppj,qj=f['metric']
            W=f['native_six_physical_jets'];registered=f['registered_six_physical_jets'];ns=frame.shape[1]
            if ns!=16384 or abs(qj-.22)>1e-11 or len(registered)!=6:raise ValueError('Unexpected source register')
            j=np.array([0,ns//4]);i=np.arange(2);T=frame[1,j];X=frame[0,j]
            ends=np.column_stack((X[i,i],X[:,2]));theta=np.arctan2(T[:,2],-T[i,i])
            Kj=-ppj/Pj;ellhard=lmn[0,j];nend=Kj/ellhard
            initial=dict(Pj=Pj,vj=vj,Kj=Kj,ends=ends,theta=theta,raw_lmn=lmn[:,j],target_n=nend,
                raw_axis_normal=-frame[3,j],frame_axis_shape_product=lmn[0,j]*lmn[2,j],angular_mirror_frame_error=np.abs(W[2,j]-Pj*frame[2,j]).max())
        clouds=[[],[]];heldcloud=[[],[]]
        for z in d['cloud_stations']:
            with np.load(arena/f'larger-shoulder-16384-station-{z:03}.npz') as f:
                for ix,k in enumerate((0,3)):
                    data=f['frame'][k]*(1 if ix==0 else -1)
                    clouds[ix].append(data[::d['cloud_stride']])
                    heldcloud[ix].append(data[d['held_offset']::d['held_stride']])
        hard=tuple(np.vstack(g) for g in clouds);heldhard=tuple(np.vstack(g) for g in heldcloud)
        doc['hard_source']=initial;emit('hard',initial);save()
        candidates=[];roots=[];best=None
        for bends,es,tilt in itertools.product(d['bend_pairs'],d['end_speeds'],d['objectives']):
            curves=[signed.TurningMirror(theta[i],nend[i],bends[i],es,d['controls'],d['margin']) for i in range(2)]
            case=dict(index=len(doc['cases']),bend_pair=bends,end_speed=es,objective=tilt);doc['cases'].append(case)
            geom=signed.geometry(curves,ends,d['radius_range'],tilt)
            if geom is None:case['geometry']='infeasible';continue
            b,r,H=geom
            # Skip identical complete geometric inputs only. Different heading polynomials remain distinct.
            identity=tuple(np.round(np.r_[np.asarray(bends),es,r,H,b.ravel()],11))
            if identity in roots:case['geometry']='same_returned_controls';continue
            roots.append(identity);case.update(geometry='closed',r=r,H=H)
            clock=signed.SignedRadius(curves,b,r,Pj,vj,Kj,d['clock_controls'])
            x=np.unique(np.r_[np.linspace(0,1,d['work_points']),clock.knots])
            got=clock.solve(x)
            if got is None:
                case['clock']='infeasible';save();continue
            w,slack=got;case.update(clock='two_moments',shape_slack=slack)
            x=np.unique(np.r_[np.linspace(0,1,d['first_points']),clock.knots])
            A=clock.read(x,w,14);z=H-A['pos'][-1,:,1]
            oq=np.column_stack((A['pos'][-1,:,0],z))-ends
            four=signed.quarter(A,r);Xw,Nw=signed.world(A,H,hard);ball=signed.balls(Xw,Nw,r)
            shape=r*max(abs(A['n']).max(),abs(A['ell']).max())-1;radius=np.linalg.norm(Xw,axis=1).max()
            cross=np.where(A['K']>1e-11,A['n'][:,0]*A['n'][:,1],0).min()
            result=dict(r=r,H=H,R=A['lengths'],signed_K=[A['K'].min(),A['K'].max()],signed_n=[A['n'].min(axis=0),A['n'].max(axis=0)],
                signed_ell=[A['ell'].min(axis=0),A['ell'].max(axis=0)],actual_shape_excess=shape,
                actual_terminal_positions=oq,actual_terminal_clock=[A['P'][-1]-Pj,A['v'][-1]+vj],
                actual_hard_curvature=[A['K'][-1]-Kj,A['ell'][-1]-ellhard,A['n'][-1]-nend],
                actual_pole_curvature=A['K'][0]-np.prod(A['n'][0]),full_axis_gauss_error=np.max(abs(A['n']*A['ell']-A['K'][:,None])),
                positive_latitude_branch_product_min=cross,quarter_max=four.max(axis=1),quarter_worst_x=x[1:][np.argmax(four,axis=1)],
                world_max_radius=radius,origin_ball_excess=radius/r-5,ordered_balls=ball)
            score=max(shape,radius/r-5,max(a['penetration'] for a in ball)/r,r*np.max(four[1:]),four[0].max(),-cross)
            if not np.isfinite(score):raise ArithmeticError('Nonfinite physical merit')
            case.update(first=result,merit=score)
            fname=f'signed-larger-waist-closed-pair-{case["index"]:03}.npz'
            case['object']=archive(fname,b=b,r=r,H=H,w=w,w_knots=clock.knots,bend_pair=bends,end_speed=es,margin=d['margin'],
                ends=ends,hard_ell=ellhard,hard_n=nend,hard_theta=theta,hard_metric=[Pj,vj,ppj,Kj],quarter=four,
                **{k:v for k,v in A.items()})
            candidates.append((score,case['index'],curves,b,r,H,clock,w))
            if best is None or score<best:best=score;emit('work_best',dict(index=case['index'],merit=score,**result))
            save()
        doc['unique_geometries']=len(roots);doc['held']=[]
        for score,j,curves,b,r,H,clock,w in sorted(candidates,key=lambda t:t[0])[:d['held_count']]:
            x=np.unique(np.r_[0.,1.,(np.arange(d['held_points'])+.423)/d['held_points'],clock.knots])
            A=clock.read(x,w,22);four=signed.quarter(A,r);X,N=signed.world(A,H,heldhard);ball=signed.balls(X,N,r)
            z=H-A['pos'][-1,:,1];R=np.mean(A['lengths']);end=np.column_stack((A['pos'][-1,:,0],z))-ends
            peak=np.linalg.norm(X,axis=1).max();shape=r*max(abs(A['n']).max(),abs(A['ell']).max())-1
            source=doc['cases'][j]
            obj=archive(f'signed-larger-waist-independent-held-{j:03}.npz',
                b=b,r=r,H=H,w=w,w_knots=clock.knots,bend_pair=source['bend_pair'],end_speed=source['end_speed'],
                ends=ends,hard_n=nend,hard_ell=ellhard,hard_theta=theta,hard_metric=[Pj,vj,ppj,Kj],quarter=four,**A)
            rec=dict(index=j,h=H,r=r,lengths=A['lengths'],measured_endpoint_error=end,
                physical_clock_residual=[A['P'][-1]-Pj,A['v'][-1]+vj],hard_shape_residual=[A['ell'][-1]-ellhard,A['n'][-1]-nend],
                k=[A['K'].min(),A['K'].max()],actual_shape_excess=shape,quarter_max=four.max(axis=1),
                quarter_sites=x[1:][np.argmax(four,axis=1)],radius=peak,origin_ball_excess=peak/r-5,
                true_arc_evaluation_residual=A['arc_error'],ordered_balls=ball,object=obj)
            doc['held'].append(rec);emit('held',rec);save()
        doc['status']='complete';save()
        emit('counts',dict(geometric_LPs=len(doc['cases']),unique_geometries=len(roots),common_signed_clocks=len(candidates),independent_fields=len(doc['held'])))
    except BaseException as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise


if __name__=='__main__':
    main()

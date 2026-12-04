"""Keep the true cap and reference, change its proper pose and fit the complete annular position."""
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import time
import traceback
import numpy as np
from flint import arb,ctx
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import linprog
import r938_move_the_registered_spindle_cap_in_space_and_change_both_material_coordinates_of_its_complete_annulus as joint
import r938_bound_the_gaussian_curvature_and_tilted_geodesic_gates_of_a_new_exact_spindle_clock as gates

sp=joint.sp


def hard_pieces(files,P,H,st):
    # Match the unchanged hard sampler's first, shoulder-only block exactly.
    X,N=sp.hard_samples(files[4],files[5],files[6],P,H,*st)
    with np.load(files[4],allow_pickle=False) as q:
        W=q['six_at_labels'].transpose(1,0,2,3)[:,::st[0],::st[1]]
        n=np.linalg.norm(np.cross(W[2],W[1]),axis=-1);cut=np.count_nonzero(n>1e-10)
        first=W[0][n>1e-10]
    if not np.array_equal(first,X[:cut]):raise ValueError('The two independently moving hard pieces were not separated')
    return (X[:cut],N[:cut]),(X[cut:],N[cut:])


def regularizer(m,opt):
    t=np.linspace(0,m.L,opt['penalty_nodes']);ans=[]
    v=(1+m.freq)
    for j in range(5):
        fn=v if j in (1,3) else m.freq
        weight=opt['label_regularizer'] if j<2 else opt['world_regularizer']
        for k in range(len(fn)):
            for i in range(3):
                R=m.basis.spline(t,nu=i)/np.sqrt(len(t));d=np.zeros((len(t),m.n))
                indices=7+j*m.block+k+np.arange(m.nr)*m.nm
                factor=weight[i]*(1.+fn[k]**2/(2+i)**2)
                d[:,indices]=R*factor*(m.L if j==0 else 1.)
                ans.append(d)
    A=np.zeros((7,m.n));A[:,:7]=np.diag(opt['pose_regularizer'])
    return np.vstack([A,*ans])


def magnitude(rep):
    return np.max([[w['gram'],max(w['k_diameter_lower']/10-1,0.),5*w['penetration'][0]/w['pole_height'],
                    5*w['penetration'][1]/w['pole_height'],*w['column_errors'],max(w['maximum_center_radius']/1.25-1,0.)] for w in rep],axis=0)


def proposals(m,D,r,fam,x,S,opt,trust,include_newton=True):
    n=m.n;B=m.block;out=[]
    for name,mask in [('new_pose_and_free_world',np.r_[np.ones(7),np.zeros(2*B),np.ones(3*B)].astype(bool)),
                      ('both_material_coordinates',np.r_[np.zeros(6),np.ones(1+2*B),np.zeros(3*B)].astype(bool)),
                      ('coupled_pose_labels_world',np.ones(n,bool))]:
        if not include_newton:continue
        w=np.zeros(len(r))
        for k,g in enumerate(opt['families']):
            ids=fam==k;v=abs(r[ids])
            if len(v):w[ids]=g*(.25+2*(v/max(max(v),.015))**2)/np.sqrt(len(v))
        U=D[:,mask]*w[:,None];A=S[:,mask];rhs=-U.T@(w*r)
        q=np.zeros(n);q[mask]=cho_solve(cho_factor(U.T@U+A.T@A+np.eye(mask.sum())*opt['ridge'],check_finite=False),rhs,check_finite=False)
        q[5]=np.clip(q[5],1.205-m.H-x[5],1.22-m.H-x[5])
        out.append((name,q))
    ids=[]
    for k in range(6):
        idx=np.flatnonzero(fam==k);ids.extend(idx[np.argsort(-abs(r[idx]))[:opt['active']]])
    ids=np.array(ids,int);sg=np.where(r[ids]<0,-1.,1.);A=D[ids]*sg[:,None];tag=np.eye(6)[fam[ids]];work=fam[ids]<3
    H=np.vstack((np.c_[A,-tag],np.c_[-A[work],-tag[work]],np.c_[S,np.zeros((len(S),6))],np.c_[-S,np.zeros((len(S),6))]))
    rhs=np.r_[-abs(r[ids]),abs(r[ids][work]),np.full(2*len(S),trust*opt['smooth_box'])]
    limits=np.r_[opt['pose_steps'],np.repeat(opt['field_steps'],B)]*trust
    bounds=[(-d,d) for d in limits]+[(0,None)]*6
    bounds[5]=(max(-limits[5],1.205-m.H-x[5]),min(limits[5],1.22-m.H-x[5]))
    res=linprog(np.r_[np.zeros(n),opt['epigraph']],A_ub=H,b_ub=rhs,bounds=bounds,method='highs',options={'time_limit':45})
    if res.success:out.append(('joint_metric_curvature_contact_exchange',res.x[:n]))
    return out,dict(success=bool(res.success),message=str(res.message),rows=len(rhs),objective=float(res.fun) if res.success else None)


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','parent','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());op=cfg['operator'];out=a.out;out.mkdir(exist_ok=True)
    ctx.prec=160;clock=time.perf_counter_ns();doc=dict(status='restore',old_parameters_resolved=0,old_trials=0,new_metric_selections=0,steps=[],held=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-clock;p=out/'summary.tmp'
        p.write_text(json.dumps(doc,allow_nan=False)+'\n');p.replace(out/'summary.json')
    try:
        files=[];save()
        for pin in cfg['files']:
            p=a.parent/pin.get('as_name',pin['name']);files.append(p)
            with p.open('rb') as fd:
                if p.stat().st_size!=pin['bytes'] or hashlib.file_digest(fd,'sha256').hexdigest()!=pin['sha256']:raise ValueError('Paid object changed')
        definition=json.loads(files[0].read_bytes());paid=json.loads(files[3].read_bytes());prev=json.loads(files[9].read_bytes())
        fid=cfg['files'][0]['sha256']
        if fid!='62777038c4accc6a25a8f57e6adb60521aff23dea62c9709b198e964ed26ed77' or prev['fixed_metric']!=fid or prev['status']!='complete_homothetic_latitude_and_angular_register':raise ValueError('Wrong common reference or inherited complete chart')
        sel=gates.sel;ref=definition['original_radius'];clk=definition['metric'];knobs=paid['selected']['knobs']
        left=list(map(arb,paid['true_initial_metric_jets']));right=sel.ar(F(ref['v1']))+arb(paid['endpoint_corrections'][1][1])
        M=sel.Material(ref,left,right,dict(clock_knots=clk['clock_knots'],endpoint_fraction=clk['collar_fraction']))
        M.delta=[[arb(v) for v in w] for w in paid['endpoint_corrections']];M.center=np.array([[float(v.mid()) for v in row] for row in M.delta])
        H=float(F(definition['H']));P=float(F(definition['P']))
        model=joint.Model(M,knobs,sp.Basis(M.L,op['knots'],1),op['frequencies'],H);smooth=regularizer(model,op)
        hs=[hard_pieces(files,P,H,q) for q in (op['work_hard'],op['full_hard'])]
        work=[];hold=[];full=[];inputs=[];continuity=[]
        for i in range(2):
            with np.load(files[1+i],allow_pickle=False) as raw,np.load(files[7+i],allow_pickle=False) as f:
                t=f['material_t'];u=f['material_u'];X=f['material_six']
                if not np.array_equal(raw['material_s'],t) or not np.array_equal(raw['material_u'],f['preliminary_u']):raise ValueError('Changed preimage of the inherited angular register')
                history={k:f[k] for k in f.files if 'controls' in k or k=='scale_height_angle'};continuity.append(history)
                if i and any(not np.array_equal(z,continuity[0][k]) for k,z in history.items()):raise ValueError('Distinct parent coefficients on the two grids')
                row,col=np.indices(t.shape);sr,su,dr,du=op['sample'][i]
                mask=((row%sr)==dr)&((col%su)==du);reserve=((row*19+col*23)%11<2)&~mask
                def grid(sel,h):return joint.Layout(model,t[sel],u[sel],X[:,sel],h)
                work.append(grid(mask,hs[0]));hold.append(grid(reserve,hs[1]));full.append(grid(np.ones_like(mask),hs[1]))
                inputs.append((t,u,X))
        x=np.zeros(model.n);weights=np.asarray(op['score_weights'])
        def measure(grids,x):
            r=[g.read(x) for g in grids];p=magnitude(r);return float(weights@np.log1p(p)),p,r
        score,peaks,base=measure(work,x);origin=peaks.copy()
        doc.update(fixed_metric=fid,controls=model.n,work_sizes=[len(g.t) for g in work],initial_score=score,initial=base)
        stalls=0;save()
        for it in range(op['iterations']):
            trust=op['trust_levels'][min(stalls,len(op['trust_levels'])-1)]
            part=[g.derivative_rows(x,op) for g in work]
            D,r,fam=[np.concatenate([q[j] for q in part]) for j in range(3)]
            ds,lp=proposals(model,D,r,fam,x,smooth,op,trust,include_newton=stalls==0);rec=dict(iteration=it,lp=lp,proposals={n:v.tolist() for n,v in ds},trials=[],accepted=False)
            if it==0:
                v=np.sin(.419*(np.arange(model.n)+1))
                for g,q in zip(work,part,strict=True):
                    eps=2e-7
                    f=lambda z:np.concatenate(g.moments(g.state(z)))
                    err=float(max(abs((f(x+v*eps)-f(x-v*eps))/(2*eps)-q[0][q[2]<3]@v)))
                    rec.setdefault('metric_differential',[]).append(err)
            doc['steps'].append(rec);save();best=None
            for name,d in ds:
                # Make a direction usable as a finite step in the allowed pose and
                # label window, before comparing different positive step fractions.
                shrink=1.
                while shrink>2**-17 and not model.guard(x+shrink*d)[0]:shrink*=.5
                if shrink<=2**-17:
                    rec['trials'].append(dict(name=name,feasible_direction=False));continue
                for f in op['fractions']:
                    delta=shrink*f;y=x+delta*d;ok,proof=model.guard(y)
                    if not ok:
                        rec['trials'].append(dict(name=name,delta=delta,feasible_chart=False));continue
                    try:value,p,reps=measure(work,y)
                    except (ValueError,np.linalg.LinAlgError) as err:
                        rec['trials'].append(dict(name=name,delta=delta,error=str(err)));continue
                    cap=np.minimum(origin,peaks)+np.array(op['budget']);take=bool(np.all(p<=cap))
                    rec['trials'].append(dict(name=name,delta=delta,proposal_scale=shrink,score=value,peaks=p.tolist(),budget=take,pose=y[:7].tolist()))
                    if take and value<score-op['gain'] and (best is None or value<best[0]):best=value,p,y,name,delta
                save()
            if best is not None:
                score,peaks,x,name,f=best;rec.update(accepted=True,name=name,scale=f,score=score,peaks=peaks.tolist(),selected=x.tolist());stalls=0
                np.savez(out/'selected-free-pose-and-chart.npz',controls=x,radial_knots=op['knots'],frequencies=model.freq)
            else:stalls+=1
            save()
            if stalls>=len(op['trust_levels']):break
        doc['global_pose_and_chart']=model.guard(x)[1];doc['pose_and_phase']=x[:7].tolist()
        O=joint.rotation(x[:3],np.ones(1))[0][0];doc['proper_rotation']=O.tolist();doc['det_rotation']=float(np.linalg.det(O))
        np.savez(out/'selected-free-pose-and-chart.npz',controls=x,radial_knots=op['knots'],frequencies=model.freq)
        for i,g in enumerate(full):
            raw_t,raw_u,base=inputs[i];z=g.state(x);t=z['t'][0].reshape(raw_t.shape);u=z['u'][0].reshape(raw_u.shape)
            W=z['W'].reshape(base.shape);expect=base[:,[0,-1]].copy()
            expect[:,1]=expect[:,1]@O.T;expect[0,1]+=model.q+x[3:6]-O@model.q
            seam=np.max(np.linalg.norm(W[:,[0,-1]]-expect,axis=-1),axis=2)
            if np.max(seam)>2e-10 or np.max(abs(t[[0,-1]]-raw_t[[0,-1]]))>1e-12 or np.max(abs(u[0]-raw_u[0]))>1e-12 or np.max(abs(u[-1]-raw_u[-1]-x[6]))>2e-12:raise ArithmeticError('Hard six-jet or its material labels changed inconsistently')
            lam=z['lam'].reshape(raw_t.shape);lp=z['lp'].reshape(raw_t.shape);arc=W.copy()
            arc[1]=W[1]/lam[...,None];arc[3]=W[3]/lam[...,None]**2-W[1]*lp[...,None]/lam[...,None]**3;arc[4]=W[4]/lam[...,None]
            path=out/('complete-free-pose-spindle-on-two-material-labels-%d.npz'%i)
            np.savez_compressed(path,material_t=t,material_u=u,preliminary_t=raw_t,preliminary_u=raw_u,material_six=W,arc_six=arc,
                proper_rotation=O,pole=model.q+x[3:6],phase=x[6],pose_world_label_controls=x,radial_knots=op['knots'],
                frequencies=model.freq,**continuity[i])
            doc['held'].append(dict(shape=list(t.shape),seams=seam.tolist(),initial=g.read(np.zeros_like(x)),full=g.read(x),held_back=hold[i].read(x),
                material_shift=[float(np.max(abs(t-raw_t))),float(np.max(abs(u-raw_u)))],object=dict(name=path.name,bytes=path.stat().st_size,sha256=hashlib.sha256(path.read_bytes()).hexdigest())));save()
        doc.update(status='full_spindle_with_seven_receiver_pose_and_two_angular_material_labels',
            scope='One fixed material reference. Each candidate moves one true cap by one proper pose and one phase. The two independent material labels form a global orientation-preserving map. Both held grids use all six derivatives of a single composed position. Shape, distance and normal-ball tests are sampled.');save()
    except Exception as err:
        doc.update(status='failed',error=str(err),traceback=traceback.format_exc());save();raise

if __name__=='__main__':main()

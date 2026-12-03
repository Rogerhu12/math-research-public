"""Use the actual marked rims and 1aec state to choose one safe reference and change the geometry on its full bridge."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import traceback

import numpy as np
from scipy.interpolate import BPoly
import r938_choose_one_curvature_bounded_metric_from_the_true_two_ends_and_their_common_meridian_length as prof
import r938_exchange_the_fixed_safe_meridian_and_both_normal_ball_constraints_on_the_full_left_released_bridge as cones
phys=cones.phys;old=cones.old


def original_disk(z,t,u,T):
    arc=z['arc'];C=z['coefficients'];r=T-t;rim=float(z['rim']);ext=float(z['ext_linear'])
    if not 0<r<rim+ext:raise ValueError('The selected true hard disk boundary has left the linear meridian register')
    h=np.diff(arc)[:,None,None]
    B=np.stack((C[:-1,0],C[:-1,0]+h*C[:-1,1]/5,C[:-1,0]+2*h*C[:-1,1]/5+h*h*C[:-1,2]/20,
        C[1:,0]-2*h*C[1:,1]/5+h*h*C[1:,2]/20,C[1:,0]-h*C[1:,1]/5,C[1:,0]))
    P=BPoly(B,arc,extrapolate=False);k=np.arange(C.shape[2]);eu=np.exp(1j*np.outer(u,k))
    Y=np.stack([((eu*(1j*k)**j)@P(r,nu=i)).real*(-1)**i for i,j in phys.ORD])
    if np.max(np.linalg.norm(Y[0],axis=-1))>=float(z['clip_start']):raise ValueError('Hard rim reaches the spatial clip')
    return Y


def compact(groups,stride):
    small=[]
    for i,g in enumerate(groups):
        ids=np.unique(np.r_[0,np.arange(i%stride,len(g['t']),stride),len(g['t'])-1])
        n=g['u'].shape[1];col=np.arange(min(96,n))*n//min(96,n)
        small.append(dict(t=g['t'][ids],u=g['u'][ids][:,col],J=g['J'][:,ids][:,:,col],H=g['H'][ids]))
    return small


def cloud_from(groups,prefix,pt,pu,op,high=False):
    t=[];u=[];J=[]
    for g in groups:
        n=g['u'].shape[1];ct=op['cloud_rings']*(2 if high else 1);cu=op['cloud_angles']*(2 if high else 1)
        i=np.unique(np.linspace(0,len(g['t'])-1,min(len(g['t']),ct),dtype=int));j=np.arange(min(cu,n))*n//min(cu,n)
        tt,uu=np.broadcast_arrays(g['t'][i,None],g['u'][i][:,j])
        t.extend(tt.ravel());u.extend(uu.ravel());J.append(g['J'][:,i][:,:,j].reshape(6,-1,3))
    ci=np.arange(0,len(pt),2 if high else 4);cj=np.arange(0,len(pu),3 if high else 6)
    tt,uu=np.broadcast_arrays(pt[ci,None],pu[None,cj]);t.extend(tt.ravel());u.extend(uu.ravel())
    J.append(prefix[:,ci][:,:,cj].reshape(6,-1,3))
    pole=np.zeros((6,1,3));pole[0,0,2]=op['height'];pole[1,0,0]=1;pole[2,0,1]=-1
    t.append(op['T']);u.append(0.);J.append(pole)
    return (np.array(t),np.array(u)),np.concatenate(J,axis=1)


def work(gs,F,op,prior):
    avail={}
    for o,g in enumerate(gs):
        for i,t in enumerate(g['t']):
            if F.A<t<F.B and (t not in avail or g['u'].shape[1]>avail[t][0]):avail[t]=(g['u'].shape[1],o,i)
    ts=np.array(sorted(avail));extra=[v[1][1] for v in (prior['fixed_common'],prior['curvature']) if v[1] is not None]
    extra.extend([prior['ordered_phase'][1][0]] if prior['ordered_phase'][1] else [])
    selected=np.unique([ts[np.argmin(abs(ts-x))] for x in np.r_[np.linspace(F.A,F.B,op['working_rings']),op['focus'],extra]])
    allT=[];allU=[];allJ=[];allH=[]
    for t in selected:
        n,o,i=avail[t];g=gs[o];m=min(n,op['working_angles']);j=np.arange(m)*n//m
        allT.extend([t]*m);allU.extend(g['u'][i,j]);allH.extend([g['H'][i]]*m);allJ.append(g['J'][:,i,j])
    return np.array(allT),np.array(allU),np.concatenate(allJ,axis=1),np.array(allH)


def evaluate(groups,F,c,cloud,anchor,op,write=None):
    k=[op['prefix_curvature'],None];common=[op['prefix_common'],None];flow=[.23*(op['height']-op['reach']),None]
    diameter=[max(op['prefix_diameter'],2*op['height']),None];rings={};files=[];cap_slices=[]
    for i,g in enumerate(groups):
        t,u=np.broadcast_arrays(g['t'][:,None],g['u']);J=F.field(t,u,g['J'],c)
        A,G,N,area,ev,dirs=phys.geom(J);H=g['H'];Q=G/H[:,None,:,None]/H[:,None,None,:]
        strain=abs(np.linalg.eigvalsh(Q)-1).max(-1)
        support=phys.dot((J[0]-op['reach']*N)*np.array([1.,1.,.23]),N)
        cur=abs(ev).max(axis=-1);D=2*np.linalg.norm(J[0],axis=-1)
        for val,target,lower in ((strain,common,False),(support,flow,True),(cur,k,False),(D,diameter,False)):
            j,h=np.unravel_index((np.argmin if lower else np.argmax)(val),val.shape)
            extrem=float(val[j,h])
            if (extrem<target[0]) if lower else (extrem>target[0]):target[:]=[extrem,[i,float(t[j,h]),float(u[j,h])]]
        for lo,hi in zip(op['peak_regions'][:-1],op['peak_regions'][1:],strict=True):
            ir=np.flatnonzero((g['t']>=lo)&(g['t']<=hi))
            if len(ir):
                j,h=np.unravel_index(np.argmax(cur[ir]),cur[ir].shape);ii=ir[j]
                cap_slices.append(dict(interval=[lo,hi],layout=i,t=float(t[ii,h]),u=float(u[ii,h]),k=float(cur[ii,h])))
        for j,s in enumerate(g['t']):rings.setdefault(float(s),[]).append((G[j,:,0,0],G[j,:,0,1],G[j,:,1,1],u[j]))
        if write is not None:files.append(old.record(write/f'safe-reference-accepted-sphere-{i}.npz',
            t=g['t'],material_theta=u,H=H,registered_six=J,old_state=op['parent_state']))
    phase=[op['prefix_phase'],None];opt=[op['prefix_common'],None]
    for t,vs in rings.items():
        E,Q,U,theta=[np.concatenate(v) for v in zip(*vs,strict=True)];e,i,j=old.ordered(E,Q,U);h,*_=old.common_ring(E,Q,U)
        if e>phase[0]:phase=[float(e),[t,float(theta[i]),float(theta[j])]]
        if h>opt[0]:opt=[float(h),t]
    j=F.field(*cloud,anchor,c);report,_=phys.signed_pairs(j,op['reach'])
    for rec in report:
        n=len(cloud[0]);a=rec['source'];b=rec['target']
        rec['physical_labels']=[[float(cloud[0][v%n]),float(cloud[1][v%n]),bool(v>=n)] for v in (a,b)]
    sel=[]
    for a in zip(op['peak_regions'][:-1],op['peak_regions'][1:],strict=True):
        rr=[v for v in cap_slices if tuple(v['interval'])==a]
        if rr:sel.append(max(rr,key=lambda x:x['k']))
    return dict(fixed_common=common,reoptimized_common=opt,ordered_phase=phase,curvature=k,
                weighted_flow_free=flow,Dsample=diameter,balls=report,regional_maxima=sel,native_rings=len(rings),files=files)


def merit(r,op):
    R=op['reach'];g=np.log1p(r['fixed_common'][0]);p=np.log1p(r['ordered_phase'][0])
    c=np.log(max(1,R*r['curvature'][0]));bi=np.log1p(np.maximum(0,-np.array([b['margin'] for b in r['balls']]))/R)
    budget=max(c,max(bi));score=max(1.5*g,p,budget)+.3*(1.5*g+p+c)+.6*sum(bi)
    return float(score),float(budget)


def main():
    pa=argparse.ArgumentParser()
    for k in ('config','input','out'):pa.add_argument('--'+k,type=Path,required=True)
    args=pa.parse_args();cfg=json.loads(args.config.read_bytes());op=cfg['model'];out=args.out;out.mkdir(exist_ok=True,parents=True)
    tic=time.perf_counter_ns();doc=dict(status='entered',old_solve_or_disk_development=0,stages=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-tic;p=out/'summary.tmp';p.write_text(json.dumps(doc,allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:
        p=cfg['parent'];folder=args.input/'parent';before=json.loads(old.checked(folder,p['summary']).read_bytes())
        if before['state']!=p['state'] or before['final']['files']!=p['maps'] or p['state']['sha256']!=op['parent_state']:
            raise ValueError('Wrong two-coordinate ancestor')
        old.checked(folder,p['state']);gs=[]
        for item in p['maps']:
            with np.load(old.checked(folder,item),allow_pickle=False) as z:gs.append(dict(t=z['t'].copy(),u=z['material_theta'].copy(),J=z['registered_six'].copy()))
        with np.load(old.checked(args.input/'prefix',cfg['prefix']['field']),allow_pickle=False) as z:
            ts=z['t'][:69].copy();u=z['u'].copy();JJ=z['jets'][:69].transpose(1,0,2,3).copy()
        if abs(ts[-1]-op['A'])>3e-13 or JJ.shape[1:3]!=(len(ts),len(u)):raise ValueError('Wrong underlying cut-68 material ring')
        with np.load(old.checked(args.input/'disk',cfg['disk']['field']),allow_pickle=False) as z:
            hard=prof.HardData(z,op);right=original_disk(z,op['B'],u,op['T'])
        left=JJ[:,-1];ref,geometry=prof.choose(gs,u,left,right,hard,op)
        doc.update(endpoint_geometry=geometry,parent_state=p['state'],prior_five_grid=before['final'])
        rim=old.record(out/'actual-two-boundary-rims-and-intrinsic-radius-jets.npz',u=u,left_six=left,right_six=right,
                       A=op['A'],B=op['B'],radius_two_jets=hard.ends)
        doc['rims']=rim;save()
        if ref is None:
            doc.update(status='completed the new endpoint and reference tests without a qualifying common-length candidate',
              scope='The sampled directional lower bounds and the finite search for strict mirror windows do not exclude other registrations or all spatial bridges.')
            save();return
        doc['profile']=old.record(out/'one-safe-spatial-meridian.npz',A=op['A'],B=op['B'],L=ref.L,pace=ref.pace,
                    exact_middle_pace=geometry['exact_positive_middle_pace'],p_controls=ref.basic,zero_jet_radius_correction=ref.extra,
                    exact_K_control_margins=geometry['exact_control_margins'],analytic_Smyth_parameters=[hard.P,hard.c,hard.W])
        # Every spatial candidate sees the same full reference, evaluated once at all old material stations.
        all_times=np.unique(np.concatenate([g['t'] for g in gs]));hs=ref.at(all_times)
        for g in gs:g['H']=hs[np.searchsorted(all_times,g['t'])]
        F=phys.Shape(op);c=np.zeros(F.size);small=compact(gs,2)
        cloud,base=cloud_from(small,JJ,ts,u,op);fullc,fullb=cloud_from(gs,JJ,ts,u,op,True)
        doc['on_new_reference']=evaluate(gs,F,c,fullc,fullb,op);cur=evaluate(small,F,c,cloud,base,op);save()
        for i,factor in enumerate(op['stage_target_fractions']):
            t,theta,Y,H=work(gs,F,op,cur)
            model=cones.Cone(F,t,theta,Y,H,cloud,base,c,cur,op,factor);rec=dict(stage=i,working_sites=len(t),exchanges=[],trials=[])
            doc['stages'].append(rec);save()
            def checkpoint(d,meta):
                if d is not None:meta['file']=old.record(out/f'physical-signed-ball-direction-{i}-{meta["exchange"]}.npz',c=c,dx=d)
                rec['exchanges'].append(meta);save()
            ds=model.directions(checkpoint);score,budget=merit(cur,op);best=None
            for j,d in enumerate(ds):
                for alpha in op['fractions']:
                    x=c+alpha*d
                    if not F.exact_ball(x)['passed']:continue
                    try:z=evaluate(small,F,x,cloud,base,op);a,b=merit(z,op)
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as err:
                        rec['trials'].append(dict(exchange=j,fraction=alpha,exception=repr(err)));save();continue
                    rec['trials'].append(dict(exchange=j,fraction=alpha,actual=z,objective=a,geometry=b));save()
                    if b<=budget+1.e-7 and a<score-1.e-7 and z['weighted_flow_free'][0]>0 and (best is None or a<best[0]):
                        best=a,b,x,z,j,alpha
            if best is not None:score,budget,c,cur,j,alpha=best;rec['accepted']=[j,alpha]
            else:rec['accepted']=None
            rec['state']=old.record(out/f'safe-geometry-stage-{i}.npz',controls=c);save()
        doc['ball_certificate']=F.exact_ball(c)
        doc['state']=old.record(out/'safe-meridian-full-left-and-signed-balls.npz',controls=c,parent=op['parent_state'],
                               profile=doc['profile']['sha256'],model=json.dumps(op,sort_keys=True))
        doc['final']=evaluate(gs,F,c,fullc,fullb,op,out);doc['status']='complete'
        doc['scope']='The registered position inherits the entire old sphere. A single compact C2 Cartesian displacement releases both left and right curvature peaks. The signed balls and phase tests are sampled; the origin bound and the selected intrinsic absolute-K bound are continuous.'
        save()
    except Exception as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
if __name__=='__main__':main()

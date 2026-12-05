"""Actual finite-step acceptance for the nonround, off-center cap placements."""
import argparse
import json
import time
from pathlib import Path

import numpy as np
from flint import ctx
from scipy.optimize import linprog
import r939_release_the_two_terminal_spherical_material_disks_by_independent_nonround_spindle_bendings_off_axis_subdisks_and_world_poses as pose


def groups(check):
    return {g:float(min(v for k,v in check.items() if k[0]==g)) for g in ('domain','path','ball','height')}


def objective(m,x,steps):
    val,w=pose.old.rigid.rms_proposal(m.old,m.marks(x),steps)
    return float(val),w


def robust(m,held,start,goal,tune):
    x=start.copy();dim=len(x);identity=np.eye(dim);hist=[]
    bounds=[(-1.,1.),(-1.,1.),(.55,1.65),(-.98,.98),(-.98,.98),(-1.3,2.5),(.58,1.25),(-.38,.38),(-.38,.38)]*2
    sd=np.tile([.050,.050,.036,.060,.060,.10,.065,.060,.060],2)*tune
    eps=2.e-6
    def assess(z):
        first=m.screen(z);second=held.screen(z)
        return first,second,min(min(first.values()),min(second.values()))
    work,dense,initial=assess(x);val,w=objective(m,x,500)
    initial_info=dict(margins=[groups(work),groups(dense)],score=np.sqrt(val))
    active=[set(),set()];trust=1.;calls=0
    for it in range(100):
        before=min(min(work.values()),min(dense.values()))
        keys=[]
        for a,r in zip(active,(work,dense)):
            # Keep all violated rows and the six worst members of each
            # current class. Earlier active rows stay in the model.
            for g in ('domain','path','ball','height'):
                family=sorted((z,k) for k,z in r.items() if k[0]==g)
                a.update(k for z,k in family[:8]);a.update(k for z,k in family if z<.0004)
            keys.append(sorted(a))
        ca=lambda z:np.r_[m.fixed(z,keys[0]),held.fixed(z,keys[1])]
        f0=ca(x);J=np.stack([(ca(x+eps*e)-ca(x-eps*e))/(2*eps) for e in identity],axis=1)
        X=m.old-w@m.old;Y=m.marks(x);Y-=w@Y
        l,_,vt=np.linalg.svd((X*w[:,None]).T@Y);res=Y-X@(l@vt)
        jac=np.array([np.sum(w[:,None]*res*(m.marks(x+eps*e)-m.marks(x-eps*e)))/eps for e in identity])
        size=sd*trust
        lo=(np.asarray([b[0] for b in bounds])-x)/size;hi=(np.asarray([b[1] for b in bounds])-x)/size
        bb=list(zip(np.maximum(-1.,lo),np.minimum(1.,hi)))+[(0.,None)]
        opt=linprog(np.r_[-jac*size,200.],A_ub=np.c_[-J*size,-np.ones(len(f0))],
                    b_ub=f0-2.e-6,bounds=bb,method='highs')
        if not opt.success:raise ArithmeticError(opt.message)
        direction=opt.x[:-1]*size
        score0=val-200*max(0.,-before);winner=None;tested=[]
        for frac in (1.,.64,.40,.25,.15,.09,.05,.025,.012):
            z=x+frac*direction;ww,hh,mn=assess(z);calls+=1
            value,weights=objective(m,z,500);merit=value-200*max(0.,-mn)
            tested.append([frac,float(mn),float(np.sqrt(max(value,0.)))])
            # Once a tested pair is feasible on both actual layouts,
            # subsequent accepted pairs must meet both of them as well.
            legal=(mn>=0 if before>=0 else (mn>before+1e-9 or mn>=-1.e-8))
            if legal and merit>score0+2.e-10:
                if winner is None or merit>winner[0]:winner=(merit,z,ww,hh,value,weights,frac)
        item=dict(iteration=it,old_margin=before,proposed_step=float(np.linalg.norm(direction)),tries=tested)
        hist.append(item)
        if winner is None:
            trust*=.4
            if trust<.015 or np.linalg.norm(direction)<2e-9:break
            continue
        _,x,work,dense,val,w,amp=winner
        item.update(accepted=amp,pose=x.reshape(2,9).tolist(),margins=[groups(work),groups(dense)])
        before=min(min(work.values()),min(dense.values()))
        if val>(goal+.0002)**2 and before>=0:break
        trust=min(1.,trust*(1.12 if amp>.55 else .94))
    return x,initial_info,hist,calls


def run(a,c):
    ctx.prec=192;tic=time.perf_counter();cfg=c['full_disk_pose']
    v=pose.v;raw=v.yaw.receiver.op.prior.before.read(a.input/'native',c['native']['samples'])
    wide=v.yaw.receiver.old.ports.world.Wide(raw,2)
    doc=dict(status='running',cases=[])
    def flush():
        doc['seconds']=time.perf_counter()-tic
        (a.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    flush()
    for case in cfg['cases']:
        if case['source']=='clean':
            with np.load(a.input/'graph_return'/c['graph_return']['vertices']['name']) as z:L,H,marks=z['lo'],z['hi'],z['marks']
            with np.load(a.input/'graph_return'/c['graph_return']['paths']['name']) as z:U=z['upper']/int(z['scale'])
        else:
            with np.load(a.input/'changed_paths'/case['file']) as z:L,H,marks,U=z['lo'],z['hi'],z['marks'],z['upper']/int(z['scale'])
        model=pose.Model(wide,L,H,marks,U,case,case['shift']);held=pose.Model(wide,L,H,marks,U,case,case['shift'],True)
        rec=dict(case=case['source'],shift=case['shift'],candidates=[]);doc['cases'].append(rec)
        for seed in case['seeds']:
            x,initial,hist,calls=robust(model,held,np.asarray(seed).reshape(18),case['goal'],case['trust'])
            p,q=x.reshape(2,9);work=groups(model.screen(x));checked=groups(held.screen(x))
            bound=None
            if min(work['domain'],checked['domain'])>0:
                ca=pose.exact_disk(p,model.scale);cb=pose.exact_disk(q,model.scale)*pose.I(pose.SIG)
                Y=pose.old.rigid.cat(model.year,model.rt,model.rt*pose.I(pose.SIG),ca,cb,pose.I(np.array([p[:3],q[:3]*pose.SIG])))
                _,w=pose.old.rigid.rms_proposal(model.old,Y.mid(),1000);bound=pose.old.rigid.certify_rms(model.src,Y,w)
            rec['candidates'].append(dict(initial=initial,pose=x.reshape(2,9).tolist(),hard_marked_lower=bound,
                       work=work,dense=checked,exchanges=len(hist),accepted=sum('accepted' in k for k in hist),
                       physical_trials=calls,history=hist));flush()
    doc['status']='complete';flush()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('config','input','out'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);run(a,json.loads(a.config.read_bytes()))

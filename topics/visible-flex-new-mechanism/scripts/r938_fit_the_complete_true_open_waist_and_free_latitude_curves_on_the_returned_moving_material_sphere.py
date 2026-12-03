"""Replace the whole open waist on one returned material sphere and fit its actual latitude curves."""
import argparse
import json
import time
import traceback
from decimal import localcontext
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

import r938_continue_the_saved_physical_sphere_and_two_material_potentials_after_the_first_joint_direction as prior
import r938_restore_the_exact_open_cylinder_and_certify_the_previous_registered_waist_speed as waist

geom=prior.prev
base=prior.base
poses=geom.poses


def load_npz(path):
    with np.load(path,allow_pickle=False) as f:return {k:f[k] for k in f.files}


class Parent:
    def __init__(self,o,cfg):
        self.family,self.direction,self.original=geom.load_charts(o,cfg)
        self.S=self.family.S;self.T=self.S.T
        old=json.loads(o.parent_config.read_bytes())['design']
        move=json.loads(o.motion_config.read_bytes())['design']
        self.metric=prior.FrozenMetric(self.family)
        self.old_space=geom.Space(self.T,old);self.space=geom.Space(self.T,move)
        self.labels=prior.Labels(self.T,move,self.family)
        p21=json.loads(o.parent_return.read_bytes());p22=json.loads(o.motion_return.read_bytes())
        q21=p21['families']['positive-blend']['final'];q22=p22['families']['positive-blend']
        self.cert=p21['old_and_new_exact_polar_data']; self.spec=load_npz(o.blend_definition)
        if (p22['status']!='complete' or q22['source_definition']!=q21['definition'] or
            q21['definition']['sha256']!=base.old.digest(o.blend_definition) or
            q22['final_definition']['sha256']!=base.old.digest(o.motion_definition) or
            q22['final']['field']['sha256']!=base.old.digest(o.motion_field)):
            raise ValueError('Unregistered sphere')
        f=load_npz(o.motion_definition)
        self.c,self.z,self.rho=f['cartesian'],f['new_label_coefficients'],float(f['frozen_radius'])
        if (not np.array_equal(f['label_knots'],self.labels.knots) or not np.array_equal(f['cartesian_knots'],self.space.knots)
            or not np.array_equal(self.spec['radial_knots'],self.old_space.knots)
            or not np.array_equal(self.spec['nineteenth_original'],self.direction)
            or not np.array_equal(self.spec['eighteenth_controls'],self.family.z)
            or float(self.spec['meridian'])!=self.T or self.rho!=q22['rho']):
            raise ValueError('Changed finite position or material coordinates')
        self.w=waist.donor.OriginalWaist(128)

    def convert(self,raw):
        s,u,J,_=raw
        return prior.transform(self.labels,self.metric,self.z,s,u,J+self.space.apply(self.c,s,u))

    def originals(self):
        return [self.convert(prior.reference_layout(self.family,self.direction,self.spec,self.cert,
                                  self.old_space,*a)) for a in self.original]

    def sample(self,r,u):
        lev=prior.LevelGrid(self.family,self.direction,self.spec,self.cert,self.old_space,self.labels,r,u)
        ans=self.convert(lev.evaluate(self.z))
        if np.max(abs(ans[0]-r[:,None]))>6e-12:raise ValueError('Original source level not restored')
        return ans

    def circles(self,layouts,bmax):
        result=[];errors=[]
        for s,u,Y,_ in layouts:
            D=Y.copy()
            sel=s<=bmax+2e-12
            jj,e=waist.circle(s[sel],u[sel],self.w)
            D[:,sel]=jj;result.append(D);errors.append(e)
        return result,errors


def phase_rows(space,c,layout,limit):
    s,u,old,ref=layout;J=old+space.apply(c,s,u)
    if np.ptp(s,axis=1).max()>1e-11:raise ValueError('Phase rows need complete true material levels')
    M,e,k,h,R=poses.geometry(J,ref)
    j,k=np.triu_indices(u.shape[1],1);worst=[]
    for i in range(len(s)):
        use=abs((u[i,j]-u[i,k]+np.pi)%(2*np.pi)-np.pi)<=np.pi/2+1e-13
        j0,k0=j[use],k[use];a=np.r_[j0,k0];b=np.r_[k0,j0]
        E,F,G=M[:,i]
        mats=np.stack((E,F,F,G),-1).reshape((-1,2,2))
        inv=np.linalg.inv(np.linalg.cholesky(mats[a]))
        ev,v=np.linalg.eigh(inv@mats[b]@inv.swapaxes(-1,-2))
        m=np.argmax(ev[:,1]);lam=ev[m,1];z=inv[m].T@v[m,:,1]
        worst.append(((lam-1)/(lam+1),i,a[m],b[m],lam,z))
    worst.sort(key=lambda v:-v[0]);sel=worst[:limit];rows=[]
    for j0 in (2,3):
        i=np.array([v[1] for v in sel]);j=np.array([v[j0] for v in sel]);d=np.array([v[-1] for v in sel])
        t=d[:,0,None]*J[1,i,j]+d[:,1,None]*J[2,i,j]
        grad=np.zeros((len(i),6,3));grad[:,1]=2*d[:,0,None]*t;grad[:,2]=2*d[:,1,None]*t
        rows.append(space.rows(s[i,j],u[i,j],grad))
    lam=np.array([v[4] for v in sel])
    jac=2*(rows[1]-lam[:,None]*rows[0])/(1+lam[:,None])**2
    return np.array([v[0] for v in sel]),jac,[[float(s[i,j]),float(u[i,j]),float(u[i,k]),float(x)] for x,i,j,k,_,_ in sel]


def metrics(space,c,layouts,phase_id,rho):
    rows=[];primary=None;budget=-np.inf
    for i,(s,u,B,ref) in enumerate(layouts):
        J=B+space.apply(c,s,u)
        row,fields=poses.compact(J,ref,s,u,(s<=space.lo)|(s>=space.hi),B);rows.append(row)
        M,rel,k,h,R=fields;budget=max(budget,rho*k.max()-1,.2*R.max()/rho-1,1-h.min()/rho)
        if i==phase_id:
            primary=poses.phase_pairs(M,u)
            primary['worst_material']=(None if primary['worst'] is None else
                [float(s[primary['worst'][0],0]),*[float(u[primary['worst'][0],v]) for v in primary['worst'][1:]]])
    return dict(pooled=poses.pool(rows),fixed_radius_violations=float(budget),selected_phase=primary,layouts=rows)


def score(rep,opt):
    p=rep['pooled'];m=p['maximum_sample_fixed_metric'];ph=rep['selected_phase']['necessary_lower']
    return (max(0.,rep['fixed_radius_violations']),max(m,opt['phase_weight']*ph)+.12*m+.12*opt['phase_weight']*ph)


def direction(space,c,layouts,phaseid,rho,witness,opt,trust,restore):
    (mat,v,metric),cache,counts=geom.build_rows(space,c,layouts,rho,witness,opt)
    val,P,ids=phase_rows(space,c,layouts[phaseid],opt['phase_rings'])
    weight=opt['phase_weight'];mat=np.vstack((mat,weight*P));v=np.r_[v,weight*val];metric=np.r_[metric,np.ones(len(val),bool)]
    scale=np.tile(opt['coefficient_scales'],space.nr*3)*trust
    max_current=float(v[metric].max())+opt['restore_trade']
    history=[];d=None
    for i in range(opt['separation_rounds']):
        active=~metric if restore else metric
        allowance=np.where(metric,max_current,0) if restore else 0.
        ans=linprog(np.r_[np.zeros(space.size),1.],A_ub=np.c_[mat*scale,-active.astype(float)],b_ub=allowance-v,
                    bounds=[(-1.,1.)]*space.size+[(0.,None)],method='highs')
        if not ans.success:
            history.append(dict(lp=False,message=ans.message));break
        d=scale*ans.x[:-1];epi=float(ans.x[-1])
        added,miss,by=geom.separated(space,cache,rho,d,max_current if restore else epi,
                                    opt['add_per_kind_layout'],epi if restore else 0.)
        history.append(dict(lp=True,rows=len(v),epigraph=epi,separation=miss,by=by))
        if not added or i+1==opt['separation_rounds']:break
        mat=np.vstack([mat]+[a[0] for a in added]);v=np.r_[v,np.concatenate([a[1] for a in added])]
        metric=np.r_[metric,np.concatenate([a[2] for a in added])]
    return d,dict(history=history,working_phase_rows=ids,counts=counts,restore=restore)


def main():
    a=argparse.ArgumentParser()
    for key in ('config','out','capacity-config','capacity-working','capacity-field','old-field','prior-frozen','prior-field',
                'coarse','fine','failed','shoulder','disk','state','donor-config','fifteen-config','base-config','parent-config',
                'parent-return','blend-definition','motion-config','motion-return','motion-definition','motion-field'):
        a.add_argument('--'+key,type=Path,required=True)
    o=a.parse_args();cfg=json.loads(o.config.read_bytes());opt=cfg['design'];out=o.out
    out.mkdir(exist_ok=True,parents=True);tic=time.perf_counter_ns()
    report=dict(status='entered',old_scientific_solves=0,previous_joint_steps_repeated=0,pose='positive-blend')
    def save():
        report['inner_ns']=time.perf_counter_ns()-tic
        f=out/'summary.tmp';f.write_text(json.dumps(report,allow_nan=False)+'\n');f.replace(out/'summary.json')
    def record(name,**data):return base.old.record(out/name,**data)
    save()
    try:
        for k,sha in cfg['inputs'].items():
            if base.old.digest(getattr(o,k))!=sha:raise ValueError('Changed registered input '+k)
        obj=Parent(o,cfg);T=obj.T;start=opt['support_left'];widths=opt['angular_transition_ends'];bmax=max(max(w) for w in widths)
        if (start<=0 or start>obj.S.left or any(min(w)<=start for w in widths) or bmax>=obj.S.right or
            obj.labels.lo<=start or obj.space.lo<=start):
            raise ValueError('Hard collar or released transition outside the field')
        with localcontext() as ctx:
            ctx.prec=72
            report['registered_old_waist_axis']=waist.axis_bounds(obj.S)
        save()
        f=load_npz(o.motion_field)
        # Recover exactly the old angular quadrature columns from the filed independent grid.
        # Original angles at the waist coincide with the material angular labels there.
        u=f['new_angle'][0]
        replay=obj.sample(f['new_radial'][:,0],u)
        discrepancies=[float(np.max(abs(y-f[k]))) for y,k in zip(replay,
                           ('new_radial','new_angle','physical_six_jets','frozen_reference'),strict=True)]
        # We also check the actual Cartesian field separately, including its pole-side C2 receiver.
        if max(discrepancies)>2e-8:raise ValueError('Does not recover registered finite poststate: '+str(discrepancies))
        report['old_replay']=discrepancies;save()
        def layer(n,m,shift):
            radii=np.unique(np.r_[0.,(np.arange(n)+shift)*T/n,T*(1-.000153),
                np.linspace(0.,start,5),np.linspace(start,bmax,n//2)+shift*.00023,
                np.ravel(widths),.46753139,T*.94])
            return obj.sample(radii,(np.arange(m)+shift)*2*np.pi/m)
        ring=layer(*opt['work_grid'])
        raw=obj.originals()+[ring]
        C,errors=obj.circles(raw,bmax)
        space=geom.Space(T,opt);c=np.zeros(space.size)
        best=None;report['transitions']=[]
        for w in widths:
            ls=[waist.attach(x,y,start,w) for x,y in zip(raw,C,strict=True)]
            met=metrics(space,c,ls,len(ls)-1,obj.rho)
            row=dict(angular_ends=w,measurements=met);report['transitions'].append(row)
            rank=score(met,opt)
            if best is None or rank<best[0]:best=rank,w,ls,met
            save()
        _,w,ls,met=best
        def checkpoint(name,c):
            return record(name,controls=c,spatial_knots=space.knots,spatial_modes=np.array(space.frequencies),
                    exact_cylinder_end=start,angular_transition_ends=w,frozen_radius=obj.rho,
                    previous_positive_blend_sha256=cfg['inputs']['motion_definition'])
        report['selected_widths']=w;report['geometry_quadrature_inverse_errors']=errors
        report['new_baseline']=checkpoint('true-open-cylinder-selected-transition.npz',c);report['steps']=[];save()
        witness=np.unique(np.r_[.46753139,[v for z in widths for v in z],np.linspace(start,bmax,7)])
        for it,trust in enumerate(opt['trust_sizes']):
            restore=met['fixed_radius_violations']>0;before=score(met,opt)
            d,row=direction(space,c,ls,len(ls)-1,obj.rho,witness,opt,trust,restore)
            row.update(step=it,trials=[]);report['steps'].append(row);save()
            if d is None:continue
            row['direction']=checkpoint('full-cylinder-direction-'+str(it)+'.npz',d);save();candidates=[]
            for fraction in opt['fractions']:
                trial=metrics(space,c+fraction*d,ls,len(ls)-1,obj.rho)
                rank=score(trial,opt)
                row['trials'].append(dict(fraction=fraction,geometry=rank[0],merit=rank[1],
                    pooled=trial['pooled'],phase=trial['selected_phase']))
                if rank<before and (not restore or rank[1]<=before[1]+opt['restore_trade']):
                    candidates.append((rank,fraction,trial))
            if candidates:
                _,row['accepted'],met=min(candidates,key=lambda x:x[0]);c=c+row['accepted']*d
            else:row['accepted']=0.
            row['state']=checkpoint('full-cylinder-accepted-'+str(it)+'.npz',c);save()
        held=layer(*opt['held_grid']);dc,_=obj.circles([held],bmax);whole=waist.attach(held,dc[0],start,w)
        s,u,Y,ref=whole;Y=Y+space.apply(c,s,u)
        M,rel,k,h,R=poses.geometry(Y,ref);cm=s<=start
        low=(s>start)&(s<=bmax+1e-13)
        def read(mask):
            def addr(v):
                n=np.unravel_index(np.argmax(np.where(mask,v,-np.inf)),s.shape)
                return [float(v[n]),float(s[n]),float(u[n])]
            return dict(maximum_fixed=addr(rel),curvature=addr(k),negative_support=addr(-h),radius=addr(R))
        report['final']=dict(work=met,held=metrics(space,c,[whole],0,obj.rho),low_bridge=read(low),
            cylinder=read(cm),maximum_cylinder_sixjet_difference=float(abs(Y[:,cm]-dc[0][:,cm]).max()),
            cap_clamp=float(abs(Y[:,s>=space.hi]-held[2][:,s>=space.hi]).max()),
            state=checkpoint('full-open-waist-sphere-definition.npz',c),
            field=record('full-open-waist-independent-material-rings.npz',s=s,u=u,
                physical_six_jets=Y,reference=ref,first_form=M,curvature=k,radial_support=h,origin_radius=R))
        report.update(status='complete',scope='Exact mathematical cylinder in the frozen flat waist; its numerical quadrature, the free transition, full-sphere material error and signed geometry are finite evaluations. No global continuous reach or phase certificate.')
        save();print('OPEN_CYLINDER_POSITION_RETURN',json.dumps(report),flush=True)
    except Exception as ex:
        report.update(status='partial',error=repr(ex),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()

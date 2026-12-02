"""Whole-torus closure search from the actual helix continuation, return 46868420228.

The archived core coefficients are fixed. A closed transverse seed sweeps circles
normal to the inward rolling-center curve and compensates their tangential
shear at the binormal band. A smooth replacement keeps an open exact analytic
collar. Non-rigid periodic normal/tangential fields can change every section.
The nonlinear BVP prices both sides of tangent-ball constraints, directional
normal curvature, a fixed global diameter ceiling, and orbit-invariance of all
three Gram coefficients. Each endpoint and accepted bridge receives independent
geometry checks. The numerical data are finite samples.
"""
import argparse
import hashlib
import json
import os
import time

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key]=os.environ.get('TORUS_BLAS_THREADS','1')

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares

import torsion_bm_helix_corridor_continuation as hel
import torsion_full_torus_periodic_fit as geom
import torsion_hodge_material_flow as hod
from torsion_long_rail_scalar_closure_scan import smoothstep

TAU=2*np.pi
RECORDS=[{"index":4,"side":0,"width":0.56,"policy":0,"z":[1.490995815196249,0.1700072314112605,-0.02022427681613084,0,-0.10232417638943103],"mat":0.6266336915367638,"h":0.8879241686003363,"win":{"lower":1.846696547337218,"sign":-1,"upper":2.088778971789213},"source_period":{"frame":2.7766004755463023e-12,"position":2.669845440431462e-12},"core_d":1.846336237515679},{"index":7,"side":1,"width":0.44,"policy":0,"z":[-0.8092358020647988,-1.421836304589837,0.06941468908337613,0,-0.05392454143136175],"mat":0.7429722292130767,"h":1.3979345246625587,"win":{"lower":2.2932472734124643,"sign":-1,"upper":2.4765740973769224},"source_period":{"frame":3.82476894082797e-11,"position":4.175198305062857e-11},"core_d":2.2929081435653047},{"index":1,"side":0,"width":0.6,"policy":0,"z":[2.1535395326008047,0.19648081999209552,-0.03681841603203083,0,-0.06517936051988475],"mat":0.619202586654845,"h":0.8814598001851411,"win":{"lower":2.059879957052848,"sign":-1,"upper":2.0640086221828167},"source_period":{"frame":1.1702689655077722e-11,"position":7.989769197007697e-12},"core_d":1.6110304535479893}]
RETURN_SHA='df03912cc3bea243b30da66bd1004772c72aa9893a9e4030260ad331d4309126'
dot=geom.dot


def json_safe(value):
    if isinstance(value,(bool,np.bool_)):
        return bool(value)
    if isinstance(value,np.ndarray):
        return json_safe(value.tolist())
    if isinstance(value,dict):
        return {str(k):json_safe(v) for k,v in value.items()}
    if isinstance(value,(list,tuple)):
        return [json_safe(v) for v in value]
    if isinstance(value,np.integer):
        return int(value)
    if isinstance(value,(float,np.floating)):
        return float(value) if np.isfinite(value) else None
    return value


class ScientificCheckpoint(hod.Checkpoint):
    def save(self,kind,value):
        return super().save(kind,json_safe(value))


def read_resume(path,row):
    with open(path,'rb') as f:
        raw=f.read()
    records=[json.loads(line) for line in raw.splitlines() if line.strip()]
    core=[v['value'] for v in records if v['kind']=='recovered_BM_core'][-1]
    if core['summary_sha256']!=RETURN_SHA or core['row']!=row:
        raise ValueError('Checkpoint does not contain the requested archived BM core')
    selected=[v['value'] for v in records if v['kind']=='selected_start'][-1]
    stages={int(v['value']['stage']):v['value'] for v in records if v['kind']=='whole_BVP_stage'}
    if sorted(stages)!=list(range(len(stages))):
        raise ValueError('Incomplete chronology of saved BVP stages')
    proposed={int(v['value']['stage']):v['value'] for v in records if v['kind']=='whole_BVP_optimizer'}
    return dict(checkpoint_sha256=hashlib.sha256(raw).hexdigest(),records=len(records),
                preflight_count=sum(v['kind']=='seed_preflight' for v in records),
                full_seed_count=sum(v['kind']=='seed_full_geometry' for v in records),
                core=core,selected=selected,stages=[stages[i] for i in range(len(stages))],proposals=proposed)


class Core:
    def __init__(self,row,stored_period=None):
        self.row=row
        orbit=geom.Orbit(geom.BASE,-1,8192)
        ref,_,_=hel.cosine_reference(orbit,128)
        profile=hel.Profile(ref,orbit.length/4,row['side'],row['width'],row['policy'])
        z=np.asarray(row['z'])
        self.length=4*profile.length(z)
        self.d=self.length/TAU
        nodes=2048
        p,t,n,b,er=hel.full_samples(profile,z,nodes,substeps=4)
        self.period=(hel.independent_closed_integration(profile,z) if stored_period is None else stored_period)
        if max(er,*self.period.values())>5.e-7:
            raise ArithmeticError('Recovered source failed its true full period')
        th=geom.grid(nodes)
        x=th/(np.pi/2)
        x=np.minimum(x%2.,2.-x%2.)
        k=profile.values(x,z)
        data=np.column_stack((p,t,n,b,k))
        self.spline=CubicSpline(np.r_[th,TAU],np.vstack((data,data[0])),bc_type='periodic')

    def frame(self,t):
        a=self.spline(hod.periodic(t))
        return a[...,:3],a[...,3:6],a[...,6:9],a[...,9:12],a[...,12]


def descriptor(lon,trans):
    desc=[]
    for component in range(3):
        for i in range(lon+1):
            for si in range(2 if i else 1):
                for j in range(trans+1):
                    for sj in range(2 if j else 1):
                        # Under the half turn at s=0 the normal is fixed while
                        # tangent/binormal reverse (and v reverses).
                        if (si+sj)%2 == int(component!=1):
                            desc.append((component,i,si,j,sj))
    return desc


def trig(x,n,sine):
    return np.sin(n*x) if sine else np.cos(n*x)


class Surface:
    def __init__(self,core,r,depth,width,desc,hw):
        self.core,self.r,self.depth,self.transition=core,r,depth,width
        self.desc,self.hw=desc,hw
        self.hw_angle=np.arcsin(hw/r)
        self.goal=.1*core.row['win']['upper']

    def base(self,t,v):
        r=self.r
        p,tan,n,b,k=self.core.frame(t)
        u=hod.wrap(v)
        A=1+r*k
        if np.min(A)<.08:
            raise ArithmeticError('Rolling center shear lost its positive branch')
        speed=np.hypot(A,r)
        # At v=0 the total derivative is exactly r*B, since the added raw
        # core shift cancels the T component of the candidate circle tangent.
        phase=t-(r*r/(self.core.d*A))*np.sin(u)
        vraw=u+(speed/A-1.)*np.sin(u)
        pp,tt,nn,bb,kk=self.core.frame(phase)
        ar=1+r*kk
        uu=(r*tt+ar[...,None]*bb)/np.hypot(ar,r)[...,None]
        z=1-np.cos(vraw)
        far=(pp+r*np.sin(vraw)[...,None]*uu
             -r*(z+(self.depth-1)*z*z/2)[...,None]*nn)
        near=p+(r*np.sin(u))[...,None]*b
        # A broad log coordinate avoids a narrow high-curvature splice.
        rad=np.maximum(abs(u),self.hw_angle)
        chi=smoothstep(np.log(rad/self.hw_angle)/np.log(self.transition/self.hw_angle))
        return near+chi[...,None]*(far-near),np.stack((tan,n,b),axis=-1),u

    def values(self,t,v,x=None,columns=False):
        t,v=np.broadcast_arrays(t,v)
        y,frame,u=self.base(t,v)
        if x is None and not columns:
            return y
        # Perturbations start at order at least two in angular distance, and
        # are flat at the closed-collar edge. Both material derivatives there
        # agree with the source binormal ribbon.
        z=(1.-np.cos(u))*smoothstep((abs(u)-self.hw_angle)/.55)
        tt=[(i,si) for _,i,si,_,_ in self.desc]
        vv=[(j,sj) for _,_,_,j,sj in self.desc]
        l={key:trig(t,*key) for key in set(tt)}
        tr={key:trig(u,*key) for key in set(vv)}
        if columns:
            bmat=np.stack([z[...,None]*l[a][...,None]*tr[c][...,None]*frame[...,d[0]]
                           for a,c,d in zip(tt,vv,self.desc)],axis=-1)
            return np.concatenate((y[...,None],bmat),axis=-1)
        field=np.zeros_like(y)
        for w,d,a,c in zip(x,self.desc,tt,vv):
            if w:
                field+=w*(z*l[a]*tr[c])[...,None]*frame[...,d[0]]
        return y+field

    def jets(self,t,v,x=None,columns=False):
        # The spatial stencil differentiates both the seed and its linear fields.
        # Independent diagnostic levels resample both material coordinates.
        h=.00035
        t,v=np.broadcast_arrays(t,v)
        val=lambda dt,dv:self.values(t+dt,v+dv,x,columns)
        y=val(0.,0.)
        p,m,e,w=val(h,0.),val(-h,0.),val(0.,h),val(0.,-h)
        sc,sv=self.core.d,self.r
        mixed=(val(h,h)-val(h,-h)-val(-h,h)+val(-h,-h))/(4*h*h*sc*sv)
        return (y,(p-m)/(2*h*sc),(e-w)/(2*h*sv),(p-2*y+m)/(h*h*sc*sc),
                mixed,(e-2*y+w)/(h*h*sv*sv))


def frames(jet):
    y,a,b,aa,ab,bb=jet
    normal=np.cross(a,b)
    area=np.linalg.norm(normal,axis=-1)
    normal=normal/np.maximum(area,1.e-12)[...,None]
    e,f,g=dot(a,a),dot(a,b),dot(b,b)
    ll,mm,nn=dot(normal,aa),dot(normal,ab),dot(normal,bb)
    det=np.maximum(area**2,1.e-18)
    tr=(ll*g+nn*e-2*mm*f)/det
    gauss=(ll*nn-mm*mm)/det
    curvature=.5*(abs(tr)+np.sqrt(np.maximum(tr*tr-4*gauss,0.)))
    return y,normal,area,np.stack((e,f,g),axis=-1),np.stack((ll,mm,nn),axis=-1),curvature


def mesh(ns,nv,angle,extra=False):
    t=geom.grid(ns)
    v=geom.grid(nv)
    if extra:
        small=angle*np.array([.45,1.,1.32,1.7,2.25,3.,4.,5.])
        v=np.unique(np.round(hod.periodic(np.r_[v,small,-small]),12))
    return np.meshgrid(t,v,indexing='ij')


def survey(surf,x,ns,nv,contacts,extra=True,close=False):
    t,v=mesh(ns,nv,surf.hw_angle,extra)
    raw=surf.jets(t,v,x)
    y,n,area,g,_,k=frames(raw)
    flat=y.reshape(-1,3)
    diameter,rad,dij,rij=geom.vertex_pairs(flat,n.reshape(-1,3))
    vmax=np.linalg.norm(raw[2],axis=-1).max()*surf.r
    tmax=np.linalg.norm(raw[1],axis=-1).max()*surf.core.d
    vg=np.max(np.diff(np.r_[v[0],v[0,0]+TAU]))
    dpad=diameter+TAU*tmax/ns+vg*vmax
    reach=min(rad,1/max(np.max(k),1.e-12))
    gram=geom.relative_eigen_error(np.mean(g,axis=0),g)
    mat=surf.core.row['mat']
    res=dict(nodes=[ns,len(v[0])],D=diameter,padded_D=dpad,derivative_padding=[tmax,vmax],
             normal_radius=rad,max_abs_k=float(np.max(k)),min_area=float(area.min()),
             reach_sample=reach,reach_over_D=reach/diameter,reach_over_padded_D=reach/dpad,
             phase_witness=surf.core.row['h'],mat_lower_on_exact_band=mat,
             material_over_D=mat/diameter,material_over_padded_D=mat/dpad,
             gram_relative_to_mean=gram,D_pair=dij,normal_pair=rij,
             curvature_arg=list(np.unravel_index(np.argmax(k),k.shape)))
    if contacts:
        t0,v0=mesh(contacts,contacts,surf.hw_angle)
        y0=surf.values(t0,v0,x).reshape(-1,3)
        res['mesh']=geom.mesh_contacts(y0,contacts,contacts)
    if close:
        close_arg=min(ns,20)
        res['marked_phase_gram_error']=geom.relative_eigen_error(g,frames(surf.jets(t+surf.core.row['h']/surf.core.d,v,x))[3])
        res['worst_of_full_phase_grid']=max(geom.relative_eigen_error(g,frames(surf.jets(t+j*TAU/close_arg,v,x))[3]) or 0.
                                               for j in range(close_arg))
    return res


def active_pairs(y,n,rows):
    count=len(y)
    dirs,diams=[],[]
    for start in range(0,count,56):
        stop=min(count,start+56)
        delta=y[None]-y[start:stop,None]
        ds=dot(delta,delta)
        proj=abs(np.einsum('ijk,ik->ij',delta,n[start:stop]))
        rat=proj/np.maximum(ds,1.e-16)
        rat[np.arange(stop-start),np.arange(start,stop)]=-1.
        for i in range(stop-start):
            ix=np.argpartition(rat[i],-rows)[-rows:]
            dirs.extend((start+i,int(j)) for j in ix)
            diams.append((start+i,int(np.argmax(ds[i]))))
    return np.asarray(dirs,dtype=int),np.asarray(diams,dtype=int)


def physical_score(rec,goal,dmax):
    # Each coordinate is a real physical margin. Geometry cannot benefit
    # from a large diameter that would erase the material lower bound.
    g=min(rec['reach_sample']/goal,rec['reach_over_D']/.1)
    return min(g,dmax/rec['D'],rec['min_area']/.31)


class BVP:
    def __init__(self,surf,base_x,opt,weight):
        self.surf,self.weight=surf,weight
        self.t,self.v=mesh(opt.fit_s,opt.fit_v,surf.hw_angle,True)
        self.shape=self.t.shape
        self.ns,self.nv=self.shape
        self.jets=list(surf.jets(self.t.ravel(),self.v.ravel(),columns=True))
        self.p=len(base_x)
        self.linear=[a[...,1:].reshape(-1,self.p) for a in self.jets]
        self.bases=[a[...,0] for a in self.jets]
        self.count=len(self.t.ravel())
        y,n,*_=frames(self.eval(base_x))
        self.normal,self.diameter=active_pairs(y,n,opt.active_pairs)
        self.dmax=surf.core.row['mat']/.3
        self.goal=surf.goal
        angles=np.pi*np.arange(12)/12
        self.u,self.w=np.cos(angles)[None,:],np.sin(angles)[None,:]
        self.freq=np.array([1+.22*(i*i+j*j) for _,i,_,j,_ in surf.desc])
        self.base=base_x

    def eval(self,x):
        return [a+(b@x).reshape(a.shape) for a,b in zip(self.bases,self.linear)]

    def residual(self,x):
        y,n,area,gram,second,_=frames(self.eval(x))
        e,f,g=gram.T
        l,m,h=second.T
        nv=self.nv
        # The positive (v-dependent) target is fixed by the current
        # shape's s-average. Vanishing s-variance gives exact slide invariance.
        ss=gram.reshape(self.ns,nv,3)
        mu=np.mean(ss,axis=0)
        metric=(ss-mu)/np.maximum(np.stack((mu[:,0],np.sqrt(mu[:,0]*mu[:,2]),mu[:,2]),axis=-1),.25)
        a,b=self.u,self.w
        first=e[:,None]*a*a+2*f[:,None]*a*b+g[:,None]*b*b
        hh=l[:,None]*a*a+2*m[:,None]*a*b+h[:,None]*b*b
        rho=self.goal
        curvature=np.maximum(0.,rho*abs(hh)/np.maximum(first,.12)-.96)
        ii,jj=self.normal.T
        delta=y[jj]-y[ii]
        ds=dot(delta,delta)
        nc=np.maximum(0.,2*rho*np.abs(dot(delta,n[ii]))/np.maximum(ds,1.e-10)-.98)
        ii,jj=self.diameter.T
        diameter=np.maximum(0.,np.linalg.norm(y[jj]-y[ii],axis=1)/self.dmax-.995)
        # A minimum eigenvalue prevents collapse of one material direction.
        eigmin=.5*(e+g-np.hypot(e-g,2*f))
        return np.concatenate([self.weight*metric.ravel(),
                (1.6/np.sqrt(12))*curvature.ravel(),1.5*nc/np.sqrt(len(self.normal)/len(y)),
                2.*np.maximum(0.,.31-area),1.8*np.maximum(0.,.17-eigmin),
                2.2*diameter,.045*np.sqrt(len(y))*self.freq*(x-self.base)])


def quickkey(q,surf):
    mesh_bad=q.get('mesh',{}).get('nonadjacent_triangle_contacts',0)
    return (mesh_bad==0,physical_score(q,surf.goal,surf.core.row['win']['upper']),
            -(q['gram_relative_to_mean'] or 0.))
 
def actual_hodge(surf,x,n,flat,opt):
    t,v=mesh(n,n,surf.hw_angle)
    raw=surf.jets(t,v,x)
    y,_,_,gram,_,_=frames(raw)
    e,f,g=np.moveaxis(gram,-1,0)
    ss,sv=surf.core.d,surf.r
    obj=hod.Harmonic(e*ss*ss,f*ss*sv,g*sv*sv,2.e-10,800)
    pinv,rec=obj.flatten(flat)
    res=survey(surf,x,36,30,0,extra=False)
    # This is the distinct canonical Hodge slide, whose material movement
    # cannot inherit the exact binormal-ribbon longitudinal witness.
    hopt=type('MaterialArgs',(),dict(material_leaves=8,material_phases=12))()
    return dict(n=n,flat=flat,**obj.diagnostics(),**rec,
                physical_material=hod.material(y,pinv,obj,surf.core,flat,hopt,res['padded_D']))


def solve(surf,x,opt,check,resume=None):
    state=(survey(surf,x,opt.check_s,opt.check_v,opt.contact) if resume is None else resume['selected']['state'])
    check.save('selected_start',dict(state=state,radius=surf.r,depth=surf.depth,
                   transition=surf.transition,goal=surf.goal,reused=resume is not None))
    log=[] if resume is None else list(resume['stages'])
    for old in log:
        x=np.asarray(old['coefficients'],dtype=float)
        chosen=old['selected']
        if chosen is not None:
            state=next(q['data'] for q in old['trials'] if q['alpha']==chosen)
        check.save('whole_BVP_stage',old)
    if x.shape!=(len(surf.desc),):
        raise ValueError('Recovered BVP and current basis sizes disagree')
    for stage,weight in enumerate(opt.metric_weights):
        if stage<len(log):
            continue
        saved=None if resume is None else resume['proposals'].get(stage)
        if saved is not None:
            if saved['metric_weight']!=weight or not np.array_equal(np.asarray(saved['base_coefficients']),x):
                raise ValueError('Saved optimizer proposal does not use the current stage input')
            proposal=saved
        else:
            problem=BVP(surf,x,opt,weight)
            rng=np.random.default_rng(57031+stage)
            v=rng.normal(size=len(x));v/=np.linalg.norm(v)
            h=3.e-5
            a=(problem.residual(x+h*v)-problem.residual(x-h*v))/(2*h)
            b=(problem.residual(x+.5*h*v)-problem.residual(x-.5*h*v))/h
            derivative_error=float(np.linalg.norm(a-b)/max(np.linalg.norm(b),1.e-15))
            result=least_squares(problem.residual,x,method='trf',tr_solver='lsmr',
                bounds=(-.28*np.ones(len(x)),.28*np.ones(len(x))),max_nfev=opt.evals,
                ftol=4.e-5,xtol=4.e-5,gtol=4.e-5,x_scale=.035,
                tr_options=dict(regularize=True,maxiter=25))
            proposal=dict(stage=stage,metric_weight=weight,base_coefficients=x.copy(),suggested_coefficients=result.x,
                          derivative_error=derivative_error,nfev=result.nfev,optimality=result.optimality,
                          cost_start=.5*float(np.sum(problem.residual(x)**2)),cost_end=result.cost)
        check.save('whole_BVP_optimizer',proposal)
        candidate=np.asarray(proposal['suggested_coefficients'])
        before=physical_score(state,surf.goal,surf.core.row['win']['upper'])
        previous_hits=state['mesh']['nonadjacent_triangle_contacts']
        alternatives=[]
        for alpha in (1.,.7,.4,.2):
            trial=x+alpha*(candidate-x)
            new=survey(surf,trial,opt.check_s,opt.check_v,opt.contact)
            score=physical_score(new,surf.goal,surf.core.row['win']['upper'])
            nh=new['mesh']['nonadjacent_triangle_contacts']
            # Before the physical threshold is reached, every accepted step
            # increases the independent measured reach score or removes contacts.
            improved=(nh<previous_hits or (nh==previous_hits and score>before*1.015)
                      or (nh==0 and previous_hits==0 and score>=1.
                          and new['gram_relative_to_mean']<state['gram_relative_to_mean']))
            bridge=[]
            if improved and nh==0 and previous_hits==0:
                for frac in (.25,.5,.75):
                    middle=survey(surf,x+frac*(trial-x),opt.bridge_s,opt.bridge_v,opt.contact)
                    bridge.append(dict(fraction=frac,reach=middle['reach_sample'],D=middle['D'],
                        min_area=middle['min_area'],contacts=middle['mesh']['nonadjacent_triangle_contacts']))
                if (any(s['contacts']>0 for s in bridge) or any(s['min_area']<.20 for s in bridge) or
                    min(s['reach'] for s in bridge)<.85*min(new['reach_sample'],state['reach_sample'])):
                    improved=False
            alternatives.append((improved,nh,score,alpha,trial,new,bridge))
        choices=[t for t in alternatives if t[0]]
        pick=(sorted(choices,key=lambda q:(q[1],-q[2]))[0] if choices else None)
        report=dict(stage=stage,metric_weight=weight,nfev=proposal['nfev'],old_score=before,
                direction_derivative_error=proposal['derivative_error'],cost_start=proposal['cost_start'],
                cost_end=proposal['cost_end'],optimality=proposal['optimality'],
                trials=[dict(alpha=q[3],accepted_by_guards=bool(q[0]),score=q[2],data=q[5],bridge=q[6])
                        for q in alternatives],selected=None if pick is None else pick[3])
        if pick is not None:
            x,state=pick[4],pick[5]
        report['coefficients']=x.copy()
        check.save('whole_BVP_stage',report)
        log.append(report)
    return x,log


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--core',type=int,choices=(4,7,1),default=4)
    ap.add_argument('--radii',type=float,nargs='+',default=[.155,.18,.20,.22])
    ap.add_argument('--depths',type=float,nargs='+',default=[.65,.86,1.])
    ap.add_argument('--transitions',type=float,nargs='+',default=[.85,1.45])
    ap.add_argument('--long-order',type=int,default=3)
    ap.add_argument('--cross-order',type=int,default=3)
    ap.add_argument('--fit-s',type=int,default=22)
    ap.add_argument('--fit-v',type=int,default=16)
    ap.add_argument('--check-s',type=int,default=36)
    ap.add_argument('--check-v',type=int,default=28)
    ap.add_argument('--bridge-s',type=int,default=24)
    ap.add_argument('--bridge-v',type=int,default=20)
    ap.add_argument('--contact',type=int,default=28)
    ap.add_argument('--fine-s',type=int,default=68)
    ap.add_argument('--fine-v',type=int,default=48)
    ap.add_argument('--seed-contact-finalists',type=int,default=5)
    ap.add_argument('--active-pairs',type=int,default=5)
    ap.add_argument('--evals',type=int,default=12)
    ap.add_argument('--metric-weights',type=float,nargs='+',default=[.025,.09,.23])
    ap.add_argument('--hodge-grid',type=int,default=49)
    ap.add_argument('--hodge-flat',type=int,default=64)
    ap.add_argument('--resume-checkpoint',help='Read a previous scientific JSONL; completed seed screens are reused')
    ap.add_argument('--checkpoint-file',default=os.environ.get('TORUS_BVP_CHECKPOINT_FILE','rolling_center_bvp_checkpoints.jsonl'))
    opt=ap.parse_args()
    if (min(opt.radii)<=.03 or min(opt.depths)<=0 or min(opt.transitions)<=.2 or
        min(opt.check_s,opt.check_v,opt.fit_s,opt.fit_v,opt.bridge_s,opt.bridge_v,opt.contact)<10 or
        min(opt.metric_weights)<0 or min(opt.long_order,opt.cross_order,opt.evals,opt.active_pairs)<1 or
        opt.hodge_grid%2!=1 or opt.hodge_flat%4 or opt.seed_contact_finalists<1):
        ap.error('Invalid periodic resolution, geometry or iteration parameters')
    start=time.perf_counter_ns()
    row=next(v for v in RECORDS if v['index']==opt.core)
    if opt.resume_checkpoint and os.path.abspath(opt.resume_checkpoint)==os.path.abspath(opt.checkpoint_file):
        opt.checkpoint_file=opt.checkpoint_file+'.resumed.jsonl'
    resume=read_resume(opt.resume_checkpoint,row) if opt.resume_checkpoint else None
    cp=ScientificCheckpoint(opt.checkpoint_file)
    try:
        cp.save('JSON_scalar_control',dict(boolean=np.bool_(True),nested=np.array([False,True],dtype=np.bool_)))
        core=Core(row,None if resume is None else resume['core']['genuine_full_period'])
        cp.save('recovered_BM_core',dict(row=row,genuine_full_period=core.period,
                  official_run=46868420228,official_job=143415851612,summary_sha256=RETURN_SHA))
        desc=descriptor(opt.long_order,opt.cross_order)
        null=np.zeros(len(desc))
        if resume is None:
            screened=[]
            for radius in opt.radii:
                for depth in opt.depths:
                    for window in opt.transitions:
                        surface=Surface(core,radius,depth,window,desc,.015)
                        data=survey(surface,None,opt.bridge_s,opt.bridge_v,0)
                        screened.append((surface,data))
                        cp.save('seed_preflight',dict(radius=radius,depth=depth,transition=window,geometry=data))
            screened.sort(key=lambda q:quickkey(q[1],q[0]),reverse=True)
            inspected=[]
            for surface,_ in screened[:opt.seed_contact_finalists]:
                data=survey(surface,None,opt.check_s,opt.check_v,opt.contact)
                inspected.append((surface,data))
                cp.save('seed_full_geometry',dict(radius=surface.r,depth=surface.depth,
                        transition=surface.transition,data=data))
            inspected.sort(key=lambda q:quickkey(q[1],q[0]),reverse=True)
            surface,first=inspected[0]
        else:
            sel=resume['selected']
            surface=Surface(core,sel['radius'],sel['depth'],sel['transition'],desc,.015)
            first=sel['state']
            if (abs(sel['goal']-surface.goal)>1.e-12 or first['nodes'][0]!=opt.check_s or
                    first['mesh']['triangle_count']!=2*opt.contact**2):
                raise ValueError('Resume geometry grid, radius goal or mesh size changed')
            cp.save('reused_scientific_checkpoint',dict(sha256=resume['checkpoint_sha256'],
                    previous_records=resume['records'],reused_preflights=resume['preflight_count'],
                    reused_full_seeds=resume['full_seed_count'],reused_completed_stages=len(resume['stages']),
                    stored_optimizer_stages=sorted(resume['proposals'])))
        x,stages=solve(surface,null,opt,cp,resume)
        final=survey(surface,x,opt.fine_s,opt.fine_v,max(36,opt.contact),close=True)
        cp.save('fine_whole_torus_geometry',final)
        hodge=actual_hodge(surface,x,opt.hodge_grid,opt.hodge_flat,opt)
        cp.save('canonical_hodge_shift',hodge)
        t=geom.grid(67)
        v=np.linspace(-.85*surface.hw_angle,.85*surface.hw_angle,7)
        tt,vv=np.meshgrid(t,v,indexing='ij')
        p,_,_,b,_=core.frame(tt)
        collar=float(np.max(np.linalg.norm(surface.values(tt,vv,x)-p-surface.r*np.sin(vv)[...,None]*b,axis=-1)))
        result=dict(options=vars(opt),core=row,source_hash=RETURN_SHA,descriptor=desc,
            initial_checked=first,selected_seed=dict(radius=surface.r,depth=surface.depth,transition=surface.transition),
            coefficient_count=len(x),final_coefficients=x,stage_count=len(stages),
            stage_decisions=[dict(phase=t['stage'],chosen=t['selected'],old_score=t['old_score'],
                                  cost_end=t['cost_end']) for t in stages],final=final,canonical_hodge=hodge,
            open_collar_position_discrepancy=collar,elapsed_ns=time.perf_counter_ns()-start,
            limits='Closed periodic position map. Sampled geometry, shape invariance and fixed-core motion are distinct checks. No exact closed Killing carrier is asserted.')
        print(json.dumps(json_safe(result),sort_keys=True,allow_nan=False),flush=True)
    finally:
        cp.close()
        print('ROLLING_CENTER_BVP_EXECUTION_NS',time.perf_counter_ns()-start,flush=True)


if __name__=='__main__':
    main()

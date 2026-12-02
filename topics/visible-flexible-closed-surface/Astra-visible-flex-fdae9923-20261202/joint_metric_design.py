"""Joint physical-position/radial-metric design, then genuine fixed-metric refinement.

The design stage makes a NEW complete metric.  It is not descent for R9009.
After --freeze-metric, the complete two logarithmic radial multipliers, their
knots, the original angular material map, and all collars remain identical.
Only true XYZ control variables are refined. No scientific arrays are durable.
"""
import argparse
from collections import Counter
from copy import copy
import gc
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, csr_matrix, eye, hstack, vstack
from cloud_window_released_refine_v3 import physical, contacts, gram_row, focal_row, RepairedReference
from window_fixed_stream import Grid, WindowField
from window_fixed_fit import angular
from released_field_provider import ReleasedField
from parabolic_field_provider import ParabolicField
from meridian_piecewise_evaluator import activate
from reference_audit import radial_metric

def digest(a):
    return hashlib.sha256(np.asarray(a,dtype="<f8").tobytes()).hexdigest()

def metric_digest(knots, c):
    h=hashlib.sha256()
    h.update(np.asarray(knots,dtype="<f8").tobytes())
    h.update(np.asarray(c,dtype="<f8").tobytes())
    return h.hexdigest()

def slicegrid(full, rows, cols=slice(None)):
    g=copy(full);g.y=full.y[rows];g.u=full.u[cols]
    g.B=[v[rows] for v in full.B];g.A=[v[cols] for v in full.A]
    g.base=[v[rows,cols] for v in full.base]
    for name in ("e","g","ev","kg","me","mg"):
        setattr(g,name,getattr(full,name)[rows])
    for name in ("eu","t"):setattr(g,name,getattr(full,name)[rows,cols])
    g.metric_B=[v[rows] for v in full.metric_B]
    g.npoints=len(g.y)*len(g.u)
    return g

def run(args):
    raw=np.load(args.parent)
    assert digest(raw["coeff"])==args.expected_parent
    assert hashlib.sha256(args.parabolic.read_bytes()).hexdigest()==args.expected_parabolic
    order=int(raw["reference_order"])
    field=WindowField(args.source);activate()
    repaired=ParabolicField(ReleasedField(field,raw,args.model),args.parabolic)
    ref=RepairedReference(field,repaired,order)
    previous=np.load(args.resume)
    assert str(previous["model"])==args.model and int(previous["zero_controls"])==4
    assert str(previous["parabolic_sha"])==args.expected_parabolic
    knots=np.r_[np.zeros(6),np.arange(1,args.spans)/args.spans,np.ones(6)]
    desc=angular(np.array([0.]),args.modes)[0]
    old_desc=[tuple(v) for v in previous["desc"]]
    assert set(old_desc).issubset(desc)
    old=BSpline(previous["knots"],np.pad(previous["coeff"],((4,4),(0,0))),5)
    finer=old
    want,have=Counter(knots),Counter(old.t)
    assert all(want[k]>=n for k,n in have.items())
    for k in sorted(want):
        if want[k]>have[k]:finer=finer.insert_knot(k,want[k]-have[k])
    columns=[desc.index(v) for v in old_desc]
    full=np.zeros((len(knots)-6,len(desc)));full[:,columns]=finer.c
    assert np.array_equal(finer.t,knots) and not np.any(full[:4]) and not np.any(full[-4:])
    c=full[4:-4].copy();shape=c.shape;nc=c.size
    yy=np.r_[0.,(np.arange(179)+.341)/179,1.]
    errors=[float(np.max(abs(BSpline(knots,full,5)(yy,nu=j)[:,columns]-old(yy,nu=j)))) for j in range(4)]
    print(json.dumps(dict(nested_position_parent=digest(previous["coeff"]),
          physical_variables=nc,embedding_derivative_0_3_errors=errors)),flush=True)
    if "metric_coeff" in previous:
        mk=previous["metric_knots"].copy();mc=previous["metric_coeff"].copy()
    else:
        assert not args.freeze_metric
        mk=np.r_[np.zeros(6),np.arange(1,args.metric_spans)/args.metric_spans,np.ones(6)]
        mc=np.zeros((len(mk)-14,2))
    initial_metric_sha=metric_digest(mk,mc)
    nm=mc.size
    metric_basis=BSpline(mk,np.eye(len(mk)-6),5)
    rules=[(73,72,.37,0.,1),(101,84,.61,.29,1),(129,96,.37,0.,1),
           (197,128,.61,.29,1),(271,144,.19,.43,1),(383,192,.53,.17,1),
           (769,312,.71,.47,1),(1401,384,.751,.287,3)]
    if args.extra_grid:rules.append((2003,457,.613,.419,3))
    grids=[]
    roots=np.array([.06041659577,.19662580091,.50006154983,.78312466065,.96802310697])
    near=(roots[:,None]+np.array([-.001,-.0001,-.00001,-.0000001,0,.0000001,.00001,.0001,.001])[None,:]).ravel()
    for ny,nu,sy,su,sector in rules:
        y=np.unique(np.r_[0.,(np.arange(ny)+sy)/ny,.4,.5,.88,.966,.985,1.,near])
        u=2*np.pi*(np.arange(nu)+su)/(nu*sector)
        g=Grid(ref,knots,args.modes,y,u,f"{ny}x{nu}-{sy}-{su}-sector{sector}")
        g.B=[v[:,1:-1] for v in g.B];g.shape=shape
        g.original_e=g.e.copy();g.original_g=g.g.copy()
        g.original_ev=g.ev.copy();g.original_eu=g.eu.copy()
        g.old_derivatives=np.empty((len(y),3))
        for i in range(0,len(y),8):
            sl=slice(i,min(i+8,len(y)))
            ee,gg,e1,g1,g2,_=radial_metric(field.jets(y[sl],ref.u),True)[0]
            g.old_derivatives[sl]=np.c_[e1[:,0]/ee[:,0],g1[:,0]/gg[:,0],g2[:,0]/gg[:,0]]
        g.metric_B=[metric_basis(y,nu=j)[:,4:-4] for j in range(3)]
        grids.append(g)

    def set_metric(m):
        for g in grids:
            z,z1,z2=[b@m for b in g.metric_B]
            aa,bb=z[:,0,None],z[:,1,None]
            g.me,g.mg=aa,bb
            g.e=g.original_e*np.exp(2*aa);g.g=g.original_g*np.exp(2*bb)
            g.ev=g.original_ev*np.exp(aa);g.eu=g.original_eu*np.exp(bb)
            a0,b0,b2=[g.old_derivatives[:,i] for i in range(3)]
            A=a0+2*z1[:,0];B=b0+2*z1[:,1]
            B2=b2+4*b0*z1[:,1]+2*z2[:,1]+4*z1[:,1]**2
            g.kg=((-B2/2+B*B/4+A*B/4)/g.e[:,0])[:,None]

    def observed(g,co,keep=False):
        record=dict(label=g.label,gram=0.,rms=0.,gauss=0.,curvature=0.,
             area=float("inf"),diameter_observation=0.,metric_log_peak=0.,
             positive_target_negative_actual=0)
        maps={k:np.empty((len(g.y),len(g.u))) for k in ("gram","curvature")} if keep else None
        sq=0.
        for i in range(0,len(g.y),24):
            sl=slice(i,min(i+24,len(g.y)));s=slicegrid(g,sl)
            st=s.state(co);ph=physical(s,co)
            curvature=np.maximum(abs(ph["km"]),abs(ph["kp"]))
            record["gram"]=max(record["gram"],float(st[3].max()))
            sq+=float(np.sum(st[0]**2))
            record["gauss"]=max(record["gauss"],float(abs(ph["K"]-s.kg).max()))
            record["curvature"]=max(record["curvature"],float(curvature.max()))
            record["area"]=min(record["area"],float(ph["area"].min()))
            record["diameter_observation"]=max(record["diameter_observation"],float(2*np.linalg.norm(ph["x"],axis=-1).max()))
            record["metric_log_peak"]=max(record["metric_log_peak"],float(abs(s.me).max()),float(abs(s.mg).max()))
            record["positive_target_negative_actual"]+=int(np.sum((s.kg[:,0]>1e-6)&(ph["K"].min(axis=1)<-1e-6)))
            if keep:
                maps["gram"][sl]=st[3];maps["curvature"][sl]=curvature
        record["rms"]=float(np.sqrt(sq/(3*g.npoints)))
        return record,maps

    def evaluate(co,m):
        set_metric(m)
        rows=[observed(g,co)[0] for g in grids]
        peaks={k:max(r[k] for r in rows) for k in ("gram","gauss","curvature","diameter_observation","metric_log_peak")}
        peaks["area"]=min(r["area"] for r in rows)
        return rows,peaks

    def joint_gram_row(g,st):
        value,xrow=gram_row(g,st,0,0)
        if args.freeze_metric:return value,xrow
        r=st[0][0,0]
        err=np.array([[r[0],r[1]/np.sqrt(2)],[r[1]/np.sqrt(2),r[2]]])
        val,z=np.linalg.eigh(err);ix=int(np.argmax(abs(val)));sgn=1. if val[ix]>=0 else -1.
        q=z[:,ix];A=err+np.eye(2)
        derivative=-2*sgn*q*(A@q)
        mrow=g.metric_B[0][0,:,None]*derivative[None,:]
        return value,np.r_[xrow,mrow.ravel()]

    mcount=0 if args.freeze_metric else nm
    nv=nc+mcount
    angular_scale=np.array([1/(1+(int(k)/12)**2) for k,_,_ in desc])
    scale=np.r_[np.broadcast_to(args.trust*angular_scale[None,:],shape).ravel(),
                np.full(mcount,args.metric_trust)]
    rows,peaks=evaluate(c,mc)
    print(json.dumps(dict(initial=rows,metric_stage="frozen" if args.freeze_metric else "new-design",
          metric_sha=initial_metric_sha,metric_variables=mcount,reference_order=order)),flush=True)
    for step in range(args.steps):
        rows,peaks=evaluate(c,mc)
        rr=[];cc=[];data=[];bounds=[]
        def add(row,epigraph,rhs):
            pos=len(bounds);nz=np.flatnonzero(row)
            rr.append(np.full(len(nz),pos,dtype=np.int32));cc.append(nz.astype(np.int32));data.append(row[nz]*scale[nz])
            if epigraph:
                rr.append(np.array([pos],dtype=np.int32));cc.append(np.array([nv],dtype=np.int32));data.append(np.array([-epigraph]))
            bounds.append(rhs)
        for fullg in grids:
            _,maps=observed(fullg,c,True)
            for i,j in contacts(maps["gram"],args.contacts):
                g=slicegrid(fullg,slice(i,i+1),slice(j,j+1))
                value,row=joint_gram_row(g,g.state(c))
                add(row,peaks["gram"],-value)
            for i,j in contacts(maps["curvature"],args.contacts):
                g=slicegrid(fullg,slice(i,i+1),slice(j,j+1));ph=physical(g,c)
                value,row=focal_row(g,ph,0,0)
                add(np.r_[row,np.zeros(mcount)],0.,args.curvature-value)
            if not args.freeze_metric:
                for i in range(len(fullg.y)):
                    for k in range(2):
                        mr=np.zeros_like(mc);mr[:,k]=fullg.metric_B[0][i]
                        row=np.r_[np.zeros(nc),mr.ravel()]
                        z=float((fullg.metric_B[0][i]@mc)[k])
                        add(row,0.,args.metric_limit-z);add(-row,0.,args.metric_limit+z)
        if step==0:
            rng=np.random.default_rng(614721);delta=rng.normal(size=nv);delta/=np.linalg.norm(delta)
            fg=grids[-1];_,maps=observed(fg,c,True);i,j=max(contacts(maps["gram"],4),key=lambda ij:maps["gram"][ij])
            g=slicegrid(fg,slice(i,i+1),slice(j,j+1));value,row=joint_gram_row(g,g.state(c))
            h=1e-7;dx=delta[:nc].reshape(shape)
            dm=np.zeros_like(mc) if args.freeze_metric else delta[nc:].reshape(mc.shape)
            set_metric(mc+h*dm);gp=slicegrid(fg,slice(i,i+1),slice(j,j+1));vp=gram_row(gp,gp.state(c+h*dx),0,0)[0]
            set_metric(mc-h*dm);gm=slicegrid(fg,slice(i,i+1),slice(j,j+1));vm=gram_row(gm,gm.state(c-h*dx),0,0)[0]
            fd=(vp-vm)/(2*h);an=float(row@delta)
            rel=abs(fd-an)/max(abs(fd),abs(an),1e-8)
            print(json.dumps(dict(joint_gram_jvp_relative=rel,finite_difference=fd,analytic=an)),flush=True)
            assert rel<5e-5
            set_metric(mc)
            del maps,gp,gm
        mat=coo_matrix((np.concatenate(data),(np.concatenate(rr),np.concatenate(cc))),shape=(len(bounds),nv+1)).tocsc()
        del rr,cc,data
        ep=-np.asarray(mat[:,-1].toarray()).ravel();obj=ep>0
        price=np.zeros(len(bounds));price[obj]=np.exp(np.minimum(40.,40*(-np.asarray(bounds)[obj]/ep[obj]-1)))/ep[obj]
        scores=abs(np.asarray(mat[:,:nc].T@price).ravel())
        chosen=set(np.argsort(-scores,kind="stable")[:max(1,args.active-2*shape[0])])
        for k in range(shape[0]):
            start=k*shape[1];chosen.update(start+np.argsort(-scores[start:start+shape[1]],kind="stable")[:2])
        chosen.update(range(nc,nv))
        active=np.array(sorted(chosen),dtype=int);nf=len(active)
        mat=mat[:,np.r_[active,nv]].tocsc()
        objective=np.zeros(nf+1);objective[-1]=1.
        options=dict(dual_feasibility_tolerance=1e-9,primal_feasibility_tolerance=1e-9,threads=1,parallel=False,time_limit=240)
        sol=linprog(objective,A_ub=mat,b_ub=np.asarray(bounds),bounds=[(-1,1)]*nf+[(0,None)],method="highs",options=options)
        print(json.dumps(dict(step=step+1,lp_success=bool(sol.success),message=sol.message,rows=len(bounds),
              active_columns=nf,linear_fraction=float(sol.fun) if sol.success else None)),flush=True)
        if not sol.success:break
        fraction=(1+float(sol.fun))/2
        ident=eye(nf,format="csc");zero=csr_matrix((nf,1))
        upper=hstack([mat,csr_matrix((mat.shape[0],nf))],format="csc")
        absolute=vstack([hstack([ident,zero,-ident]),hstack([-ident,zero,-ident])],format="csc")
        extended=vstack([upper,absolute],format="csc")
        second=linprog(np.r_[np.zeros(nf+1),np.ones(nf)],A_ub=extended,
             b_ub=np.r_[bounds,np.zeros(2*nf)],bounds=[(-1,1)]*nf+[(0,fraction)]+[(0,1)]*nf,
             method="highs",options=options)
        print(json.dumps(dict(minimal_contact_success=bool(second.success),retained_fraction=fraction)),flush=True)
        if second.success:sol=second
        direction=np.zeros(nv);direction[active]=sol.x[:nf]*scale[active]
        dx=direction[:nc].reshape(shape)
        dm=np.zeros_like(mc) if args.freeze_metric else direction[nc:].reshape(mc.shape)
        del extended,upper,absolute,second,mat,sol
        accepted=False
        for alpha in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625):
            candidate=c+alpha*dx;candidate_metric=mc.copy() if args.freeze_metric else mc+alpha*dm
            report,p=evaluate(candidate,candidate_metric)
            good=p["gram"]<peaks["gram"]*(1-1e-10) and p["curvature"]<args.curvature
            good=good and p["area"]>.05 and p["diameter_observation"]<1.30 and p["metric_log_peak"]<=args.metric_limit+1e-12
            if good:
                c,mc=candidate,candidate_metric
                out=args.output.with_name(args.output.stem+f"-{step+1}.npz")
                np.savez(out,coeff=c,knots=knots,desc=np.asarray(desc),reference_order=order,zero_controls=4,
                      model=args.model,parabolic_sha=args.expected_parabolic,metric_coeff=mc,metric_knots=mk)
                print(json.dumps(dict(accepted=step+1,alpha=alpha,grids=report,coeff_sha=digest(c),
                      metric_sha=metric_digest(mk,mc),archive_sha=hashlib.sha256(out.read_bytes()).hexdigest(),
                      fixed_metric_refinement=bool(args.freeze_metric))),flush=True)
                accepted=True;break
            print(json.dumps(dict(rejected=step+1,alpha=alpha,**p)),flush=True)
        if not accepted:break
        gc.collect()
    np.savez(args.output,coeff=c,knots=knots,desc=np.asarray(desc),reference_order=order,zero_controls=4,
          model=args.model,parabolic_sha=args.expected_parabolic,metric_coeff=mc,metric_knots=mk)
    if args.freeze_metric:assert metric_digest(mk,mc)==initial_metric_sha
    print(json.dumps(dict(final_coeff_sha=digest(c),final_metric_sha=metric_digest(mk,mc),
          final=evaluate(c,mc)[0],same_complete_metric=bool(args.freeze_metric),
          final_archive_sha=hashlib.sha256(args.output.read_bytes()).hexdigest(),
          own_reach_paid=False,topic_complete=False)),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for key in ("source","parent","parabolic","resume","output"):p.add_argument("--"+key,type=Path,required=True)
    p.add_argument("--expected-parent",required=True);p.add_argument("--expected-parabolic",required=True)
    p.add_argument("--spans",type=int,default=96);p.add_argument("--modes",type=int,default=12)
    p.add_argument("--steps",type=int,default=24);p.add_argument("--contacts",type=int,default=100)
    p.add_argument("--active",type=int,default=1800);p.add_argument("--trust",type=float,default=.000003)
    p.add_argument("--metric-trust",type=float,default=.0002);p.add_argument("--metric-limit",type=float,default=.03)
    p.add_argument("--metric-spans",type=int,default=24);p.add_argument("--curvature",type=float,default=7.75)
    p.add_argument("--model",default="n:.88/.966/.015")
    p.add_argument("--freeze-metric",action="store_true");p.add_argument("--extra-grid",action="store_true")
    run(p.parse_args())

"""Transfer the coupled Lie and normal strain solver to the actual marked, four-group strong bridge."""
import argparse
import ast
import importlib.util
import inspect
import json
import os
from pathlib import Path
from types import SimpleNamespace as NS

for name in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[name]="1"
import numpy as np
from scipy.linalg import solve
from scipy.optimize import linprog
from scipy.sparse.linalg import LinearOperator,lsmr

HERE=Path(__file__).resolve().parent
KEYS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def module(name):
    spec=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m


def method(name,member,space):
    path=HERE/(name+".py")
    text=path.read_text()
    found=[node for node in ast.parse(text).body if getattr(node,"name",None)==member]
    if len(found)!=1:
        raise ValueError(("Changed shared scientific source",name,member))
    exec(compile(ast.Module(body=found,type_ignores=[]),str(path),"exec"),space)
    return space[member]


def native_pair():
    warp=module("3f95_strong_material_warp")
    source=inspect.getsource(warp.pair_jets)
    for a,b in (("ret=[[],[]]","ret=[[] for _ in ORDERS]"),("enumerate(((1,0),(0,1)))","enumerate(ORDERS)")):
        if source.count(a)!=1:raise ValueError("Changed paired native inlet evaluator")
        source=source.replace(a,b)
    env=dict(warp.__dict__,ORDERS=KEYS)
    exec(compile(source,str(warp.__file__),"exec"),env)
    return env["pair_jets"]


class Physical:
    def __init__(self,solver,F):
        self.solver,self.F=solver,F
        self.base=native_pair()

    def original(self,t,u):
        F=self.F
        vals=list(self.base(F.br,F.ends,F.seed,t,u))
        for record in (F.background_group,F.core,(F.meta["window"],F.M,F.W)):
            plus=self.solver.full.paired(F.br,record,t,u,KEYS,F.L)
            vals=[x+y for x,y in zip(vals,plus)]
        return vals

    def chart_second(self,t,u):
        F=self.F
        sel=t<=F.cc
        v,ang,db=F.chart.angular(u,F.mo)
        k=3*np.r_[np.arange(F.mo+1),np.arange(1,F.mo+1)]
        output=[]
        for r,q,B in ((2,0,ang),(1,1,db),(0,2,-k*k*ang)):
            p=(F.br.radial(np.clip(t/F.cc,0,1),F.sp,r)@F.C)/(F.L*F.cc)**r
            v1=np.sum(p[:,v]*B[:,v],axis=1);v2=np.sum(p[:,~v]*B[:,~v],axis=1)
            output.append(np.column_stack((np.where(sel,v1,0.),np.where(sel,v2,0.))))
        return output

    def canonical(self,t,u):
        F=self.F
        y,theta,J=F.coords(t,u)
        P,V,U,A,B,C=self.original(np.clip(y,0.,1.),theta)
        p,q,r,z=J.T
        v=p[:,None]*V+q[:,None]*U
        w=r[:,None]*V+z[:,None]*U
        out=[P,v,w]
        pairs=((p,q,p,q),(p,q,r,z),(r,z,r,z))
        for (a,b,c,d),K in zip(pairs,self.chart_second(t,u)):
            hab=(a*c)[:,None]*A+(a*d+b*c)[:,None]*B+(b*d)[:,None]*C
            out.append(hab+K[:,0,None]*V+K[:,1,None]*U)
        return out,theta

    def tensor(self,p,t,u):
        ans=[[] for k in KEYS]
        for part in np.array_split(t,max(1,(len(t)+5)//6)):
            tt,uu=np.repeat(part,len(u)),np.tile(u,len(part))
            vals,_=self.canonical(tt,uu)
            for a,b in zip(ans,vals):a.append(b.reshape(len(part),len(u),3))
        return [np.concatenate(a) for a in ans]

    def inverse(self,t,u):
        F=self.F;a,b=t.copy(),u.copy()
        for iteration in range(64):
            p,q,J=F.coords(a,b)
            ds,du=(p-t)*F.L,q-u
            err=max(float(abs(ds).max()),float(abs(du).max()))
            if err<=8e-15:
                return a,b,J,err
            xx,xy,yx,yy=J.T
            det=xx*yy-xy*yx
            if np.any(det<=0):
                raise ArithmeticError("Nonpositive inverse-marking Jacobian")
            a-=(yy*ds-yx*du)/(F.L*det)
            b-=(-xy*ds+xx*du)/det
            if np.any((a< -2e-13)|(a>1+2e-13)):
                raise ArithmeticError("Inverse chart left the closed bridge")
            a=np.clip(a,0.,1.)
        raise ArithmeticError("Actual physical-to-material marking did not converge")


def globe(v,phi):
    x,y,z=v.T;c,s=np.cos(phi),np.sin(phi)
    return np.column_stack((c*x-s*y,s*x+c*y,z))


def check_composition(P):
    t=np.array([.05631,.10713,.22321,.5527,.71813,.8321,.9821476091476091])
    u=np.array([.271,.181,.69,.843,1.375,.725,1.14])
    Y,theta=P.canonical(t,u)
    F=P.F;h=2.e-6
    true=F.original_jets(*F.coords(t,u)[:2])
    six=P.original(*F.coords(t,u)[:2])
    ft=max(float(abs(a-b).max()) for a,b in zip(true,six[1:3]))
    diff=0.
    for dt,du,ids in ((h/F.L,0.,(3,4)),(0.,h,(4,5))):
        plus,a=P.canonical(t+dt,u+du);minus,b=P.canonical(t-dt,u-du)
        for j,ref in enumerate(ids,1):
            approx=(globe(plus[j],a)-globe(minus[j],b))/(2*h)
            mid=globe(Y[ref],theta)
            diff=max(diff,float(np.max(abs(mid-approx)/(1+abs(mid)))))
    s0,u0=P.F.coords(t,u)[:2]
    ia,ib,_,ei=P.inverse(s0,u0)
    if ft>1e-11 or diff>1e-4 or np.max(abs(ia-t))+np.max(abs(ib-u))>3e-13:
        raise ArithmeticError(("Actual six-jet marking, inverse, or rotating-frame check failed",ft,diff,ei))
    return dict(first_jet_real_comparison=ft,Cartesian_second_jet_central_difference=diff,inverse_composition=ei)


def make_model(oracle,t,u,rt,au,power,ridge):
    spectral=method("3f95_short_arc_frozen_spectral","spectral",dict(np=np))
    z=NS(S=NS(spectral=NS(spectral=spectral)))
    env=dict(np=np,field=oracle.tensor,dot=lambda a,b:np.einsum("...i,...i->...",a,b),Z=z,
             D=NS(base=oracle.F.br),LinearOperator=LinearOperator,lsmr=lsmr,POWER=power,RIDGE=ridge)
    strain=method("3f95_short_toroidal_chart_strain","Strain",env)
    target=NS(port=NS(length=oracle.F.L),frozen=oracle.F.target)
    return strain(target,t,u,rt,au)


def paired_values(model,c,t,u,br):
    R=br.radial(t,model.rt,0);co=c.reshape(model.shape)
    phase=u[:,None]*(3*np.arange(model.au+1))
    return [np.einsum("ij,ij->i",R@(co[i]*model.scales[i]),np.sin(phase) if i==1 else np.cos(phase))
            for i in range(3)]


def project(oracle,model,c):
    """Fit the Cartesian displacement after undoing the exact current marking on the interpolation grid."""
    F=oracle.F;n,m=F.nw,F.M
    knots=np.r_[[0.]*5,np.linspace(0.,1.,n+1),[1.]*5]
    t=np.array([knots[i+1:i+6].mean() for i in range(len(knots)-6)])[3:-3]
    na=3*2**int(np.ceil(np.log2(4*m+8)))
    u=2*np.pi*np.arange(na)/na
    result=[];inverse_err=0.
    for a0 in range(0,len(t),5):
        ts=t[a0:a0+5];tt,uu=np.repeat(ts,na),np.tile(u,len(ts))
        a,b,J,err=oracle.inverse(tt,uu);inverse_err=max(inverse_err,err)
        V,U=F.original_jets(tt,uu)
        v=J[:,0,None]*V+J[:,1,None]*U;w=J[:,2,None]*V+J[:,3,None]*U
        normal=np.cross(v,w);normal/=np.linalg.norm(normal,axis=1)[:,None]
        alpha,beta,height=paired_values(model,c,a,b,F.br)
        delta=alpha[:,None]*v+beta[:,None]*w+height[:,None]*normal
        fft=np.fft.rfft(delta.reshape(len(ts),na,3),axis=1)*2/na
        fft[:,0]*=.5
        result.append(np.column_stack([(-fft[:,k,axis].imag if axis==1 else fft[:,k,axis].real) for axis,k in F.desc]))
    B=F.br.radial(t,n,0)
    rad=np.concatenate(result)
    values=solve(B,rad,assume_a="gen")
    err=float(abs(B@values-rad).max())
    if err>2e-12*max(float(abs(rad).max()),1.):
        raise ArithmeticError("The physical full-group spline fit differs at its true Greville nodes")
    return values,dict(inverse_site_error=inverse_err,physical_modal_fit=err,axis_sites=len(t),full_circle_angles=na)


def solutions(S,D,oracle,opt):
    t=np.unique(np.r_[0.,1.,np.linspace(0.,.14,46),(np.arange(opt.samples)+.371)/opt.samples,
                     .9821476091476091,.8802765072765073,.7721683991683992,.10272972972972973,.005016632016632016,.3542889812889813])
    u=(np.arange(opt.angles)+.317)*np.pi/(3*opt.angles)
    st=make_model(oracle,t,u,opt.radial,opt.modes,opt.power,opt.ridge)
    c,diag=st.solution(opt.iterations)
    co,proj=project(oracle,st,c)
    S.emit("marked-whole-space-coupled-strain-solve",first_and_second=check_composition(oracle),LSMR=diag,
           material_solution_SHA=S.green.array_sha(c),physical_direction_SHA=S.green.array_sha(co),projection=proj)
    masks=method("3f95_short_toroidal_chart_mixture","masks",dict(np=np))
    dirs=np.stack(masks(co))
    q=S.legacy.components(D.V,D.U);old,_=D.scores(q);base=max(old)
    index=[];cache={}
    D.add(cache,q,D.witnesses(q,180))
    for i in range(4):
        A,b=D.supports(cache,q,dirs)
        n=len(dirs)
        answer=linprog(np.r_[np.zeros(n),1.],A_ub=np.column_stack((A/base,-np.ones(len(A)))),
                       b_ub=-b/base,bounds=[(-1.7,1.7)]*n+[(0.,1.01)],method="highs")
        if not answer.success:break
        control=answer.x[:-1].copy()
        delta=np.tensordot(control,dirs,axes=1)
        index.append((dict(exchange=i+1,controls=[float(v).hex() for v in control]),delta))
        dv,du=D.delta(delta)
        _,j,h=S.legacy.quadratics(D.V,D.U,dv,du)
        pred=q+j;D.add(cache,pred,D.witnesses(pred,100))
        now=q+j+h;D.add(cache,now,D.witnesses(now,100))
    index.append((dict(exchange=0,full_coupled=True),co))
    return index


def boundary_fixture(S):
    F=object.__new__(S.physical_class(True))
    F.L=1.23;F.nw=12;F.M=2;F.desc=S.full.desc(F.M);F.cap=1.;F.o=NS()
    F.br=S.module("3f95_short_bridge");F.chart=S.module("3f95_strong_material_warp")
    F.rp=F.chart.rp
    F.C=.0004*np.sin(.36*np.arange(25).reshape(5,5))
    F.sp=6;F.mo=2;F.cc=.72
    F.W=.000022*np.sin(.7312*np.arange(11*len(F.desc)).reshape(11,-1))
    F.meta={"window":[0.,1.]}
    F.core=((0.,.36),0,np.array([[.00004,.00012],[-.00011,.00009]]))
    F.seed=(F.L,6,0,np.zeros((5,2)));F.frozen=(F.L,6,0,np.zeros((5,2)))
    ends=[(0,0),(2,0)]
    IN=np.array([[1.,0.],[0.,1.],[0.,0.]])
    OUT=np.array([[1.,F.L],[0.,-1.],[0.,0.]])
    def endpoint(uv,rc):
        return np.stack([np.stack([np.einsum("ucl,l->uc",F.br.angular(ends,uv,b),row) for b in range(3)]) for row in rc])
    F.ends=NS(rm=ends,rc=OUT,incoming_modes=lambda _: (ends,IN),left=lambda uv:endpoint(uv,IN),right=lambda uv:endpoint(uv,OUT))
    F.ref=F.rp.Replay(F.br,F.ends,np.pi*(2*np.arange(181)+1)/(6*181))
    S.full.with_record(F,([0.,.72],1,.00003*np.cos(.22*np.arange(25).reshape(5,5))),S.module("3f95_strong_local_bridge"))
    oracle=Physical(S,F)
    diagnostic=check_composition(oracle)
    t=(np.arange(37)+.3)/37;u=(np.arange(25)+.21)*np.pi/(25*3)
    state=make_model(oracle,t,u,10,4,1.5,.003)
    c,diag=state.solution(35)
    co,proj=project(oracle,state,c)
    if not 0<abs(co).max()<.1 or not diag["residual"]<diag["initial"]:
        raise ArithmeticError(("No genuine finite coupled response",diag,proj))
    return dict(model="physical clamped cylinder with nonzero two-dimensional chart",shape=list(co.shape),
                direction=S.green.array_sha(co),condition=diag["condition"],initial=diag["initial"],residual=diag["residual"],**proj,**diagnostic)


def main(o):
    S=module("3f95_strong_99958_sobolev_continuation")
    if o.fixture:
        print(json.dumps(dict(stage="whole-marked-coupled-strain-scientific-fixture",**boundary_fixture(S))),flush=True)
        return
    if o.manifest is None or o.work is None:raise ValueError("Need a selected physical manifest and output folder")
    meta=json.loads(o.manifest.read_text());files=module("3f95_strong_99958_whole_manifest").checked(meta)
    if not files.get("background"):raise ValueError("Need a real four-group strong position")
    inp=NS(**{k:Path(v) for k,v in files.items()},work=o.work,nest_parent=Path(meta["exact_nest_parent"]) if meta["exact_nest_parent"] else None)
    inp.work.mkdir(parents=True,exist_ok=False)
    inp.rational_bounds=S.nest.validate(inp.physical,inp.nest_parent,1.23)
    S.full.install_quadrature(S.prod.step)
    F=S.actual_field(inp)
    if F.cap!=1. or list(F.meta["window"])!=[0.,1.]:
        raise ValueError("The physical Greville projection requires a full-length active group")
    D=S.prod.independent_observer(F);oracle=Physical(S,F)
    meter=S.prod.step.PhysicalTrials(F,NS(radial_degree=4,energy_angles=379,energy_modes=S.prod.step.shape.DEFAULT_MODES,
             marker_angles=91,momenta=(0.,.22,-.22),minimum_violation=7.5e-7,mark_limit=4))
    q=S.legacy.components(D.V,D.U);old,_=D.scores(q);base=max(old)
    margin=S.nest.spectral_roundoff(D,inp.rational_bounds,base)
    obs,_=meter.prepare(F.W)
    proposals=solutions(S,D,oracle,o)
    lines=S.candidate_lines(D,q,base,old,proposals);accepted=None;attempts={};whole_count=0
    for rank,(union,canon,i,alpha,peaks) in enumerate(lines,1):
        if whole_count>=4:break
        if i in attempts and alpha>.8*attempts[i]:continue
        candidate=F.W+alpha*proposals[i][1]
        now=meter.trial_values(candidate)
        if not meter.allowed(now,obs):continue
        dv,du=D.delta(candidate-F.W);actual,sites=D.scores(S.legacy.components(D.V0+dv,D.U0+du))
        if max(abs(np.array(actual)-peaks))>3e-12:raise ArithmeticError("The saved additive full physical tangent model differs")
        if actual[0]+2*margin>=old[0] or max(actual)+2*margin>=base:continue
        xp=o.work/f"coupled-{rank}.npz";gp=xp.with_suffix(".json")
        S.full.save_child(F,xp,candidate,S.digest(inp.physical),S.digest(Path(__file__)),inp.nest_parent,S.nest)
        attempts[i]=alpha;whole_count+=1
        if not S.certify(inp,xp,gp):continue
        accepted=dict(physical=S.digest(xp),source=proposals[i][0],alpha=alpha.hex(),peaks=actual,sites=sites,whole_geometry=S.digest(gp))
        result=dict(meta)
        result["files"]=dict(meta["files"],physical=str(xp.resolve()))
        result["sha256"]=dict(meta["sha256"],physical=S.digest(xp))
        result.update(parent=S.digest(inp.physical),position=str(xp.resolve()),physical_sha=S.digest(xp),
                      terminal_geometry_path=str(gp.resolve()),terminal_whole_geometry=S.digest(gp),
                      terminal_common_grid_peak=actual[0],terminal_accepted_count=1,accepted_total=1)
        reference=dict(physical=inp.physical,chart=inp.chart,background=inp.background,nest_parent=inp.nest_parent)
        result["comparison_parent"]={k:(str(v.resolve()) if v else None) for k,v in reference.items()}
        result["comparison_parent_sha256"]={k:(S.digest(v) if v else None) for k,v in reference.items()}
        module("3f95_strong_99958_whole_manifest").checked(result)
        dest=o.work/"coupled-selected.json";dest.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
        accepted["manifest"]=str(dest.resolve())
        break
    S.emit("actual-marked-coupled-position-result",accepted=accepted,parent=S.digest(inp.physical),selection_sites=old,
           frozen=F.ids[2],material_chart=F.ids[-1],rational_margin=margin,full_descending_lines=len(lines))


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--fixture",action="store_true");ap.add_argument("--manifest",type=Path);ap.add_argument("--work",type=Path)
    ap.add_argument("--radial",type=int,default=44);ap.add_argument("--modes",type=int,default=27)
    ap.add_argument("--samples",type=int,default=147);ap.add_argument("--angles",type=int,default=105)
    ap.add_argument("--power",type=float,default=2.);ap.add_argument("--ridge",type=float,default=.004);ap.add_argument("--iterations",type=int,default=420)
    main(ap.parse_args())

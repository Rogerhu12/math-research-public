"""Continue the literal fourth certified canonical step with physical annulus capacity and area controls."""
import argparse, hashlib, importlib.util, json, os
from pathlib import Path
for name in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):os.environ[name]="1"
import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import linprog
S=Path(__file__).resolve().parent
def mod(name):
    p=S/(name+".py");sp=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
legacy=mod("3f95_strong_99958_fixed_chart_step")
def digest(p):return legacy.digest(p)
HIST="75d451ddd3819a32e9b40f6d9ceca14dccd50613af28de583134f0642f8a5d89"
accepted=[
 (5,1.0,"59b4e574525ccf2b839b1e3432373ba80c3568745b0019395aa97ee340e865e8",.00032381741764840534),
 (6,1.0,"7fee6ea8ef876a306e08c1bcf5221c1bb16e801e8e8a0f6d679dc01bbfdd216a",.0003231904125387438),
 (5,.9586697755016403,"55e44583ffebac693d086e4d193a5f69eb3e2e08a3d87e167345742af6059dce",.0003231089973960644),
 (8,.8378618272181637,"97d2d135fcd4318f8d0cdaa267ccd8e274b5d06d258370eaee653b74947eb6ad",.0003226233540504045)]
def compact(a):
    # Typically many of these independent optimization controls are exactly ±1.
    a=np.asarray(a).ravel();ind=np.flatnonzero((a!=0)&(a!=1)&(a!=-1))
    return dict(signs="".join("+" if z==1 else "-" if z==-1 else "." if z==0 else "x" for z in a),
                free_indices=ind.tolist(),free_hex=[float(a[i]).hex() for i in ind])
def replay(F,D,physical,work):
    curr=F.W.copy();selected=physical
    for level,(rounds,alpha,sha,expected) in enumerate(accepted,1):
        q=legacy.components(D.V,D.U);old,_=D.scores(q);base=max(old);dirs,piv=D.basis(q,base);cuts={};D.add(cuts,q,D.witnesses(q,100))
        for ex in range(rounds):
            A,b=D.supports(cuts,q,dirs);n=len(dirs)
            res=linprog(np.r_[np.zeros(n),1.],A_ub=np.column_stack((A/base,-np.ones(len(A)))),b_ub=-b/base,
                       bounds=[(-1.,1.)]*n+[(0.,1.000001)],method="highs",options={"dual_feasibility_tolerance":1e-9,"primal_feasibility_tolerance":1e-9})
            if not res.success:raise ValueError(("Historical physical LP failure",level,ex,res.message))
            coef=res.x[:n];change=np.tensordot(coef,dirs,axes=1)
            if ex+1==rounds:break
            v,u=D.delta(change);_,j,_=legacy.quadratics(D.V,D.U,v,u);linear=q+j;keys=list(cuts)
            dual=-np.asarray(res.ineqlin.marginals);slack=np.asarray(res.ineqlin.residual)
            keep=np.unique(np.r_[np.flatnonzero(dual>1e-9),np.argsort(slack)[:220]])
            cuts={keys[i]:cuts[keys[i]] for i in keep};D.add(cuts,linear,D.witnesses(linear,80));D.add(cuts,q,D.witnesses(q,25))
        curr=curr+alpha*change;path=work/f"literal-replay-{level}.npz";F.save(path,curr,digest(selected),F.ids[-1])
        if digest(path)!=sha:raise ArithmeticError(("Historical stored position differs",level,digest(path),sha))
        v,u=D.delta(curr-F.W);D.V,D.U=D.V0+v,D.U0+u;pk,sites=D.scores(legacy.components(D.V,D.U))
        if abs(pk[0]-expected)>3e-13:raise ArithmeticError(("Historical common-grid peak differs",level,pk,expected))
        legacy.emit("exact-certified-predecessor-replayed",level=level,stored=sha,peak=pk[0],rounds=rounds,alpha=alpha,mixing=compact(coef));selected=path
    return F,D,curr,selected
class Moment:
    """Dirichlet radial trial and unit-flux Thomson trial, evaluated before the material chart."""
    def __init__(self,F,nt=4,nu=379):
        self.F=F;loc=mod("3f95_strong_local_bridge")
        kk=[0,1,.0001/3,.0001,1-.0001,1-.0001/3]
        for state in (F.seed,F.frozen):kk.extend(np.linspace(0,1,state[1]+1))
        for a,b,C in (F.core,(F.meta["window"],F.M,F.W)):kk.extend(np.linspace(*a,len(C)+2))
        k=np.unique(kk);zz,w=np.polynomial.legendre.leggauss(nt);dt=np.diff(k)
        t=(k[:-1,None]+dt[:,None]*(zz+1)/2).ravel();wt=(dt[:,None]*w/2).ravel()
        u=(np.arange(nu)+.371)*2*np.pi/nu;self.w=wt[:,None,None]/nu
        g=np.concatenate([F.chart.fixed_metric(F.ref,F.frozen,t[s:s+8]) for s in range(0,len(t),8)])
        self.h=(g[:,0]/g[:,1])[:,None,None];self.extent=float(wt@np.sqrt(g[:,0]/g[:,1]));self.area=float(wt@np.sqrt(g.prod(axis=1)))
        rad=np.clip(t/F.cap,0,1);self.r=[F.br.radial(rad,F.nw,d)/(F.L*F.cap)**d for d in (0,1)]
        for r in self.r:r[t>F.cap]=0.
        self.a=[F.br.angular(F.desc,u,d) for d in (0,1)]
        rr=F.rp.Replay(F.br,F.ends,u);self.V=np.empty((len(t),nu,3));self.U=np.empty_like(self.V);keys=[(1,0),(0,1)]
        for i in range(0,len(t),8):
            k0=t[i:i+8];m=rr.jets(F.seed,k0,keys);c=loc.extension(F.br,*F.core,k0,u,keys,F.L);w0=loc.extension(F.br,F.meta["window"],F.M,F.W,k0,u,keys,F.L)
            self.V[i:i+len(k0)],self.U[i:i+len(k0)]=[x+y+z for x,y,z in zip(m,c,w0)]
    def measure(self,W,gradient=False):
        delta=W-self.F.W;r0,r1=self.r;a0,a1=self.a
        V=self.V+np.einsum("tk,uck->tuc",r1@delta,a0,optimize=True);U=self.U+np.einsum("tk,uck->tuc",r0@delta,a1,optimize=True)
        dot=lambda a,b:np.einsum("tuc,tuc->tu",a,b)[:,:,None]
        E,F,G=dot(V,V),dot(V,U),dot(U,U);a=np.linalg.norm(np.cross(V,U),axis=-1)[:,:,None]
        area=float(np.sum(self.w*a)/self.area-1);lower=float(self.extent/np.sum(self.w*E/a)-1);upper=float(np.sum(self.w*self.h*G/a)/self.extent-1)
        triple=[area,lower,upper]
        if not gradient:return triple
        av=(G*V-F*U)/a;au=(E*U-F*V)/a;rows=[]
        for pv,pu in ((av/self.area,au/self.area),(-self.h*G/a**2*av/self.extent,self.h*(2*U/a-G/a**2*au)/self.extent)):
            rows.append(r1.T@np.einsum("tuc,uck->tk",self.w*pv,a0,optimize=True)+r0.T@np.einsum("tuc,uck->tk",self.w*pu,a1,optimize=True))
        return triple,np.stack(rows)
    def check(self,W):
        val,rows=self.measure(W,True);n=len(W);i=np.arange(n)[:,None];k=np.arange(W.shape[1])[None,:]
        d=3e-6*np.sin((i+1)*.17+(k+1)*.13)*np.exp(-k/21)
        h=.025;p=np.asarray(self.measure(W+h*d));m=np.asarray(self.measure(W-h*d))
        finite=(p[[0,2]]-m[[0,2]])/(2*h);analytic=rows.reshape(2,-1)@d.ravel();err=float(np.max(abs(finite-analytic)))
        if err>2e-9:raise ArithmeticError(("Annulus physical first variation disagrees",finite.tolist(),analytic.tolist(),err))
        legacy.emit("actual-capacity-area-shape-adjoint-test",baseline=val,error=err,finite=finite.tolist(),analytic=analytic.tolist())
    def directions(self,rows,values,base):
        F=self.F;k=np.array([j for c,j in F.desc]);ans=[];s=np.linspace(0,1,len(F.W))
        for row in rows:
            for width,mode in ((3.,14.),(6.,8.),(1.7,31.)):
                for window in (np.ones(len(s)),np.exp(-((s-.22)/.21)**2),np.exp(-((s-.65)/.22)**2)):
                    a=gaussian_filter1d(row,width,axis=0,mode="constant")*window[:,None]/(1+(k/mode)**4)
                    peak=float(abs(a).max())
                    if peak<1e-20:continue
                    a*=min(.00009/peak,1.1e-5/max(abs(np.sum(a*row)),1e-28));ans.append(a)
        return np.stack(ans)
def moment_lp(A,b,base,dirs,mom,values,report,level,ex):
    n=len(dirs);eq=mom.reshape(2,-1)@dirs.reshape(n,-1).T;targets=np.array([values[0],values[2]])
    for fraction,slack in ((.035,0.),(.0,.25e-6),(0.,np.inf)):
        mat=np.column_stack((A/base,-np.ones(len(A))));rhs=-b/base
        if np.isfinite(slack):
            tol=np.maximum(.55e-6,(1-fraction)*abs(targets))+slack
            mat=np.vstack((mat,np.c_[eq/1e-5,np.zeros(2)],np.c_[-eq/1e-5,np.zeros(2)]))
            rhs=np.r_[rhs,(tol-targets)/1e-5,(tol+targets)/1e-5]
        z=linprog(np.r_[np.zeros(n),1.],A_ub=mat,b_ub=rhs,bounds=[(-1.,1.)]*n+[(0.,1.000001)],method="highs",
                  options={"dual_feasibility_tolerance":1e-9,"primal_feasibility_tolerance":1e-9})
        if z.success:
            report("physical-moment-lp",level=level+5,exchange=ex+1,fraction=fraction,fallback=not np.isfinite(slack),predicted=(targets+eq@z.x[:n]).tolist());return z
    return z
def next_levels(F,D,W,selected,o):
    path=Path(legacy.__file__);text=path.read_text();start=text.index("def solve(o,physical,clock):");end=text.index('if __name__=="__main__":',start)
    core=text[start:end]
    def once(q,old,new):
        if q.count(old)!=1:raise ValueError(("Frozen scientific replacement differs",old))
        return q.replace(old,new)
    core=once(core,'F=Field(o,physical,clock);D=Observer(F);W=F.W.copy();selected=physical;history=[];',
              'F,D,W,selected=prior;history=[];')
    core=once(core,'dirs,piv=D.basis(q,base);cuts={};','local,piv=D.basis(q,base);values,mom=energy.measure(W,True);dirs=np.concatenate((local,energy.directions(mom,values,base)));emit("full-field-current-physical-invariants",level=level+5,area_and_capacity=values);cuts={};')
    q0=core.index('res=linprog(');q1=core.index('            if not res.success:',q0)
    core=core[:q0]+'res=moment_lp(A,b,base,dirs,mom,values,emit,level,ex)\n'+core[q1:]
    core=once(core,'dual=-np.asarray(res.ineqlin.marginals);slack=np.asarray(res.ineqlin.residual)','dual=-np.asarray(res.ineqlin.marginals)[:len(keys)];slack=np.asarray(res.ineqlin.residual)[:len(keys)]')
    core=once(core,'proof=o.work/f"fixed-chart-geometry-{level+1}-{k}.json"','''now=energy.measure(C)
            if max(abs(now[0]),abs(now[2]))>max(abs(values[0]),abs(values[2]))+1.5e-6:
                emit("physical-invariant-ray-rejected",area_and_capacity=now,previous=values);continue
            proof=o.work/f"fixed-chart-geometry-{level+1}-{k}.json"''')
    core=once(core,'history.append(item);emit("actual-certified-fixed-chart-step",**item);break','item.update(canonical_level=level+5,relative_area_and_capacity=now,compact_mixing=compact(coef));history.append(item);emit("actual-certified-fixed-chart-step",**item);break')
    core=once(core,'result=dict(starting_physical=F.ids[5],','result=dict(starting_physical=previous_canonical_hash,')
    energy=Moment(F);energy.check(W);env=dict(legacy.__dict__);env.update(previous_canonical_hash=accepted[-1][2],prior=(F,D,W,selected),energy=energy,moment_lp=moment_lp,compact=compact)
    exec(compile(core,str(Path(__file__)), "exec"),env);env['solve'](o,selected,None)
def main(o):
    if digest(Path(legacy.__file__))!=HIST:raise ValueError("Frozen four-step implementation differs")
    o.work.mkdir(parents=True,exist_ok=True);reco=mod("3f95_strong_99958_resume_joint")
    inputs=(o.collar,o.port,o.frozen,o.seed,o.core,o.overlay)
    physical,clock=reco.recover(inputs,o.work/"accepted-d1a2")
    F=legacy.Field(o,physical,clock);D=legacy.Observer(F);F,D,W,selected=replay(F,D,physical,o.work)
    def save(path,C,previous,chart):
        with path.open("xb") as f:np.savez_compressed(f,overlapC=C,window=F.meta["window"],modes=F.M,seedSHA=F.ids[3],frozenSHA=F.ids[2],previousSHA=F.ids[4],effectiveMouthSHA=F.meta["effectiveMouthSHA"],sourceSHA=digest(Path(__file__)),previousOverlaySHA=previous,fixedMaterialChartSHA=chart)
    F.save=save;next_levels(F,D,W,selected,o)
def production(o):
    """Let the frozen production coordinator supply its actual six input paths."""
    from types import SimpleNamespace
    up=mod("3f95_strong_99958_replay")
    if digest(Path(up.__file__))!="2845eb321e8770571a1a11c067fe8d12e83ffa60fa0ca2b30875b3b4ef852e9f":raise ValueError("Historical coordinator differs")
    original=up.py
    def dispatch(name,*args):
        if name!="3f95_strong_99958_fixed_chart_step":return original(name,*args)
        if len(args)!=9 or args[7]!="--continuation-steps":raise ArithmeticError(("Unexpected historical entry arguments",name,len(args)))
        names=("collar","port","frozen","seed","core","overlay","work")
        return main(SimpleNamespace(**dict(zip(names,args[:7])),continuation_steps=int(args[8])))
    up.py=dispatch
    opts=SimpleNamespace(work=o.work,checkpoint=[],legacy_source=o.legacy_source,frame_source=o.frame_source,resume_five=True,
                         continue_joint=True,continuation_steps=o.continuation_steps,schur_exchange=False,schur=False,cdf=False,density=1536,
                         spans=96,new_literal=True,material=False,geometry=True,steps=5)
    up.main(opts)
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest="mode",required=True)
    a=sub.add_parser("inputs")
    for key in ("collar","port","frozen","seed","core","overlay","work"):a.add_argument(key,type=Path)
    a.add_argument("--continuation-steps",type=int,default=8)
    a=sub.add_parser("production");a.add_argument("work",type=Path);a.add_argument("--legacy-source",type=Path);a.add_argument("--frame-source",type=Path);a.add_argument("--continuation-steps",type=int,default=8)
    args=p.parse_args();(production if args.mode=="production" else main)(args)

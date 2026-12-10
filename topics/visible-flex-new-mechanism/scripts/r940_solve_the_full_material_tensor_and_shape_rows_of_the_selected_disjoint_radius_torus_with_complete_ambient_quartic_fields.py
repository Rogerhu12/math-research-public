"""Refit the complete nonconstant envelope by one periodic ambient quartic field on every physical time slice."""
from pathlib import Path
import inspect,json
import numpy as np
from scipy.spatial import cKDTree
from flint import arb,ctx
import actual_nonconstant_radius as prior
import continue_true_radius_jets as selected
from actual_nonconstant_radius import Nonconstant,jets,DEN
from actual_second_contact_full_envelope import positive_mass,foot
from parallel_envelope import power_pairs
from affine_conformal_rows import Periods
from physical_conormal_world import focal
from finite_cylindrical_world_cones import spectrum
from joint_period_physical_torus_step import points,unique_rows,distances,report
from ambient_quartic_jets import AmbientQuartic,sample
from full_ambient_radius_operator import node,metric_rows,invariants
from true_radius_material_rows import move,rows as material_rows,SIZE,CDEN,FixedMarks,det_margin
from selected_disjoint_parent import ID,ZIP
from positive_envelope_coframe import check as check_frame
from attainable_envelope_jets import directed_bounds

NAME='actual_disjoint_two_jet_envelope_on_the_returned_induced_initial_metric.json'
BANK='time_dependent_ambient_sphere_radius_jets_and_true_integer_coefficients.json'


class Actual:
    def __init__(self,p):
        bound=json.loads((p/'bound_complete_physical_parent.json').read_text())
        rec=json.loads((p/NAME).read_text());store=json.loads((p/BANK).read_text())
        if bound['run']!=ID or bound['sha256']!=ZIP or rec['parent']!=prior.RUN:raise ArithmeticError('wrong returned radius object')
        # Reconstruct the predecessor from its own archived inputs, with the current true download binding.
        env={**prior.__dict__,'RUN':ID,'ZIP':ZIP}
        exec(compile(inspect.getsource(prior.Actual),'underlying-radius-frames','exec'),env)
        self.old=env['Actual'](p);self.ts=self.old.ts;self.qh=self.old.qh;self.g=self.old.g;self.ref=self.old.ref
        self.r=self.old.r;self.D=self.old.D;self.b=self.old.b
        self.img=arb(rec['image_lower']).lower();self.signed=[arb(a).lower() for a in rec['signed_lower_over_D']]
        self.mark_points=points((25,29))[self.old.labels]
        self.marks=FixedMarks(self.old.base.proof)
        self.clock=np.asarray(store['clock']);self.bank=store['bank'];self.choice=rec['selected']
        self.gain=rec['gains'][self.choice];selected.TERMINAL=np.asarray(store['terminal_factors'])
        if self.ref.sha!=rec['metric'] or self.b!=rec['center_offset'] or len(self.clock)!=len(self.bank):
            raise ArithmeticError('induced metric or true radius clock changed')
        self.slope=(self.old.slope+arb(self.gain)*arb(rec['gradient_extra'])).upper()
        amplitude=arb(0)
        for terms,ticks,groups,_ in self.bank:
            for group in groups:
                size=sum((arb(ticks[i])*directed_bounds(terms[i])[0]/DEN for i in group),arb(0))
                amplitude=max(amplitude,size.upper())
        self.absf=(self.old.absf_ub+arb(self.gain)*amplitude).upper()
        if not self.slope<arb('.75'):raise ArithmeticError('underlying true normal graph slope')
    def frame(self,t,q):
        S=self.old.frame(t,q)
        if not self.gain:return S
        ts,cs=selected.controls(self.clock,self.bank,t);add=jets(S.X,ts,self.gain*cs)
        return Nonconstant(S.center,*(a+b for a,b in zip(S.ambient,add)))


def field(clock,coeff,t):
    j=np.clip(np.searchsorted(clock,t,side='right')-1,0,len(clock)-2)
    u=np.clip((t-clock[j])/(clock[j+1]-clock[j]),0.,1.)
    return ((1-u)*coeff[j]+u*coeff[j+1])/DEN


def evaluate(A,times,q,clock,coeff,gains,grid=None,all_feet=False):
    H=A.ref.at(q);rows=np.zeros((len(gains),6));where=np.zeros((len(gains),3,3))
    classes=[];href=A.ref.period(grid) if grid else None
    for t in times:
        base=A.frame(t,q);u=field(clock,coeff,t)
        world=u[:13**3];material=u[13**3:]
        d=sample(base.X,world);tree=cKDTree(base.X) if all_feet else None;stats=[]
        for j,gain in enumerate(gains):
            S=base;dnow=d;JJ=None
            if not grid and not all_feet and gain and np.any(material):
                z,JJ=move(q,t,gain*material,A.marks)
                S=A.frame(t,z);dnow=sample(S.X,world)
            F,T,n,N,positive=S.center.evaluate(*(a+gain*v for a,v in zip(S.ambient,dnow)),r=0.)
            if JJ is not None:T=JJ@T;N=JJ@N
            if grid:
                P=Periods(T.reshape(*grid,2,3));m=positive_mass(n,N)[0]
                stats.append([float(distances(P.H[None],href)[0]),float(P.density.mean()),m])
            else:
                e=spectrum(T,H)[0];k,i=focal(T,N,limit=1);p=e.argmax(0)
                a=np.r_[e[p,np.arange(2)],A.r*np.sqrt(k[0])];idx=np.r_[p,i[0]]
                if positive.min()<=0:a+=1e8
                for v in range(3):
                    if a[v]>rows[j,v]:rows[j,v]=a[v];where[j,v]=[t,*q[idx[v]]]
                if all_feet:
                    rows[j,3:5]=np.maximum(rows[j,3:5],foot(F,n,A.r))
                    rows[j,5]=max(rows[j,5],*(1-k[-1].min() for k in power_pairs(S,F,n,A.r,tree)))
        classes.append(stats)
    if grid:
        a=np.asarray(classes);J0=a[0,0,1];P0=a[0,0,2]
        return np.stack((a[:,:,0].max(0),abs(np.log(a[:,:,1]/J0)).max(0),abs(a[:,:,2]-P0).max(0)),axis=1),J0,P0
    return rows,where



def validate(A):
    from scipy.linalg import eigh
    shape=(13,15);q=points(shape);H=A.ref.at(q);href=A.ref.period(shape)
    rng=np.random.default_rng(94012);step=2**-15;out=[]
    for t in (0.,.439,1.):
        S=A.frame(t,q);G=AmbientQuartic(S.X);c=.011*rng.normal(size=G.size);j=G.action(c)
        if max(np.max(abs(a-b)) for a,b in zip(j,sample(S.X,c)))>2e-11:raise ArithmeticError("sparse and separable radius jets disagree")
        F,res,_,_=metric_rows(S,G,H)
        L=np.linalg.inv(np.linalg.cholesky(H));P=Periods(S.T.reshape(*shape,2,3))
        ev,V=eigh(P.H,href);J0=P.density.mean();P0=positive_mass(S.n,S.N)[0]
        R,rr=invariants(S,G,shape,href,J0,P0);X=[];Y=[]
        for sign in (-1,1):
            _,T,n,N,_=S.center.evaluate(*(v+sign*step*w for v,w in zip(S.ambient,j)))
            e=L@T;z=e@e.swapaxes(-1,-2)-np.eye(2);pp=Periods(T.reshape(*shape,2,3))
            X.append(np.r_[z[:,0,0],np.sqrt(2)*z[:,0,1],z[:,1,1]])
            Y.append(np.r_[np.log(np.diag(V.T@pp.H@V)),np.log(pp.density.mean()/J0)])
        left=(X[1]-X[0])/(2*step);right=F@c
        mass=(Y[1]-Y[0])/(2*step);dw=R[:3]@c
        err=[float(np.max(abs(left-right))/(1+np.max(abs(right)))),float(np.max(abs(mass-dw))/(1+np.max(abs(dw))))]
        nmat=2*SIZE[0]*SIZE[1]
        dmat=.004*rng.normal(size=nmat);FF,_,_=material_rows(A,t,q,H,S);spec=[]
        for sign in (-1,1):
            z,J=move(q,t,sign*step*dmat,A.marks)
            state=A.frame(t,z);cc=AmbientQuartic(state.X);ds=cc.action(c)
            _,uu,_,_,_=state.center.evaluate(*(a+sign*step*b for a,b in zip(state.ambient,ds)))
            T=L@J@uu;v=T@T.swapaxes(-1,-2)-np.eye(2);spec.append(np.r_[v[:,0,0],np.sqrt(2)*v[:,0,1],v[:,1,1]])
        action=F@c+FF@dmat
        err.append(float(np.max(abs((spec[1]-spec[0])/(2*step)-action))/(1+np.max(abs(action)))))
        if max(err)>5e-5:raise ArithmeticError(('true ambient spline action or integral gradient',t,err))
        out.append([t,*err,check_frame(A,t,q,H)])
    return out


def main():
    ctx.prec=192;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);A=Actual(p)
    audit=validate(A)
    clock=np.unique(np.r_[A.ts[::16],A.ts[[0,1,2,23,140,164,192,193,194,195,230,292,328,-1]],(np.arange(15)+.421)/15])
    q=unique_rows(np.vstack((points((29,33),.437),A.qh[::13])));geo=unique_rows(np.vstack((points((37,43),.591),A.g['BG'].x[::6])))
    shape=(25,29);hq=points(shape);H=A.ref.at(q);href=A.ref.period(shape)
    grid=AmbientQuartic(A.frame(0.,q[:2]).X);coeff=np.zeros((len(clock),grid.size+2*SIZE[0]*SIZE[1]),dtype=np.int64)
    caps,J0,P0=evaluate(A,clock,hq,clock,coeff,[0],grid=shape);stats=[]
    for k,t in enumerate(clock[1:],start=1):
        coeff[k],ss=node(A,t,q,geo,hq,shape,H,href,J0,P0,caps[0]);stats.append(ss)
    raw=coeff.copy();coeff=coeff.astype(float)
    end=grid.terminal_factors(A.frame(1.,A.mark_points).X);coeff[-1,:grid.size]*=end
    chart=(raw[:,grid.size:]//2).reshape(len(clock),2,*SIZE).transpose(0,2,3,1)
    margins=det_margin(chart,A.marks.radius)
    # For any two nonnegative terminal multipliers <=1, an edge difference is bounded
    # by max(|a-b|,|a|,|b|). The bound is valid for the exact geometric mask.
    cube=raw[:,:grid.size].reshape(len(clock),grid.n,grid.n,grid.n)
    di=max(int(abs(np.roll(cube,-1,axis=i)-cube).max()) for i in (1,2,3))
    terminal_max=int(abs(raw[-1,:grid.size]).max());terminal_edge=max(terminal_max,max(int(abs(np.roll(cube[-1],-1,axis=i)-cube[-1]).max()) for i in range(3)))
    extra=(arb(3).sqrt()*grid.n*max(di,terminal_max)/(int(grid.length)*DEN)).upper()
    if not A.slope+extra<arb('.88'):raise ArithmeticError('nonconstant normal did not remain defined globally')
    gend=arb(3).sqrt()*grid.n*terminal_edge/(int(grid.length)*DEN)
    disp=(arb(terminal_max)/DEN+A.absf*gend/(1-(A.slope+extra)**2).sqrt()).upper()
    gains=[0.,1.,.5,.25,.125,.0625];ts=np.unique(np.r_[clock,A.ts[::4],(np.arange(31)+.37)/31])
    work,at=evaluate(A,ts,q,clock,coeff,gains);ids=[0]+[j for j in range(1,len(gains)) if work[j,:2].max()<work[0,:2].max()-1e-8 and work[j,2]<1.007 and A.img>gains[j]*disp]
    hg=(43,47);ht=np.unique(np.r_[ts,A.ts[::3],(np.arange(47)+.679)/47])
    inv,_,_=evaluate(A,ht,points(hg),clock,coeff,[gains[j] for j in ids],grid=hg)
    # The marked harmonic range is diagnostic; a plateau can coexist with genuine pointwise metric descent.
    use=list(ids)
    hi=unique_rows(np.vstack((A.qh,geo,points((53,59),.613),at.reshape(-1,3)[:,1:])));tt=np.unique(np.r_[A.ts,clock,(np.arange(89)+.717)/89])
    held,wh=evaluate(A,tt,hi,clock,coeff,[gains[j] for j in use]);check=[i for i in range(1,len(use)) if held[i,:2].max()<held[0,:2].max()-1e-8 and held[i,2]<1.]
    if check:
        geo2=unique_rows(np.vstack((geo,wh.reshape(-1,3)[:,1:],points((37,43),.427))))
        tested,_=evaluate(A,tt,geo2,clock,coeff,[gains[use[i]] for i in check],all_feet=True)
    else:tested=np.empty((0,6))
    good=[i for i,v in zip(check,tested) if v[2:].max()<1.]
    sel=use[min(good,key=lambda i:held[i,:2].max())] if good else 0
    info=dict(material_jacobian_factors=margins,true_derivative_checks=audit,source=ID,previous_gain=A.gain,target=A.ref.sha,D=str(A.D),signed=[str(x) for x in A.signed],
              image=str((A.img-gains[sel]*disp).lower()),gradient_limit=str((A.slope+extra).upper()),
              terminal_budget=str(disp),model=stats,work=work.tolist(),global_indices=ids,invariants=inv.tolist(),
              indices=use,held=held.tolist(),foot_indices=[use[j] for j in check],true_feet=tested.tolist(),selected=sel,gains=gains)
    report(out,'a_complete_ambient_quartic_radius_update_on_the_actual_chosen_disjoint_envelope.json',info)
    np.savez_compressed(out/'the_complete_periodic_ambient_scalar_quartic_coefficients.npz',ticks=raw,clock=clock,
                        terminal_factors=end,ambient_side=grid.n,length=grid.length,denominator=DEN,material_ticks=chart,material_denominator=CDEN,chosen=gains[sel])
    print('complete ambient induced-metric radius update',info,flush=True)
if __name__=='__main__':main()

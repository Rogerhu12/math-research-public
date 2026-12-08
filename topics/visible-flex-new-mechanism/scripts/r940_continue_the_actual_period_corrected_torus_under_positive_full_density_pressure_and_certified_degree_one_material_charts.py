"""Minimize the largest smoothed canonical density ranges using real fields,
translations, the shared periods/area and the full physical rolling rows."""
import json
from pathlib import Path

import clarabel
import numpy as np
import scipy.sparse as sp
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize
from scipy.special import logsumexp

import r940_compare_the_full_smoothed_pushforward_densities_of_actual_torus_harmonic_coordinates_and_differentiate_their_maximum_time_range as heat
import r940_restore_focal_and_two_foot_margins_in_the_period_and_area_tangent_space_of_a_genuine_moving_torus_while_bounding_the_whole_gram_spectrum as phys

act, chart, world, pr, reg, adj = phys.act, phys.chart, phys.world, phys.pr, phys.reg, heat.adj

def score(mass,gamma,eta,gradient=False):
    v=np.log(mass);g=logsumexp(gamma*v,axis=0);h=logsumexp(-gamma*v,axis=0)
    span=(g+h-2*np.log(len(v)))/gamma;k=logsumexp(eta*span)
    val=(k-np.log(span.size))/eta
    if not gradient:return float(val),float(np.ptp(v,axis=0).max())
    return float(val),np.exp(eta*span-k)[None]*(np.exp(gamma*v-g[None])-np.exp(-gamma*v-h[None]))/mass

class Measures:
    def __init__(self,st,hs,c,knots):
        line=CubicSpline(knots,c,axis=0)
        self.P=[adj.Periods(s.tensors(line(h))) for s,h in zip(st,hs)]
        self.hs=hs

    def translate(self,knots,b,order,side):
        init=np.array([heat.HeatImage(p,np.zeros(2),order,side).rho for p in self.P])
        fk=np.fft.fft2(init,axes=(1,2))
        k=2*np.pi*np.fft.fftfreq(side,d=1/side);x,y=np.meshgrid(k,k,indexing='ij')
        basis=CubicSpline(knots,np.eye(len(knots)),axis=0)(self.hs)
        def objective(delta):
            ds=delta.reshape(-1,2)
            db=np.vstack((np.zeros(2),ds));shift=basis@(b+db)
            e=np.exp(-1j*(shift[:,0,None,None]*x[None]+shift[:,1,None,None]*y[None]))
            f=e*fk;mass=np.fft.ifft2(f,axes=(1,2)).real
            if mass.min()<=0:raise ArithmeticError('invalid periodic translated positive kernel')
            val,g=score(mass,40.,22.,True);dg=[]
            for q in (x,y):
                partial=np.fft.ifft2(-1j*q[None]*f,axes=(1,2)).real
                dg.append(np.sum(g*partial,axis=(1,2)))
            vv=basis.T@np.stack(dg,axis=1)
            # The additional term controls the size of a single translation
            # update. It has no bearing on the reported density objective.
            return val+.02*np.sum(ds*ds),vv[1:].ravel()+.04*delta
        res=minimize(objective,np.zeros(2*(len(b)-1)),method='L-BFGS-B',jac=True,
                     bounds=[(-.035,.035)]*(2*(len(b)-1)),options=dict(maxiter=30,ftol=1e-12))
        return b+np.vstack((np.zeros(2),res.x.reshape(-1,2)))

    def price(self,knots,b,order,side,need=False):
        shift=CubicSpline(knots,b,axis=0)(self.hs)
        return heat.objective(self.P,shift,order,side,gamma=40.,eta=22.,loads=need)

def derivative(st,meas,hs,knots,b,k,side):
    report,load,shift=meas.price(knots,b,k,side,True)
    at=CubicSpline(knots,np.eye(len(knots)),axis=0)(hs)
    local=np.array([np.einsum('pib,pid->bd',s.DP,v.reshape(-1,2,3)) for s,v in zip(st,load)])
    grad=np.einsum('ij,ibd->jbd',at,local)
    return report,grad,at.T@shift

def trial_rows(geom,extra,fit,c,target,dref,r,cap):
    rows=phys.Rows()
    for j,(g,s) in enumerate(zip(geom,fit)):
        v,J=s.invariants(c[j],True)
        for k in range(3):
            for sign in (-1,1):
                rows.add([6e-7-sign*(v[k]-target[k])],[(j,sign*J[k])],
                         [(phys.ITARGET+k,-sign*phys.TARGET_SCALE[k])])
        g.add_geometry(rows,j,c[j],r,dref)
    for g,w in extra:g.add_geometry(rows,w,np.tensordot(w,c,axes=1),r,dref)
    phys.add_spectrum(rows,geom,c,cap)
    return rows

def direction(geom,extra,fit,c,target,base,cap,g):
    dref=base['D0'];r=.1*dref+min(.0012,base['min_gap']-.00016)
    rows=trial_rows(geom,extra,fit,c,target,dref,r,cap)
    A=rows.matrix();bs=np.asarray(rows.rhs)
    ni=phys.NVAR;box=sp.eye(ni,format='csr');A=sp.vstack((A,box,-box),format='csc')
    lim=np.r_[np.full(phys.NPHYS,.65),.8,.8,.8,.45,.002]
    lower=lim.copy();lower[-1]=0;bs=np.r_[bs,lim,lower]
    d2=sp.diags([np.ones(phys.NT-2),-2*np.ones(phys.NT-2),np.ones(phys.NT-2)],[0,1,2],
                shape=(phys.NT-2,phys.NT),format='csr')
    P=sp.block_diag((sp.kron(sp.eye(phys.NT)*.017+.065*(d2.T@d2),sp.eye(phys.BLOCK)),
                      sp.diags([.022,.022,.022,.018,.003])),format='csc')
    qq=(g.reshape(phys.NT,-1)*phys.SCALE).ravel()
    norm=np.linalg.norm(qq);q=np.r_[.11*qq/max(norm,1e-15),0.,0.,0.,0.,60.]
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=130
    sol=clarabel.DefaultSolver(sp.triu(P,format='csc'),q,A,bs,[clarabel.NonnegativeConeT(len(bs))],settings).solve()
    x=np.asarray(sol.x)
    if x.shape!=(ni,) or not np.isfinite(x).all():raise ArithmeticError('no usable constrained density direction')
    err=float(np.max(A@x-bs))
    if err>2e-5:raise ArithmeticError(str([str(sol.status),err]))
    dc=x[:phys.NPHYS].reshape(phys.NT,phys.NB,3)*phys.SCALE.reshape(1,phys.NB,3)
    return dc,x[phys.ITARGET:phys.ITARGET+3]*phys.TARGET_SCALE,dict(solver=str(sol.status),rows=rows.n,
        max_linear_violation=err,predicted_density_slope=float(np.sum(dc*g)),slack=float(x[-1]))
class PhysicalScene:
    def __init__(self,parent,knots,c,sites,widths):
        self.parent=parent;self.line=CubicSpline(knots,c,axis=0);self.sites=sites;self.widths=widths
        self.center={}
    def six(self,h,x):
        h=float(h)
        if h not in self.center:self.center[h]=self.parent.six(h,self.sites)[:,0]
        w=self.parent.six(h,x)
        return world.composed_six(w,self.line(h),self.center[h],self.widths)

def registered(scene,hk,b):
    ci,mins,matrices=chart.fields(scene,65,33,17);qualified,attempts=chart.positive(ci)
    x=chart.grid(88,39);marks=chart.grid(16,4);knots=np.linspace(0,.7,len(ci))
    shift=CubicSpline(hk,b,axis=0)(knots)
    curves=[];winner=None;value=1e6
    from scipy.spatial.distance import pdist
    for n in (0,1,2,4,6,8):
        cc=(qualified*n+4)//8;lower=chart.integral_det(cc)
        if lower<=0:continue
        cf=cc/chart.Q;bb=-n*shift/8
        for translated in ([False,True] if n else [False]):
            ab=bb if translated else np.zeros_like(bb)
            G=[];macro=[];err=0.
            for h in np.linspace(0,.7,41):
                q=chart.blend(cf,h);d=chart.blend(ab,h)
                w,e=chart.resix(scene,h,q,x+d,False);t=w[:,1:3];G.append(t@t.swapaxes(-1,-2));err=max(err,e)
                if h in (0.,.7):
                    wm,_=chart.resix(scene,h,q,marks+d,False);macro.append(pdist(wm[:,0]))
            g=np.asarray(G);m=float(np.max(abs(macro[1]-macro[0]))/2)
            log=chart.two_time(g);curves.append(dict(eighths=n,translated=translated,det_lower=lower,
                macro=m,registered_two_time_log=log,pointwise_mean=chart.relative(g,g.mean(0)),inverse_err=err))
            if m>2.86 and log<value:
                value=log;winner=cc.copy(),ab.copy(),n,translated
    if winner is None:raise ArithmeticError('no searched registration retained the two-mark guide')
    cc,d,k,which=winner
    fees,baseline=chart.audit(scene,cc/chart.Q,[d],113,47,81)
    hs=np.linspace(0,.7,57);y=chart.grid(96,32);actual=[]
    for h in hs:
        w,_=chart.resix(scene,h,chart.blend(cc/chart.Q,h),y+chart.blend(d,h))
        actual.append(w.reshape(96,32,6,3))
    return curves,dict(eighths=k,translated=which,held81=fees[0],held81_raw=baseline),cc,d,np.array(actual)

def main():
    book=phys.read('repaired-whole-torus-after-strict-localized-world-fields.npz')
    base=phys.read('whole-torus-coupled-period-pressure-and-rolling-update.npz')
    field=phys.read('whole-period-matched-torus-after-physical-margin-restoration.npz')
    assert np.array_equal(base['controls'],field['current_parent'])
    c=field['controls'].copy();hk=field['time_knots'].copy();sites=field['sites'];widths=field['widths']
    target=field['target'].copy();scene=chart.Current(book,base)
    hs_train=hk[::2];hs_val=hk;hs_phy=np.linspace(0,.7,65)
    train=[act.Station(scene,float(h),59,29,sites,widths) for h in hs_train]
    fit=[act.Station(scene,float(h),89,43,sites,widths) for h in hk]
    geoms=[phys.Geom(scene,float(h),96,38,sites,widths) for h in hk]
    held=[phys.Geom(scene,float(h),176,48,sites,widths) for h in hs_phy]
    origin=phys.audit(held,hs_phy,hk,c,sites);geo=origin
    tol=origin['registered_peak_log']+.0008
    b=np.zeros((len(hk),2));shiftbase=b.copy()
    rng=np.random.default_rng(6092114)
    # Check the complete world and translation chains at physical phases
    # whose own harmonic coordinates and measured areas change.
    js=np.array([0,6,16,26,32]);mini=[act.Station(scene,hk[j],39,21,sites,widths) for j in js]
    tiny=Measures(mini,hk[js],c,hk);d=rng.standard_normal(c.shape)*.015
    db=rng.standard_normal(b.shape)*.02
    rd,g,gb=derivative(mini,tiny,hk[js],hk,b,7,24)
    ds=float(np.sum(g*d)+np.sum(gb*db));fd=[]
    for s in (.004,.001,.00025):
        jplus=Measures(mini,hk[js],c+s*d,hk).price(hk,b+s*db,7,24)['value']
        jminus=Measures(mini,hk[js],c-s*d,hk).price(hk,b-s*db,7,24)['value']
        fd.append([s,(jplus-jminus)/(2*s),abs((jplus-jminus)/(2*s)-ds)])
    if fd[-1][-1]>3e-7:raise ArithmeticError(str(['positive-density adjoint discrepancy',ds,fd]))
    print('VERIFIED',ds,fd,flush=True)
    start=Measures(fit,hs_val,c,hk)
    b=start.translate(hk,b,12,40)
    original=[start.price(hk,b,n,l) for n,l in ((6,24),(12,40),(20,48))]
    st0=original[1];log=[];cs=[c.copy()];bs=[b.copy()];ts=[target.copy()]
    for it in range(4):
        measured=Measures(train,hs_train,c,hk)
        lab,gg,gt=derivative(train,measured,hs_train,hk,b,12,40)
        h=geo['worst_phase'];w=CubicSpline(hk,np.eye(len(hk)),axis=0)(h)
        extra=[(phys.Geom(scene,h,176,54,sites,widths,.27),w)]
        dc,dt,qp=direction(geoms,extra,fit,c,target,geo,tol,gg)
        attempts=[];accepted=False
        for a in (1.,.55,.3,.14,.06,.025,.01):
            target1=target+a*dt
            cand=np.stack([phys.project(st,cf+a*v,target1) for st,cf,v in zip(fit,c,dc)])
            slope=phys.ambient_rate(hk,cand,widths)
            if slope>.5:continue
            fine=Measures(fit,hs_val,cand,hk)
            sb=fine.translate(hk,b,12,40)
            ff=fine.price(hk,sb,12,40)
            if ff['value']>=st0['value']-2e-8:
                attempts.append([a,'density',ff['value']]);continue
            ge=phys.audit(held,hs_phy,hk,cand,sites)
            attempts.append([a,ff,ge,slope])
            if (ge['registered_peak_log']>tol or ge['min_gap']<min(.001,origin['min_gap']-.00002) or
                    ge['material']<=.3*ge['D0']+.07 or ge['DE']<=ge['D0']+.6):continue
            c=cand;target=target1;b=sb;geo=ge;st0=ff;cs.append(c.copy());bs.append(b.copy());ts.append(target.copy())
            accepted=True;break
        log.append(dict(iteration=it,qp=qp,attempts=attempts,accepted=accepted))
        print('DENSITY',it,accepted,st0,geo,flush=True)
        if not accepted:break
    val=[act.Station(scene,h,115,55,sites,widths) for h in hs_phy]
    last=Measures(val,hs_phy,c,hk);full=[last.price(hk,b,n,l) for n,l in ((6,24),(12,40),(20,48),(28,64))]
    unshifted=[last.price(hk,shiftbase,n,l) for n,l in ((6,24),(12,40),(20,48),(28,64))]
    inv=phys.invcheck(scene,hs_phy,hk,c,sites,widths,target)
    y=PhysicalScene(scene,hk,c,sites,widths);trials,best,ci,sh,six=registered(y,hk,b)
    np.savez_compressed('physical-and-registered-torus-after-constrained-full-density-pressure.npz',
        six=six,phase=np.linspace(0,.7,57),controls=c,time_knots=hk,sites=sites,widths=widths,
        parent_world=base['controls'],target=target,shift_knots=b,exact_chart_integer=ci,chart_unit=chart.Q,
        chart_translations=sh,control_history=cs,translation_history=bs,target_history=ts)
    stats=dict(fd=fd,fd_analytic=ds,area_period_held=inv,start_geo=origin,final_geo=geo,
        initial_three_bandwidths=original,held_four_bandwidths=full,held_four_at_zero_shift=unshifted,
        accepted_steps=len(cs)-1,registration_trials=trials,held_chosen_registration=best)
    with open('whole-density-pressure-with-the-period-tangent-and-moving-geometry.json','w') as fp:
        json.dump(dict(summary=stats,details=log),fp)
    print('RESULT '+json.dumps({k:v for k,v in stats.items() if k not in ('registration_trials','held_four_at_zero_shift')},separators=(',',':')))
if __name__=='__main__':main()

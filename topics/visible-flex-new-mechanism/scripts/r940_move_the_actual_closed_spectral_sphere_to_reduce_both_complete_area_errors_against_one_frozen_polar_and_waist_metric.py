"""Measure one target on both complete disks and move the actual upper and lower shells together."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from joined_material import member
from spectral_graph_driver import rows_for, chunked
from curved_material_quadratic import stiffness, solve
from complete_soft_height import missing_fields
from curved_green_stress import independent_adjoint
from frozen_registered_metric import LockedDensity, samples, report, green_load
from tilted_height_world import ROT, pack
from ray_graph_world import Functions, A, spectrum, geodesic, ray_six, ray_tangents, physical

def waist_cut(y):
    width=.62
    t=np.clip((np.abs(y)-1.080)/width,0.,1.)
    m=t**3*(10+t*(-15+6*t))
    d=30*t**2*(1-t)**2*np.sign(y)/width
    dd=60*t*(1-t)*(1-2*t)/width**2
    return m,d,dd

def partial_pole_mask(x):
    # Preserve the actual central polar neighbourhood as well as the entire registered waist.
    m,dm,d2m=waist_cut(x[:,1])
    den=.037**2-.005**2
    t=np.clip((x[:,0]**2+x[:,2]**2-.005**2)/den,0,1)
    b=t**3*(10+t*(-15+6*t));bp=30*t*t*(1-t)**2;bb=60*t*(1-t)*(1-2*t)
    qr=2*x/den;qr[:,1]=0
    gb=bp[:,None]*qr
    hb=bb[:,None,None]*qr[:,:,None]*qr[:,None,:]
    hb[:,0,0]+=2*bp/den;hb[:,2,2]+=2*bp/den
    g=m[:,None]*gb;g[:,1]+=dm*b
    h=m[:,None,None]*hb;h[:,1,:]+=dm[:,None]*gb;h[:,:,1]+=dm[:,None]*gb
    h[:,1,1]+=d2m*b
    return m*b,g,h

class ScalarFields:
    def __init__(self,span):
        self.span=np.asarray(span)
        self.bank=(Functions(span,4),Functions(span,2,partial_pole_mask))
        self.n=sum(b.n for b in self.bank)

    def jets(self,x,c,order=2):
        split=self.bank[0].n
        a=self.bank[0].jets(x,c[:split],order)
        b=self.bank[1].jets(x,c[split:],order)
        return tuple(u+v for u,v in zip(a,b))


def update_level(level,fun,c):
    X,D=level['X'],level['D']
    dx=ray_tangents(X,D,fun,c)
    f=fun.jets(X,c,1)[0]
    x=X*np.exp(f[:,None]*A)
    area=np.linalg.norm(np.cross(dx[:,0],dx[:,1]),axis=1)
    if not np.all(np.isfinite(area)) or np.min(area)<=0:
        raise ArithmeticError('actual material rank change')
    tensor=area[:,None,None]*np.linalg.inv(dx@dx.transpose(0,2,1))
    return dict(level,X=x,D=dx,area=area,A=tensor)


def evaluate(level,radial,fun,c,retain=False):
    lv=update_level(level,fun,c)
    rows,n,waist,tail=rows_for(lv,lv['area'],lv['A'])
    if retain:
        u,p=missing_fields(rows,n,waist,tail,level['green'],level['test'])
        ladj,legacy=independent_adjoint(rows,n,waist,u,p)
        lv.update(green=u,test=p,adjoint=ladj,J=legacy)
    else:
        K=stiffness(rows,n);source=np.zeros(n);source[tail]=2*np.pi
        u=level['green']+solve(K,source-K@level['green'],waist)
    table=samples(rows,u)
    if not retain:return report(table,radial)[0]
    rec,eta,work,err=green_load(rows,n,waist,u,table,radial,lv['D'],lv['X'])
    lv.update(radial_adjoints=eta,radial_work=work)
    rec.update(adjoint_equation=err,legacy_energy=legacy)
    return lv,rec


def collect(lv,fun,work):
    gradient=np.zeros((2,fun.n))
    for b in range(0,len(work),10000):
        s=slice(b,b+10000)
        for j,e in enumerate(np.eye(fun.n)):
            f,df=fun.jets(lv['X'][s],e,1)
            gradient[:,j]+=np.sum(work[s,:,0]*f[:,None],axis=0)+np.einsum('npi,ni->p',work[s,:,1:],df)
    return gradient


def save_report(out,f,rec):
    (out/f).write_text(json.dumps(rec,indent=2,default=lambda x:x.tolist() if isinstance(x,np.ndarray) else float(x)))


def constrain(P,M,d,fun,gradient,device,models,radial,out):
    z=spectrum(P,d);low=np.min(z,axis=0)
    if min(low)<=0:raise ArithmeticError(('parent geometry changed',low))
    baseline=np.array([r['I'] for r in models]).ravel()
    powers=np.tile([2.,6.],2)
    relative=gradient/(baseline*powers)[:,None]
    active=set()
    for setno,kind in np.unique(M[:,:2],axis=0):
        ids=np.flatnonzero((M[:,0]==setno)&(M[:,1]==kind))
        for k in range(6):
            if z[ids,k].min()<.6:
                active.update((int(i),k) for i in ids[np.argsort(z[ids,k])[:5]])
    trial_history=[]
    for bound in (.0015,.005,.0004,.00012):
        for exchange in range(7):
            rows=np.asarray(sorted(active),int)
            ids=np.unique(rows[:,0]);ri=np.searchsorted(ids,rows[:,0]);ci=rows[:,1]
            g0=z[rows[:,0],ci];site=P[ids]
            dg=np.zeros((len(g0),fun.n+1))
            for j,e in enumerate(np.eye(fun.n)):
                h=1e-7
                dg[:,j]=(physical(site,fun,e*h,d)[ri,ci]-physical(site,fun,-e*h,d)[ri,ci])/(2*h)
            hg=2e-6
            dg[:,-1]=(spectrum(site,d+hg)[ri,ci]-spectrum(site,d-hg)[ri,ci])/(2*hg)
            margin=np.minimum(g0*.22,1.0e-5)
            bounds=[(-bound,bound)]*fun.bank[0].n+[(-bound*.05,bound*.05)]*fun.bank[1].n
            design=np.vstack((np.c_[-dg,np.zeros(len(rows))],np.c_[relative,np.zeros(4),-np.ones(4)]))
            rhs=np.r_[g0-margin,np.zeros(4)]
            opt=linprog(np.r_[np.zeros(fun.n+1),1.],A_ub=design,b_ub=rhs,
                        bounds=bounds+[(-.018,.018),(-1.,1.)],method='highs')
            if not opt.success:
                print('FROZEN_COMPLETE_GREEN_STRESS_LP',len(active),opt.message,flush=True);break
            step=opt.x[:fun.n];dd=float(opt.x[-2]);slope=relative@step
            if max(slope)>=-1.e-9:break
            add=set()
            for alpha in (1.,.5,.25,.125,.0625,.03125,.015625):
                u=step*alpha;newd=d+dd*alpha
                zz=chunked(P,lambda b:physical(b,fun,u,newd),8000)
                mi=zz.min(0);feet=np.argmin(zz,axis=0)
                rec=dict(bound=bound,exchange=exchange,alpha=alpha,d=newd,margins=mi.tolist(),
                         feet=M[feet].tolist(),relative_linear_Lp=(alpha*slope).tolist())
                if alpha==1 and min(mi)<3e-6:
                    for k in range(6):
                        add.update((int(i),k) for i in np.argsort(zz[:,k])[:10] if zz[i,k]<4e-6)
                if min(mi)>2e-6:
                    actual=[evaluate(lv,radial,fun,u) for lv in device]
                    vals=np.array([v['I'] for v in actual]).ravel()
                    rec['all_density_prices']=actual
                    if np.all(vals<baseline*(1-1e-8)):
                        pnew=chunked(P,lambda b:pack(ray_six(geodesic(b),fun,u)),12000)
                        np.savez_compressed(out/'accepted-closed-spectral-sphere-after-the-frozen-radial-density-step.npz',
                                            P=pnew,M=M,d=newd,span=fun.span,coeff=u,degree=[4,2],ray_matrix=A,
                                            core_world_radius=.005,core_end=.037,waist=1.08,base_waist=1.081,
                                            full_margins=mi,old_prices=baseline,new_prices=vals)
                        for j,lv in enumerate(device):
                            w,r=evaluate(lv,radial,fun,u,True)
                            w.update(frozen_prices=np.array(r['I']))
                            np.savez_compressed(out/f'accepted-whole-sphere-registered-Green-pair-and-frozen-radial-loads-{j}.npz',**w)
                            rec['all_density_prices'][j]=r
                        trial_history.append(rec)
                        save_report(out,'actual-frozen-metric-all-physical-trials.json',trial_history)
                        print('ACCEPTED_TRUE_CLOSED_SPHERE_FOUR_FROZEN_ALL_AREA_DENSITY_PRICES',json.dumps(rec),flush=True)
                        return True
                trial_history.append(rec);save_report(out,'actual-frozen-metric-all-physical-trials.json',trial_history)
            count=len(active);active.update(add)
            if count==len(active):break
    print('FULL_FROZEN_REGISTERED_METRIC_TRIALS_WITHOUT_AN_ACCEPTED_PHYSICAL_STEP',len(trial_history),flush=True)
    return False


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    arc=root/str(cfg['actual_polar_archive'])
    with np.load(member(arc,cfg['parent_member'])) as z:
        P,M,d,pe=z['P'],z['M'],float(z['d']),float(z['pe'])
    span=1.02*np.maximum(np.max(abs(P[:,:3]@ROT),axis=0),.2);fun=ScalarFields(span)
    L,turn,klo=6.20,.12,1/300
    Pexact=2*(np.pi-L*klo-turn*(1+klo)+L+2*turn)
    sigma=2*np.pi/Pexact
    device=[];tables=[];moduli=[];checks=[]
    for j in range(2):
        with np.load(member(arc,f'true-polar-core-whole-Green-and-current-Cartesian-tangents-{j}.npz')) as z:
            lv={k:z[k] for k in z.files}
        rows,n,waist,tail=rows_for(lv,lv['area'],lv['A'])
        table=samples(rows,lv['green']);u=table[0];w=table[2]
        mat=lv['registered'];theta=mat[:,2];h=mat[:,3];isel=(mat[:,1]==7)&(h>3)&(h<6.)
        r=.07*np.exp(-h[isel])*np.hypot(np.cos(theta[isel]),pe*np.sin(theta[isel]))
        moduli.append(float(np.exp(np.average(u[isel]+np.log(r),weights=w[isel]))))
        wall=mat[:,1]==0
        checks.append(float(np.max(abs(np.linalg.norm(lv['D'][wall,0],axis=1)*sigma-1))))
        device.append(lv);tables.append(table)
    radial=LockedDensity(sigma,1.08,moduli[-1],.006)
    cond=radial.fit_once(tables)
    radial.save(out/'one-frozen-smooth-radial-material-metric-common-to-all-levels-and-steps.npz')
    pre=dict(exact_nominal_period=Pexact,sigma=sigma,pole_estimates=moduli,waist_speed_diagnostics=checks,
             design_condition=float(cond),hard_green_bounds=[radial.left,radial.right],degree=(4,2),sphere_stations=len(P),
             radial_coefficients=radial.coeff.tolist(),physical_span=span.tolist())
    print('ONE_LOCKED_DENSITY_FULL_REGISTERED_UPPER_AND_LOWER_SPHERE',json.dumps(pre),flush=True)
    if max(checks)>1e-5:raise ArithmeticError(('true circumference/material correspondence',checks))
    gradients=[];models=[]
    for j,(lv,table) in enumerate(zip(device,tables)):
        rows,n,waist,tail=rows_for(lv,lv['area'],lv['A'])
        rec,eta,work,err=green_load(rows,n,waist,lv['green'],table,radial,lv['D'],lv['X'])
        grad=collect(lv,fun,work);models.append(rec);gradients.extend(grad)
        rec.update(adjoint_equation=err,worst_material=lv['registered'][rec['worst_index']].tolist(),legacy_J=float(lv['J']))
        np.savez_compressed(out/f'parent-complete-radial-Green-stress-and-adjoint-{j}.npz',gradient=grad,work=work,
                            adjoints=eta,price=rec['I'],span=span,registered=lv['registered'])
        print('TRUE_FIXED_RADIAL_REGISTERED_SPHERE_PARENT_STRESS',j,json.dumps(rec),flush=True)
    grad=np.array(gradients)
    v=grad[0]/np.linalg.norm(grad[0]);aud=[]
    for j,lv in enumerate(device):
        exact=grad[2*j:2*j+2]@v
        ed=[]
        for h in (3.e-5,8.e-6):
            a=evaluate(lv,radial,fun,h*v);b=evaluate(lv,radial,fun,-h*v)
            fd=(np.asarray(a['I'])-b['I'])/(2*h)
            ed.append(dict(h=h,FD=fd.tolist(),scaled_error=(abs(fd-exact)/np.maximum(abs(exact),1e-7)).tolist()))
        aud.append(dict(level=j,adjoint=exact.tolist(),centered=ed))
        print('INDEPENDENT_PHYSICAL_GREEN_SOLVES_CHECK_BOTH_REGISTERED_DENSITY_ADJOINTS',json.dumps(aud[-1]),flush=True)
    save_report(out,'complete-common-frozen-metric-and-independent-Green-stress-audit.json',dict(setup=pre,base=models,audit=aud))
    if any(max(a['centered'][-1]['scaled_error'])>3e-3 for a in aud):
        raise ArithmeticError('independent finite difference of the complete shape load')
    constrain(P,M,d,fun,grad,device,models,radial,out)


if __name__=='__main__':main()

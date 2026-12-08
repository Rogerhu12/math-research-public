"""Resolve individual intrinsic Fourier obstructions with independent physical
controls at all phases, including the initial state and the common targets."""
import json,itertools
from pathlib import Path
import numpy as np
import scipy.sparse as sp
import clarabel
from scipy.interpolate import CubicSpline
import r940_continue_the_actual_period_corrected_torus_under_positive_full_density_pressure_and_certified_degree_one_material_charts as post
phys,chart,act,adj,reg,world=post.phys,post.chart,post.act,post.adj,post.reg,post.world
K=adj.modes(5);TAU=2*np.pi

class Fourier:
    def __init__(self,st,c):
        self.st=st
        self.p=adj.Periods(st.tensors(c));p=self.p
        self.z=np.exp(1j*np.einsum('...i,ki->...k',p.U,TAU*K))
        self.mu=p.density/p.density.sum()
        self.m=np.einsum('xy,xyk->k',self.mu,self.z)

    def one(self,f,grad):
        kind=f['kind'];idx=f['idx'];scale=f['scale'];lam=np.zeros(len(K),complex)
        if kind=='amplitude':
            j=idx[0];m=self.m[j]
            raw=np.sqrt(abs(m)**2+1e-8);lam[j]=np.conj(m)/raw
        else:
            a,b,c=idx;z=self.m;mu=1. if kind=='real_bispectrum' else -1j
            raw=np.real(mu*z[a]*z[b]*np.conj(z[c]))
            lam[a]+=mu*z[b]*np.conj(z[c]);lam[b]+=mu*z[a]*np.conj(z[c])
            lam[c]+=np.conj(mu*z[a]*z[b])
        value=float(raw/scale)
        if not grad:return value
        lam/=scale
        p=self.p;s=self.st
        v=np.real(self.z@lam);v-=np.sum(self.mu*v)
        rhs=-np.einsum('...k,ki->...i',np.imag(self.z*lam),TAU*K)*self.mu[...,None]
        shift=np.sum(rhs,axis=(0,1))
        gq=np.stack([adj.gradient(p.solve(rhs[:,:,i]),p.k,p.l) for i in range(2)],axis=-1)
        v0=gq@p.D.swapaxes(-1,-2);B=-(v0+v0.swapaxes(-1,-2))/2
        d=p.density*v/p.density.sum()+np.sum(B*p.C,axis=(-1,-2))
        stress=d[...,None,None]*p.inverse-2*p.density[...,None,None]*(p.inverse@B@p.inverse)
        load=(stress@p.T).reshape(-1,2,3)
        direction=np.einsum('pib,pij->bj',s.DP,load)
        if np.linalg.norm(shift)>2e-9:raise ArithmeticError('translation invariance of a feature failed')
        return value,direction.ravel()

def pick(m):
    n=len(K);amp=np.sqrt(abs(m)**2+1e-8);column=np.ptp(amp,axis=0)
    order=np.argsort(-column);chosen=[]
    for i in order:
        if min(abs(m[:,i]))<.003:continue
        chosen.append(dict(kind='amplitude',idx=[int(i)],scale=1.,modes=[K[i].tolist()]))
        if len(chosen)==3:break
    lookup={tuple(k):i for i,k in enumerate(K)};trip=[]
    for a,b in itertools.combinations_with_replacement(range(n),2):
        q=tuple(K[a]+K[b]);c=lookup.get(q)
        if c is None or min(np.min(abs(m[:,[a,b,c]]),axis=0))<.003:continue
        z=m[:,a]*m[:,b]*np.conj(m[:,c]);factor=max(.001,float(np.mean(abs(m[:,a]*m[:,b]))))
        score=max(np.ptp(z.real),np.ptp(z.imag))/factor
        trip.append((float(score),a,b,c,factor))
    if trip:
        best=max(trip);_,a,b,c,factor=best
        for t in ('real_bispectrum','imaginary_bispectrum'):
            chosen.append(dict(kind=t,idx=[int(a),int(b),int(c)],scale=float(factor),modes=K[[a,b,c]].tolist()))
    if len(chosen)<3:raise ArithmeticError('too few usable registered Fourier invariants')
    return chosen

def resize(n,old,extra):
    phys.NB=3+n;phys.BLOCK=3*phys.NB;phys.NPHYS=phys.NT*phys.BLOCK;phys.ITARGET=phys.NPHYS
    phys.IDIAM=phys.NPHYS+3;phys.ISLACK=phys.IDIAM+1;phys.NVAR=phys.ISLACK+1
    phys.SCALE=np.repeat(np.r_[np.full(3,.065),np.full(old,.026),np.full(extra,.016)],3)

def features(stations,c,hk,hs,selected,linear=False):
    spv=CubicSpline(hk,c,axis=0);q=[];j=[]
    for h,s in zip(hs,stations):
        v=Fourier(s,spv(h));r=[v.one(f,linear) for f in selected]
        if linear:q.append([z[0] for z in r]);j.append([z[1] for z in r])
        else:q.append(r)
    return np.asarray(q),np.asarray(j) if linear else None

def enrich(scene,hk,field,selected):
    grid=chart.grid(12,5)+[.027,.071];grid%=1
    sites=np.vstack((field['sites'],grid));wid=np.r_[field['widths'],np.tile([.85,1.10],30)]
    vals=np.asarray(field['controls']);n0=len(field['sites']);z=np.pad(vals,((0,0),(0,len(grid)),(0,0)))
    h=hk[::8];ft=[act.Station(scene,x,51,25,sites,wid) for x in h]
    q,j=features(ft,z,hk,h,selected,True)
    sf=np.maximum(np.ptp(q,axis=0),.002);J=j.reshape(len(h),len(selected),3+len(sites),3)/sf[None,:,None,None]
    # Remove the row-space strengths already covered by the original shape
    # responses. Whiten the measured feature moment sensitivities first.
    info=[]
    for g in J:
        b=g[:,:3+n0].reshape(len(selected),-1);K0=b@b.T+.04*np.eye(len(selected))
        L=np.linalg.cholesky(K0);info.append(np.linalg.solve(L,g[:,3+n0:].reshape(len(selected),-1)))
    comp=np.vstack(info).reshape(-1,len(grid),3)
    score=np.sqrt(np.sum(comp**2,axis=(0,2)));sel=[]
    for k in np.argsort(-score):
        close=(np.array(sel,dtype=int))
        if len(close):
            d=abs(grid[k]-grid[close]);d=np.minimum(d,1-d)
            if np.min((d[:,0]/.105)**2+(d[:,1]/.19)**2)<1:continue
        sel.append(int(k))
        if len(sel)==16:break
    return np.vstack((field['sites'],grid[sel])),np.r_[field['widths'],wid[n0+np.asarray(sel)]],sel

class Registered:
    def __init__(self,scene,h,n,m,sites,width,ci,d):
        self.n=n;self.m=m;self.width=width
        q=chart.blend(ci,h);b=chart.blend(d,h)
        self.W,_=chart.resix(scene,h,q,chart.grid(n,m)+b,True)
        self.centers=scene.six(h,sites)[:,0]

def spectra(stations,c,hk,hs):
    spv=CubicSpline(hk,c,axis=0);gg=[]
    for h,st in zip(hs,stations):
        _,d,*_=world.phys(st.W[:,0],st.centers,st.width)
        t=st.W[:,1:3];tt=t+np.einsum('pid,pbd->pib',t,d)@spv(h)
        g=tt@tt.swapaxes(-1,-2);gg.append(g[:,(0,0,1),(0,1,1)])
    return float(reg.pa.pair_extrema(np.array(gg))[0].max())

def direction(geom,gg,extra,fit,c,target,physical,logcap,q,jac,ref,scale,canon_cap,fullgrad):
    r=.1*physical['D0']+min(.00115,physical['min_gap']-.00015)
    obs=post.trial_rows(geom,extra,fit,c,target,physical['D0'],r,logcap)
    phys.add_spectrum(obs,gg,c,canon_cap)
    obs.add([2e-6],[(t,v) for t,v in enumerate(fullgrad)])
    ao=obs.matrix();r0=len(obs.rhs);f=len(ref);mode=phys.Rows()
    ib=[];iq=[];sg=[];n=0
    for h in range(len(c)):
        for k in range(f):
            for sign in (-1,1):
                mode.add([-sign*(q[h,k]-ref[k])/scale[k]],[(h,sign*jac[h,k]/scale[k])])
                ib.append(n);iq.append(k);sg.append(-sign);n+=1
    gamma=sp.coo_matrix((sg,(ib,iq)),shape=(n,f)).tocsr()
    top=sp.hstack((ao,sp.csr_matrix((r0,f+1))))
    bottom=sp.hstack((mode.matrix(),gamma,sp.csr_matrix(-np.ones((n,1)))))
    nv=phys.NVAR+f+1;box=sp.eye(nv,format='csr')
    A=sp.vstack((top,bottom,box,-box),format='csc')
    lim=np.r_[np.full(phys.NPHYS,.74),.8,.8,.8,.6,.0014,np.full(f,3.),2.]
    lower=lim.copy();lower[phys.ISLACK]=0.;lower[-1]=0.
    b=np.r_[obs.rhs,mode.rhs,lim,lower]
    d2=sp.diags([np.ones(31),-2*np.ones(31),np.ones(31)],[0,1,2],shape=(31,33),format='csr')
    P=sp.block_diag((sp.kron(sp.eye(33)*.00035+.002*(d2.T@d2),sp.eye(phys.BLOCK)),
        sp.diags(np.r_[np.full(3,.0009),.0006,.00001,np.full(f,.002),.00001])),format='csc')
    v=np.zeros(nv);v[-1]=1.;v[phys.ISLACK]=55.
    cfg=clarabel.DefaultSettings();cfg.verbose=False;cfg.max_iter=130
    sol=clarabel.DefaultSolver(sp.triu(P,format='csc'),v,A,b,[clarabel.NonnegativeConeT(len(b))],cfg).solve()
    x=np.asarray(sol.x);viol=float(np.max(A@x-b))
    if not np.isfinite(x).all() or viol>3e-5:raise ArithmeticError(str([str(sol.status),viol]))
    return x[:phys.NPHYS].reshape(33,phys.NB,3)*phys.SCALE.reshape(1,phys.NB,3),x[phys.ITARGET:phys.ITARGET+3]*phys.TARGET_SCALE,dict(rows=len(b),predicted_mode_radius=float(x[-1]),minimum_true_linear_slack=float(-viol),status=str(sol.status))
def main():
    book=phys.read('repaired-whole-torus-after-strict-localized-world-fields.npz')
    base=phys.read('whole-torus-coupled-period-pressure-and-rolling-update.npz')
    last=phys.read('physical-and-registered-torus-after-constrained-full-density-pressure.npz')
    assert np.array_equal(base['controls'],last['parent_world'])
    scene=chart.Current(book,base);hk=last['time_knots'];target=last['target'].copy()
    rawc=last['controls'];oldwidth=last['widths'];oldsites=last['sites']
    first=[act.Station(scene,h,59,27,oldsites,oldwidth) for h in hk[::2]]
    moment=np.array([Fourier(st,c).m for st,c in zip(first,rawc[::2])])
    selected=pick(moment)
    sites,widths,sel=enrich(scene,hk,last,selected)
    resize(len(sites),len(oldsites),len(sel))
    c=np.pad(rawc,((0,0),(0,len(sel)),(0,0)))
    raw=phys.Geom
    ci=last['exact_chart_integer']/int(last['chart_unit']);cs=last['chart_translations']
    fj=[act.Station(scene,h,55,27,sites,widths) for h in hk]
    fit=[act.Station(scene,h,89,43,sites,widths) for h in hk]
    ge=[raw(scene,h,96,36,sites,widths) for h in hk]
    canon=[Registered(scene,h,72,28,sites,widths,ci,cs) for h in hk]
    hh=np.linspace(0,.7,65);held=[raw(scene,h,168,48,sites,widths) for h in hh]
    fixed=[Registered(scene,h,84,41,sites,widths,ci,cs) for h in hh]
    train0,_=features(fj,c,hk,hk,selected)
    rr,dd=features(fit,c,hk,hk,selected)
    span=np.maximum(np.ptp(rr,axis=0)/2,.0005)
    reference=(rr.max(axis=0)+rr.min(axis=0))/2
    def err(q):return np.ptp(q,axis=0)/(2*span)
    old=phys.audit(held,hh,hk,c,sites);cur=old;logs=[];qs=err(rr)
    shift=last['shift_knots'].copy();mf=post.Measures(fit,hk,c,hk)
    density0=mf.price(hk,shift,12,40);density_now=density0
    canon0=spectra(fixed,c,hk,hh);canon_now=canon0
    fd=[];rng=np.random.default_rng(71259)
    for k in (5,24):
        d=rng.normal(size=c[k].shape);d*=.04/np.linalg.norm(d,axis=1).max()
        ox=Fourier(fj[k],c[k]);ex=np.array([ox.one(f,True)[1]@d.ravel() for f in selected])
        vals=[]
        for a in (.002,.0006,.0002):
            up=Fourier(fj[k],c[k]+a*d);dn=Fourier(fj[k],c[k]-a*d)
            dif=np.array([(up.one(f,False)-dn.one(f,False))/(2*a) for f in selected])
            vals.append([a,float(np.max(abs(dif-ex)))])
        if vals[-1][-1]>3e-7:raise ArithmeticError(str(['mode derivative',vals]))
        fd.append(vals)
    print('SELECTED',selected,fd,flush=True)
    history=[c.copy()];targets=[target.copy()]
    for it in range(5):
        q,j=features(fj,c,hk,hk,selected,True)
        low=post.Measures(fj[::2],hk[::2],c,hk)
        _,fullgrad,_=post.derivative(fj[::2],low,hk[::2],hk,shift,12,40)
        ht=cur['worst_phase'];w=CubicSpline(hk,np.eye(33),axis=0)(ht)
        extra=[(raw(scene,ht,152,48,sites,widths,.29),w)]
        dv,dt,res=direction(ge,canon,extra,fit,c,target,cur,
            old['registered_peak_log']+.0012,q,j,reference,span,canon0+.0012,fullgrad)
        attempts=[];accepted=False
        for a in (1.,.58,.32,.17,.08,.035,.015):
            tg=target+a*dt;c1=np.stack([phys.project(s,cf+a*d,tg) for s,cf,d in zip(fit,c,dv)])
            L=phys.ambient_rate(hk,c1,widths)
            if L>.5:continue
            q1,_=features(fit,c1,hk,hk,selected);e=err(q1)
            if e.max()>=qs.max()-2e-4 or np.mean(e)>np.mean(qs)+.015:
                attempts.append([a,'features',e.tolist()]);continue
            mf=post.Measures(fit,hk,c1,hk);shift1=mf.translate(hk,shift,12,40)
            pressure=mf.price(hk,shift1,12,40)
            if pressure['value']>density0['value']+.00005 or pressure['peak_true_mesh_log_range']>density0['peak_true_mesh_log_range']+.0005:
                attempts.append([a,'full_density',pressure]);continue
            geo=phys.audit(held,hh,hk,c1,sites);registered=spectra(fixed,c1,hk,hh)
            attempts.append([a,e.tolist(),geo,registered,L])
            if (geo['registered_peak_log']>old['registered_peak_log']+.0012 or registered>canon0+.0012 or
                    geo['min_gap']<min(.00095,old['min_gap']-.00003) or
                    geo['material']<=.3*geo['D0']+.05 or geo['DE']<=geo['D0']+.45):continue
            c=c1;target=tg;qs=e;cur=geo;canon_now=registered;accepted=True
            shift=shift1;density_now=pressure
            history.append(c.copy());targets.append(tg.copy());reference=(q1.max(0)+q1.min(0))/2
            break
        logs.append(dict(linear=res,attempts=attempts,accepted=accepted))
        print('FEATURE STEP',it,accepted,qs.tolist(),flush=True)
        if not accepted:break
    finaltech=phys.invcheck(scene,hh,hk,c,sites,widths,target)
    audit=[act.Station(scene,h,109,53,sites,widths) for h in hh]
    mf=post.Measures(audit,hh,c,hk)
    all_density=[mf.price(hk,shift,k,l) for k,l in ((6,24),(12,40),(20,48),(28,64))]
    af,_=features(audit,c,hk,hh,selected)
    ab,_=features(audit,history[0],hk,hh,selected)
    full,phys_end=post.PhysicalScene(scene,hk,c,sites,widths),None
    ht=np.linspace(0,.7,57);xx=chart.grid(96,32);six=[]
    for h in ht:
        w,_=chart.resix(full,h,chart.blend(ci,h),xx+chart.blend(cs,h));six.append(w.reshape(96,32,6,3))
    # The inherited registered material labels are unchanged during this
    # search. Reprice their actual terminal distances on the output shape.
    from scipy.spatial.distance import pdist
    x=chart.grid(16,4);lengths=[]
    for h in (0.,.7):
        w,_=chart.resix(full,h,chart.blend(ci,h),x+chart.blend(cs,h),False);lengths.append(pdist(w[:,0]))
    witness=float(np.max(abs(lengths[1]-lengths[0]))/2)
    np.savez_compressed('enriched-world-torus-after-coupled-intrinsic-power-and-bispectrum-targets.npz',
        six=np.asarray(six),phase=ht,controls=c,sites=sites,widths=widths,target=target,
        time_knots=hk,shift_knots=shift,parent_world=base['controls'],control_history=np.asarray(history),reference_history=targets,
        exact_chart_integer=last['exact_chart_integer'],chart_unit=last['chart_unit'],chart_translations=cs,
        selected_features=np.array([json.dumps(f) for f in selected]),held_feature_trajectory=af)
    summary=dict(selected=selected,added_material_sites=sites[-len(sel):].tolist(),fd=fd,
        original_held65_spans=np.ptp(ab,axis=0).tolist(),final_held65_spans=np.ptp(af,axis=0).tolist(),
        initial_full_density=density0,final_full_density=density_now,held_full_density=all_density,
        initial_geometry=old,final_geometry=cur,initial_registered_log=canon0,final_registered_log=canon_now,
        final_64_mark_lower=witness,period_and_area=finaltech,accepted_steps=len(history)-1,slope=phys.ambient_rate(hk,c,widths))
    with open('simultaneous-translation-invariant-shape-response-and-actual-torus-steps.json','w') as fp:
        json.dump(dict(summary=summary,steps=logs),fp)
    print('RESULT '+json.dumps(summary,separators=(',',':')))
if __name__=='__main__':main()

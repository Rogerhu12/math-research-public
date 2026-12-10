"""Reduce one frozen induced metric on the actual returned physical torus by changing its Gauss map."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from flint import arb,ctx
from physical_conormal_world import axes,variations,world,check,focal
from affine_and_odd_support_on_the_true_fullstep import modes,endpoint_loss,terminal_radius
from actual_whole_ruled_torus_step import PhysicalParent,H_and_area
from actual_integrable_bent_cylinder_torus_step import points,unique_rows,period_record,distances,report,digest
from protect_tensor_peaks_and_move_actual_marked_periods import DEN,curve
from finite_cylindrical_world_cones import spectrum
from affine_conformal_rows import Periods


def support(n,N,md):
    d=md[:,0];a=md[:,1:].astype(float);a/=np.linalg.norm(a,axis=1)[:,None]
    z=n@a.T;w=a[None]-z[:,:,None]*n[:,None];dm=N@a.T
    b=z[:,:,None]**(d[None,:,None]-1)*a[None]/(d-1)[None,:,None]-z[:,:,None]**d[None,:,None]*n[:,None]/d[None,:,None]
    T=np.einsum('piu,pua->piau',dm*z[:,None,:]**(d[None,None,:]-2),w)-np.einsum('pia,pu->piau',N,z**d[None,:]/d)
    return b,T


class Parent:
    def __init__(self,p,expected=48508192714):
        self.B=PhysicalParent(p);self.B.index=None;self.ts=self.B.ts
        self.rec=json.loads((p/'odd_normal_supports_on_the_certified_torus_with_one_fixed_induced_metric_and_two_affine_curvature_windows.json').read_text())
        self.bank=np.load(p/'odd_normal_sphere_polynomial_coefficients_on_the_verified_full_step_torus.npz')
        if (self.B.bound['run']!=expected or self.rec['source_world']!=digest(self.B.K) or
                self.rec['source_world']!='eb7f7b728a8820b0d16ac7a28a8aa47087b05d47356af06d8b4ea6f0e2d7e600'):
            raise ArithmeticError('wrong affine/odd physical lineage')
        idx=self.rec['selected'];self.h=self.rec['gain'][idx];self.clock=self.bank['clock'];self.signed=self.rec['signed'][idx];self.image=self.rec['image'][idx]
        self.rad=terminal_radius(self.B)
        if self.h>=0:self.rad+=arb(self.rec['terminal_affine']).upper()+self.h*arb(self.rec['terminal_support']).upper()
        self.D=arb(self.rec['diameter_upper']).upper();self.r=float(np.nextafter(float((self.D/10).upper()),np.inf))
    def query(self,t,q):
        W=self.B.jets(t,q)
        if self.h>=0:
            a=self.bank['direction_vectors'];v=curve(self.bank['affine_ticks'],t,self.clock)
            W=W@(np.eye(3)+a.T@(v[:,None]*a))
        x=W[:,0];T=W[:,1:3];n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
        B=np.einsum('pia,pa->pi',W[:,3:],n)[:,[0,1,1,2]].reshape(-1,2,2)
        N=-B@np.linalg.solve(T@T.swapaxes(-1,-2),T)
        if self.h>0:
            b,d=support(n,N,self.bank['modes']);w=self.h*curve(self.bank['ticks'],t,self.clock)
            x=x+np.einsum('pma,m->pa',b,w);T=T+d@w
        return x,T,n,N


def columns(A,t,q,dirs,md):
    x,T,n,N=A.query(t,q);_,dt,dn=variations(x,T,n,N,dirs)
    _,dh=support(n,N,md)
    return T,N,np.concatenate((dt,dh),axis=-1),np.concatenate((dn,np.zeros_like(dh)),axis=-1)


def evaluate(A,t,q,dirs,md,c):
    x,T,n,N=A.query(t,q);m=len(dirs)
    if not np.any(c):return x,T,n,N
    x,T,n,N=world(x,T,n,N,dirs,c[:m])
    b,dt=support(n,N,md)
    return x+np.einsum('pma,m->pa',b,c[m:]),T+dt@c[m:],n,N


def solve(A,t,q,gq,hq,H,ref,dirs,md,capH):
    n=len(dirs)+len(md)
    if t==0:return np.zeros(n),[0,0,0]
    T,_,D,_=columns(A,t,q,dirs,md)
    err,L,_,V=spectrum(T,H);p,j=np.unravel_index(np.argsort(err.ravel())[-140:],err.shape)
    a=np.einsum('pi,pij->pj',V[p,:,j],L[p]);b=np.einsum('pi,pia->pa',a,T[p])
    G=2*(2*j-1)[:,None]*np.einsum('pi,piam,pa->pm',a,D[p],b)
    S,N,dT,dN=columns(A,t,gq,dirs,md);k,_,J=focal(S,N,dT,dN,155)
    ht,_,hd,_=columns(A,t,hq,dirs,md);hg=ref[1]
    P=Periods(ht.reshape(*hg,2,3));il=np.linalg.inv(np.linalg.cholesky(ref[0].H))
    ev,U=np.linalg.eigh(il@P.H@il.T);h=np.log(ev);u=(il.T@U).T
    _,_,jH=H_and_area(ht,hg,u,hd);jH=jH[:2]
    rows=np.vstack((np.column_stack((G,-np.ones(len(p)))),np.column_stack((A.r**2*J,np.zeros(len(k)))),
                    np.column_stack((np.vstack((jH,-jH)),np.zeros(4))),np.r_[np.ones(len(dirs)),np.zeros(len(md)+1)]))
    hb=min(capH,max(abs(h))*.995) if t==A.ts[328] else capH
    rhs=np.r_[-err[p,j],1.-.000002-A.r**2*k,hb-h,hb+h,.036 if t==1. else .49]
    lp=linprog(np.r_[np.zeros(n),1.],A_ub=rows,b_ub=rhs,
          bounds=[(0.,.16)]*len(dirs)+[(-.006,.006) if t==1. else (-.035,.035)]*len(md)+[(0.,max(.01,float(err.max()))+.015)],method='highs')
    return (lp.x[:-1] if lp.success else np.zeros(n)),[float(err.max()),float(lp.fun) if lp.success else None,float(max(abs(h)))]


def audit(A,t,q,dirs,md):
    x,T,n,N=A.query(t,q)
    fd=check(x,T,n,N,dirs)
    c=np.r_[.004*np.ones(len(dirs)),.002*np.cos(np.arange(len(md))*.913)]
    eps=2**-19
    z=evaluate(A,t,q,dirs,md,c)
    df=np.stack([(evaluate(A,t,(q+eps*v)%1,dirs,md,c)[0]-evaluate(A,t,(q-eps*v)%1,dirs,md,c)[0])/(2*eps) for v in np.eye(2)],axis=1)
    ng=np.stack([(evaluate(A,t,(q+eps*v)%1,dirs,md,c)[2]-evaluate(A,t,(q-eps*v)%1,dirs,md,c)[2])/(2*eps) for v in np.eye(2)],axis=1)
    errors=[float(np.max(abs(df-z[1]))/(1+np.max(abs(z[1])))),float(np.max(abs(ng-z[3]))/(1+np.max(abs(z[3]))))]
    if max(errors)>1e-5:raise ArithmeticError(('registered space derivative',errors))
    return fd+errors


def main():
    ctx.prec=176;o=Path('world');o.mkdir(exist_ok=True);A=Parent(Path('previous'))
    dirs=axes();md=modes()[::3];q=unique_rows(np.vstack((points((31,37),.311),A.B.qh[::9])))
    gq=unique_rows(np.vstack((points((47,53),.593),A.B.g['BG'].x[::3],[[.22961830252913165,.5311241889233471]])))
    accuracy=audit(A,.731,points((7,9),.419)[::3],dirs,md)
    hg=(31,35);hq=points(hg);R=Periods(A.query(0.,hq)[1].reshape(*hg,2,3));t0=A.query(0.,q)[1];H=t0@t0.swapaxes(-1,-2)
    clock=np.unique(np.r_[A.clock,A.ts[[140,328]]]);il=np.linalg.inv(np.linalg.cholesky(R.H));cap=0.
    for t in clock:
        G=Periods(A.query(t,hq)[1].reshape(*hg,2,3)).H
        cap=max(cap,float(np.abs(np.log(np.linalg.eigvalsh(il@G@il.T))).max()))
    bank=[];rows=[]
    for t in clock:
        c,s=solve(A,t,q,gq,hq,H,(R,hg),dirs,md,cap)
        bank.append(np.rint(c*DEN).astype(np.int64));rows.append(s)
    bank=np.asarray(bank)
    if np.any(bank[0]) or np.min(bank[:,:len(dirs)])<0 or np.max(bank[:,:len(dirs)].sum(axis=1))>=.51*DEN:
        raise ArithmeticError('positive homogeneous branch')
    np.savez_compressed(o/'actual_conormal_and_odd_world_torus_coefficients.npz',axes=dirs,odd_modes=md,clock=clock,ticks=bank,denominator=DEN)
    gains=[0.,1.,.5,.25,.125,.0625,.03125];capN=arb(int(bank[-1,:len(dirs)].sum()))/DEN;support_loss=endpoint_loss(bank[-1,len(dirs):],md)
    loss=[(h*capN/(1-h*capN)*A.rad+h*support_loss).upper() for h in gains]
    signed=[[str((arb(v).lower()-ell/A.D).lower()) for v in A.signed] for ell in loss]
    image=[str((arb(A.image).lower()-ell).lower()) for ell in loss]
    def compare(q,times,ids,geometry=False):
        t0=A.query(0.,q)[1];H=t0@t0.swapaxes(-1,-2)
        res=np.zeros((len(ids),3));sites=np.zeros((len(ids),3,3))
        for t in times:
            w=curve(bank,t,clock)
            for i,j in enumerate(ids):
                _,T,_,N=evaluate(A,t,q,dirs,md,gains[j]*w)
                vals=spectrum(T,H)[0];pick=np.argmax(vals,axis=0);new=vals[pick,np.arange(2)]
                if geometry:
                    k,p=focal(T,N,limit=1);pick=np.r_[pick,p];new=np.r_[new,A.r*np.sqrt(max(0.,k[0]))]
                for r0 in range(len(new)):
                    if new[r0]>res[i,r0]:res[i,r0]=new[r0];sites[i,r0]=[t,*q[pick[r0]]]
        return res,sites
    workt=np.unique(np.r_[A.ts[::5],clock,(np.arange(31)+.39)/31]);work,wa=compare(q,workt,list(range(len(gains))))
    ids=[0]+[i for i in range(1,len(gains)) if work[i,:2].max()<work[0,:2].max()-1e-8 and min(map(arb,signed[i]))>arb(3)/10 and arb(image[i])>0]
    hh=(43,49);xy=points(hh);ht=np.unique(np.r_[clock,A.ts[::3],(np.arange(29)+.697)/29])
    periods=[]
    for t in ht:
        w=curve(bank,t,clock)
        periods.append([Periods(evaluate(A,t,xy,dirs,md,gains[i]*w)[1].reshape(*hh,2,3)).H for i in ids])
    periods=np.asarray(periods);spans={}
    for j,i in enumerate(ids):
        Hs=periods[:,j];spans[i]=[float(distances(Hs,Hs[0]).max()),*period_record(Hs,ht,A.ts)]
    heldids=[0]+sorted([i for i in ids if i and spans[i][0]<=spans[0][0]+2e-7],key=lambda i:work[i,:2].max())[:2]
    qh=unique_rows(np.vstack((A.B.qh,gq,points((55,59),.743),wa.reshape(-1,3)[:,1:])))
    tt=np.unique(np.r_[A.ts,clock,(np.arange(67)+.509)/67,[.0004380943670345601]])
    held,where=compare(qh,tt,heldids,True)
    feasible=[i for i in range(1,len(heldids)) if held[i,:2].max()<held[0,:2].max()-1e-8 and held[i,2]<1.]
    selected=heldids[min(feasible,key=lambda i:held[i,:2].max())] if feasible else 0
    rec=dict(origin=A.B.bound,baseline_gain=A.h,target='the same first physical metric of the certified 332-slab torus',
         audit=accuracy,modes=[len(dirs),len(md)],diameter=str(A.D),integral_period=spans,terminal_loss=list(map(str,loss)),signed=signed,image=image,
         gain=gains,clock_fit=rows,work=work.tolist(),held_ids=heldids,held=held.tolist(),where=where.tolist(),time_material=[len(tt),len(qh)],selected=selected)
    report(o,'real_closed_conormal_changes_on_the_physical_torus_with_odd_support_and_a_single_fixed_initial_metric.json',rec)
    print('actual conormal response and held first metric verdict',selected,work.tolist(),spans,held.tolist(),signed,image,flush=True)

if __name__=='__main__':main()

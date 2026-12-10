"""Fit true periodic convex-gradient material maps on the restored affine and local world."""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from flint import ctx
from coordinate_convex_potential import Potential
from released_initial_and_moving_affine_torus import actual_parent
from actual_integrable_bent_cylinder_torus_step import points,unique_rows,report
from finite_cylindrical_world_cones import spectrum
from protect_tensor_peaks_and_move_actual_marked_periods import DEN
from true_scale_gram_windows import intervals,window_peak,directed_defect_witness


def clockweights(t,clock,ticks):
    i=int(np.clip(np.searchsorted(clock,t,side='right')-1,0,len(clock)-2))
    z=np.clip((t-clock[i])/(clock[i+1]-clock[i]),0.,1.)
    w=z**3*(10.+z*(-15.+6*z))
    return ((1-w)*ticks[i]+w*ticks[i+1])/DEN


def material(q,d):
    z=(q+d[:,:2])%1
    J=d[:,[2,3,3,4]].reshape(-1,2,2)+np.eye(2)[None]
    return z,J


def evaluate(B,t,q,d):
    z,J=material(q,d)
    Y=B.jets(t,z)
    return J@Y[:,1:3],Y,J


def gram(T):
    return T@T.swapaxes(-1,-2)


def eigenrows(B,t,q,H,b,c):
    T,Y,J=evaluate(B,t,q,b@c)
    e,L,_,V=spectrum(T,H)
    ii,jj=np.unravel_index(np.argsort(e.ravel())[-160:],e.shape)
    a=np.einsum('pi,pij->pj',V[ii,:,jj],L[ii])
    x=np.einsum('pi,pia->pa',a,T[ii])
    y=np.einsum('pia,pa->pi',Y[ii,1:3],x)
    p=np.einsum('pi,pij->pj',a,J[ii])
    Y2=Y[ii,3:][:,[0,1,1,2]].reshape(-1,2,2,3)
    d=np.einsum('pi,pija,pa->pj',p,Y2,x)
    f=np.column_stack((d[:,0],d[:,1],a[:,0]*y[:,0],a[:,0]*y[:,1]+a[:,1]*y[:,0],a[:,1]*y[:,1]))
    rows=2*(2*jj-1)[:,None]*np.einsum('pi,pik->pk',f,b[ii])
    return e[ii,jj],rows,ii,jj,a


def psdrows(bank,c):
    v=bank.hulls@c
    M=v[:,[0,1,1,2]].reshape(-1,2,2)+np.eye(2)[None]
    w,Q=np.linalg.eigh(M);ids=np.argsort(w[:,0])[:64]
    x=Q[ids,:,0]
    rays=np.column_stack((x[:,0]**2,2*x[:,0]*x[:,1],x[:,1]**2))
    return w[ids,0],np.einsum('ij,ijk->ik',rays,bank.hulls[ids])


def solve(B,t,q,H,b,bank,base,iterations):
    c=base.copy();stats=[]
    if t==0:return np.zeros_like(c,dtype=np.int64),stats
    for _ in range(iterations):
        err,G,ii,k,a=eigenrows(B,t,q,H,b,c);old=float(err.max())
        eigen,jac=psdrows(bank,c)
        n=len(c);step=.00085
        rows=np.vstack((np.column_stack((step*G,-np.ones(len(G)))),
                        np.column_stack((-step*jac,np.zeros(len(jac))))))
        cap=[(max(-1.,(-.025-z)/step),min(1.,(.025-z)/step)) for z in c]
        lp=linprog(np.r_[np.zeros(n),1.],A_ub=rows,b_ub=np.r_[-err,eigen-.074],
                   bounds=cap+[(0.,old+1e-8)],method='highs')
        if not lp.success:break
        delta=step*lp.x[:-1];active=err>=old-1e-7
        p=ii[active];v=a[active];s=2*k[active]-1
        def ray(gain):
            T=evaluate(B,t,q[p],b[p]@(c+gain*delta))[0]
            return s*(np.einsum('pi,pia->pa',v,T)**2).sum(axis=1)
        h=2**-13;actual=(ray(h)-ray(-h))/(2*h)
        predicted=G[active]@delta;fd=float(np.max(abs(actual-predicted)))
        if fd>2e-4*(1+max(abs(actual))):
            raise ArithmeticError(('actual convex chart derivative',t,fd))
        best=(old,c.copy(),0.,bank.floor(c),-1)
        for j in range(17):
            gain=2.**-j;new=np.rint((c+gain*delta)*DEN).astype(np.int64)
            proposed=new/DEN;floor=bank.floor(proposed)
            if floor<=.064:continue
            e=float(spectrum(evaluate(B,t,q,b@proposed)[0],H)[0].max())
            if e<best[0]:best=(e,proposed,gain,floor,j)
            if best[2] and j>best[-1]+2:break
        stats.append([old,lp.fun,fd,best[0],best[2],best[3],float(predicted.max()),float(actual.max())])
        if best[0]>=old-1e-9:break
        c=best[1]
    ticks=np.rint(c*DEN).astype(np.int64)
    if not bank.certificate(ticks):raise ArithmeticError('exact whole material map loses the positive lower bound')
    return ticks,stats


def prices(B,times,q,bank,clock,ticks,gains,robust=False):
    T0=B.jets(0.,q)[:,1:3];H=gram(T0)
    if robust:
        add0=B.added_tangents(0.,q)
        I0=intervals(T0-add0,add0,B.true_scales.ratio(0.))
    peak=np.zeros((len(gains),2));window=peak.copy();where=np.zeros((len(gains),2,3))
    b=bank.at(q)
    for t in times:
        if t==0:continue
        d=b@clockweights(t,clock,ticks)
        for i,gain in enumerate(gains):
            z,J=material(q,gain*d)
            T=J@B.jets(t,z)[:,1:3]
            e=spectrum(T,H)[0];ii=e.argmax(axis=0);v=e[ii,np.arange(2)]
            for k in (0,1):
                if v[k]>peak[i,k]:peak[i,k]=v[k];where[i,k]=[t,*q[ii[k]]]
            if robust:
                add=J@B.added_tangents(t,z)
                val=window_peak(I0,intervals(T-add,add,B.true_scales.ratio(t)))[0]
                window[i]=np.maximum(window[i],val.max(axis=0))
    return peak,where,window


def main():
    ctx.prec=180;out=Path('world');out.mkdir(exist_ok=True);p=Path('previous')
    expected=json.loads((p/'bound_complete_physical_parent.json').read_text())['run']
    if expected!=48509993186:raise ArithmeticError('this gradient chart is bound to the actual released terminal quarter and its affine/local successor')
    B,data,parent,_,_=actual_parent(p,expected)
    bank=Potential(B)
    old=np.asarray(parent['worst']).reshape(-1,3)
    q=unique_rows(np.vstack((old[:,1:],data['material_sites'][::5],points((43,51),.437),points((45,53),.791))))
    b=bank.at(q);H=gram(B.jets(0.,q)[:,1:3])
    clock=np.unique(np.r_[np.linspace(0.,1.,24),B.ts[[0,1,2,3,77,139,140,164,191,194,227,229,291,327,328,-1]],old[:,0]])
    zeros=np.zeros(b.shape[-1]);end,term=solve(B,1.,q,H,b,bank,zeros,8)
    print('convex-potential terminal physical derivatives',int(parent['chosen']),len(bank.pivots),term,flush=True)
    ticks=[];history=[];floors=[]
    for t in clock:
        row,steps=(end,term) if t==1. else solve(B,t,q,H,b,bank,zeros,5)
        ticks.append(row);history.append(steps);floors.append(bank.floor(row/DEN))
    ticks=np.asarray(ticks)
    if np.any(ticks[0]):raise ArithmeticError('changed the immutable true initial metric')
    np.savez_compressed(out/'globally_positive_hessian_periodic_material_maps_on_the_affine_local_torus.npz',
                        clock=clock,ticks=ticks,denominator=DEN,labels=bank.labels,pivots=bank.pivots)
    gains=[0.,1.,.5,.25,.125,.0625]
    wt=np.unique(np.r_[clock,B.ts[::5],(np.arange(47)+.573)/47])
    work,wa,_=prices(B,wt,q,bank,clock,ticks,gains)
    ids=[0]+sorted([j for j in range(1,len(gains)) if work[j].max()<work[0].max()-1e-8],key=lambda j:work[j].max())[:2]
    if len(ids)==1:
        peak=work[:1];at=wa[:1];window=None;tg=[]
    else:
        qq=unique_rows(np.vstack((q,data['material_sites'],points((59,67),.351),wa.reshape(-1,3)[:,1:])))
        tt=np.unique(np.r_[clock,B.ts,data['reference_times'],(np.arange(83)+.443)/83])
        peak,at,ww=prices(B,tt,qq,bank,clock,ticks,[gains[i] for i in ids],True)
        window=ww.tolist();tg=[len(tt),len(qq)]
    keep=[j for j in range(1,len(ids)) if peak[j].max()<peak[0].max()-1e-8]
    pick=ids[min(keep,key=lambda j:peak[j].max())] if keep else 0
    rec=dict(actual_parent=B.bound,actual_world_gain=parent['chosen'],held_ids=ids,gains=gains,selected=pick,
             fixed_metric='one unchanged induced initial metric of the restored physical world',
             true_diameter_cap=str(B.cap),physical_markers=B.endpoint,exact_positive_eigen_floor='1/16',
             labels=bank.labels,pivots=bank.pivots,control_eigenvalue_min=min(floors),all_time_knots=len(clock),
             work=work.tolist(),working_grid=[len(wt),len(q)],held=peak.tolist(),held_grid=tg,
             scalar_normalization_window=window,contacts=at.tolist(),terminal=term,history=history)
    report(out,'positive_gradient_material_maps_on_the_actual_affine_and_local_accepted_world_with_one_induced_metric.json',rec)
    print('full positive gradient chart physical metric verdict',pick,work.tolist(),peak.tolist(),window,min(floors),flush=True)

if __name__=='__main__':main()

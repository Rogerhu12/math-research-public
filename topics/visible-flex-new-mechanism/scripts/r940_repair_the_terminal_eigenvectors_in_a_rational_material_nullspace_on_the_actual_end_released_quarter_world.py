"""Change the material chart of the actual accepted quarter world while preserving its marked endpoints exactly."""
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from flint import ctx
from exact_witness_nullspace import Chart
from coupled_affine_and_local_physical_cones import restore
from correct_material_near_fixed_witnesses import contacts,transformed
from protect_tensor_peaks_and_move_actual_marked_periods import DEN,curve
from actual_integrable_bent_cylinder_torus_step import points,unique_rows,report
from finite_cylindrical_world_cones import spectrum
from joint_true_first_metric import gram
from true_scale_gram_windows import directed_defect_witness


def solve(B,t,q,H,b,bank,nstep):
    n=b.shape[-1];coef=np.zeros((n,2));logs=[]
    if t==0:return np.zeros_like(coef,dtype=np.int64),logs
    for _ in range(nstep):
        T,Y,J=transformed(B,t,q,b,coef);err,rows,p,k,a=contacts(T,Y,J,b,H)
        old=float(err.max());step=.0012;N=2*n
        lhs=np.vstack((np.column_stack((step*rows,-np.ones(len(rows)),np.zeros((len(rows),N)))),
                       np.column_stack((np.eye(N),np.zeros(N),-np.eye(N))),
                       np.column_stack((-np.eye(N),np.zeros(N),-np.eye(N)))))
        cap=[(max(-1.,(-.012-x)/step),min(1.,(.012-x)/step)) for x in coef.ravel()]
        lp=linprog(np.r_[np.zeros(N),1.,np.full(N,.00015/N)],A_ub=lhs,b_ub=np.r_[-err,np.zeros(2*N)],
                  bounds=cap+[(0.,old+1e-9)]+[(0.,1.)]*N,method='highs')
        if not lp.success:break
        delta=step*lp.x[:N].reshape(n,2);active=np.flatnonzero(err>=old-1e-7)
        physical=q[p[active]];v=a[active];sgn=(2*k[active]-1)
        def ray(alpha):
            W=transformed(B,t,physical,b[p[active]],coef+alpha*delta)[0]
            return sgn*np.sum(np.einsum('pi,pia->pa',v,W)**2,axis=1)
        h=2**-12;fd=(ray(h)-ray(-h))/(2*h);model=rows[active]@delta.ravel()
        audit=float(np.max(abs(fd-model)))
        if audit>3e-4:raise ArithmeticError(('true directional response on active spectral feet',t,audit,fd[:4],model[:4]))
        best=(old,coef,0.,0.,0)
        for j in range(17):
            gain=2.**(-j);raw=np.rint((coef+gain*delta)*DEN).astype(np.int64);lip=bank.lip(raw)
            if lip>=.72:continue
            c=raw/DEN;e=spectrum(transformed(B,t,q,b,c)[0],H)[0].max()
            if e<best[0]:best=(float(e),c,gain,lip,j)
            # Once a genuine improving step exists, smaller steps need not reprobe an arbitrarily flat tail.
            if best[2] and j>best[4]+2:break
        logs.append([old,float(lp.x[N]),float(max(model)),float(max(fd)),audit,best[0],best[2],best[3]])
        if best[0]>=old-2e-9:break
        coef=best[1]
    return np.rint(coef*DEN).astype(np.int64),logs


def price(B,q,times,bank,clock,ticks,ids):
    b=bank.at(q);H=gram(B.jets(0.,q)[:,1:3]);peak=np.zeros((len(ids),2));at=np.zeros((len(ids),2,3))
    for t in times:
        if t==0:continue
        w=curve(ticks,t,clock)
        for j,g in enumerate(ids):
            T=transformed(B,t,q,b,g*w)[0]
            e=spectrum(T,H)[0];p=np.argmax(e,axis=0);s=e[p,np.arange(2)]
            for k in (0,1):
                if s[k]>peak[j,k]:peak[j,k]=s[k];at[j,k]=[t,*q[p[k]]]
    return peak,at


def main():
    ctx.prec=170;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    B,saved,prev,_,_=restore(p)
    if (B.bound['run']!=48497379316 or prev['selected']!=3 or prev['gains'][3]!=.25 or
            abs(prev['fixed_initial_metric_peak'][3][1]-.9200976692314671)>2e-12):
        raise ArithmeticError('wrong terminal-release quarter state')
    bank=Chart(B);a=np.asarray(prev['active']).reshape(-1,3)
    q=unique_rows(np.vstack((a[:,1:],points((51,55),.431),saved['material_sites'][::4],points((43,49),.591))))
    b=bank.at(q);H=gram(B.jets(0.,q)[:,1:3]);end,terminal=solve(B,1.,q,H,b,bank,7)
    print('actual terminal eigenvector differentials and full-peak dyadic trials',terminal,flush=True)
    clock=np.unique(np.r_[np.linspace(0,1,25),B.ts[[0,1,2,3,23,77,139,140,144,164,168,191,192,193,194,195,291,327,328,-1]]])
    if not end.any():
        report(o,'global_witness_nullspace_and_full_terminal_derivative_on_the_actual_released_quarter.json',
               dict(origin=B.bound,unchanged=True,terminal=terminal,selected=0,rank=bank.rank,pivots=bank.piv))
        return
    ticks=[];session=[]
    for t in clock:
        v,row=(end,terminal) if t==1. else solve(B,t,q,H,b,bank,4)
        ticks.append(v);session.append(row)
    ticks=np.asarray(ticks);lip=max(bank.lip(v) for v in ticks)
    if lip>=.72 or ticks[0].any():raise ArithmeticError('positive complete chart')
    np.savez_compressed(o/'true_rational_witness_nullspace_chart_ticks_on_the_accepted_quarter_physical_torus.npz',
         times=clock,ticks=ticks,denominator=DEN,pivots=bank.piv,labels=bank.labels)
    gains=[0.,1.,.5,.25,.125,.0625];workt=np.unique(np.r_[clock,B.ts[::5],(np.arange(39)+.257)/39])
    work,wa=price(B,q,workt,bank,clock,ticks,gains)
    best=sorted([i for i in range(1,len(gains)) if work[i].max()<work[0].max()-1e-8],key=lambda i:work[i].max())[:2]
    ids=[0,*best]
    hq=unique_rows(np.vstack((q,saved['material_sites'],points((61,67),.371),wa.reshape(-1,3)[:,1:])))
    tt=np.unique(np.r_[saved['reference_times'],B.ts,clock,(np.arange(97)+.853)/97])
    if best:held,at=price(B,hq,tt,bank,clock,ticks,[gains[i] for i in ids])
    else:held,at=work[:1],wa[:1]
    proof=[]
    for j,i in enumerate(ids):
        w=[]
        for k,(t,x,y) in enumerate(at[j]):
            xy=np.array([[x,y]]);basis=bank.at(xy);c=gains[i]*curve(ticks,t,clock)
            moved=(xy+basis[:,0]@c)%1;J=np.eye(2)[None]+basis[:,1:3]@c
            y0=B.jets(0.,xy)[0,1:3];a0=B.added_tangents(0.,xy)[0]
            yt=(J@B.jets(t,moved)[:,1:3])[0];ad=(J@B.added_tangents(t,moved))[0]
            w.append(directed_defect_witness(y0-a0,a0,B.true_scales.ratio(0.),yt-ad,ad,B.true_scales.ratio(t),k))
        proof.append(w)
    ok=[j for j in range(1,len(ids)) if held[j].max()<held[0].max()-1e-8]
    selected=ids[min(ok,key=lambda j:held[j].max())] if ok else 0
    ans=dict(origin=B.bound,physical_state=3,selected=selected,rank=bank.rank,pivots=bank.piv,labels=bank.labels,maximum_chart_lip=lip,
        incoming_physical_signed=B.endpoint['signed'],incoming_physical_image=B.endpoint['image'],hodge_unchanged=prev['period_and_area']['3'],
        fixed_target='true initial metric of world 11',terminal=terminal,iteration=session,gains=gains,work=work.tolist(),held_grid=[len(tt),len(hq)] if best else [],
        held_ids=ids,held=held.tolist(),locations=at.tolist(),directed_normalization_lower_witnesses=proof)
    report(o,'global_witness_nullspace_and_full_terminal_derivative_on_the_actual_released_quarter.json',ans)
    print('complete broad rational-nullspace material verdict',selected,work.tolist(),held.tolist(),lip,proof,flush=True)

if __name__=='__main__':main()

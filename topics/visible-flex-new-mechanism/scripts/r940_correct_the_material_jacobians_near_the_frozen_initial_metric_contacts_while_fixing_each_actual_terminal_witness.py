"""Release the material neighborhoods of all terminal eigenvalue contacts on the actual first-metric torus."""
import json
from pathlib import Path
import numpy as np
from flint import arb,ctx
from scipy.optimize import linprog
from protect_tensor_peaks_and_move_actual_marked_periods import DEN,curve,install
from actual_integrable_bent_cylinder_torus_step import points,report,unique_rows
from finite_cylindrical_world_cones import spectrum
from fixed_true_witness_material_basis import FixedWitnessBasis
from joint_true_first_metric import gram


def transformed(B,t,q,base,coef):
    moved=(q+base[:,0]@coef)%1
    J=np.eye(2)[None]+base[:,1:3]@coef
    Y=B.jets(t,moved)
    return J@Y[:,1:3],Y,J


def contacts(T,Y,J,base,H):
    defect,L,U,V=spectrum(T,H)
    which=np.unique(np.r_[np.argsort(defect.ravel())[-600:],2*np.argsort(defect[:,0])[-100:]])
    p,k=np.unravel_index(which,defect.shape);v=V[p,:,k]
    a=np.einsum('ni,nij->nj',v,L[p]);z=np.einsum('ni,nij->nj',v,U[p])
    u=np.einsum('ni,nij->nj',a,J[p])
    S=Y[p][:,[3,4,4,5]].reshape(-1,2,2,3)
    dphi=np.einsum('ni,nij->nj',a,base[p,1:3])
    scale=2*(2*k-1)
    move=np.einsum('na,nka->nk',z,Y[p,1:3])
    bend=np.einsum('na,nj,njka->nk',z,u,S)
    rows=scale[:,None,None]*(dphi[:,:,None]*move[:,None,:]+base[p,0,:,None]*bend[:,None,:])
    return defect[p,k],rows.reshape(len(p),-1),p,k,a


def audit(B,bank,q):
    sample=q[:75];t=.755;b=bank.at(sample);H=gram(B.jets(0.,sample)[:,1:3])
    m=.0003*np.sin(np.arange(b.shape[-1]*2).reshape(-1,2)*.617)
    T,Y,J=transformed(B,t,sample,b,m)
    _,rows,p,k,a=contacts(T,Y,J,b,H)
    direction=np.cos(np.arange(m.size).reshape(m.shape)*.582);direction/=np.linalg.norm(direction)
    eps=2e-7
    def f(h):
        t1=transformed(B,t,sample[p],b[p],m+h*direction)[0]
        val=np.einsum('ni,nij->nj',a,t1)
        return (2*k-1)*np.sum(val*val,axis=1)
    e=float(np.max(abs((f(eps)-f(-eps))/(2*eps)-rows@direction.ravel())))
    if e>3e-5:raise ArithmeticError(('nonidentity anchored chart finite difference',e))
    return e


def fit(B,t,q,b,H,bank):
    d=b.shape[-1]*2
    coef=np.zeros((d//2,2));result=[]
    if t==0:return np.zeros_like(coef,dtype=np.int64),0.,result
    for _ in range(3):
        T,Y,J=transformed(B,t,q,b,coef)
        defects,rows,_,_,_=contacts(T,Y,J,b,H);parent=float(defects.max())
        step=.003
        A=np.vstack((np.column_stack((rows*step,-np.ones(len(rows)),np.zeros((len(rows),d)))),
                     np.column_stack((np.eye(d),np.zeros(d),-np.eye(d))),
                     np.column_stack((-np.eye(d),np.zeros(d),-np.eye(d)))))
        limits=[(max(-1.,(-.006-x)/step),min(1.,(.006-x)/step)) for x in coef.ravel()]
        lp=linprog(np.r_[np.zeros(d),1.,np.full(d,.0003/d)],A_ub=A,b_ub=np.r_[-defects,np.zeros(2*d)],
                   bounds=limits+[(0.,parent+1e-8)]+[(0.,1.)]*d,method='highs')
        if not lp.success:break
        increment=step*lp.x[:d].reshape(coef.shape);best=(parent,coef)
        for gain in (1.,.5,.25,.125):
            proposed,limit=bank.rounded(coef+gain*increment)
            c=proposed/DEN
            e=float(spectrum(transformed(B,t,q,b,c)[0],H)[0].max())
            if e<best[0]:best=(e,c)
        result.append([parent,float(lp.x[d]),best[0]])
        if best[0]>=parent-2e-8:break
        coef=best[1]
    ticks,lip=bank.rounded(coef)
    return ticks,float(lip),result


def measure(B,times,q,bank,clock,ticks,gains):
    b=bank.at(q);H=gram(B.jets(0.,q)[:,1:3])
    peak=np.zeros((len(gains),2));where=np.zeros((len(gains),2,3))
    for t in times:
        if t==0:continue  # The fixed first metric and the identity chart give exact unit eigenvalues.
        c=curve(ticks,t,clock)
        for i,h in enumerate(gains):
            T=transformed(B,t,q,b,h*c)[0]
            e=spectrum(T,H)[0]
            for k in (0,1):
                p=int(e[:,k].argmax())
                if e[p,k]>peak[i,k]:
                    peak[i,k]=e[p,k];where[i,k]=[t,*q[p]]
    return peak,where


def main():
    ctx.prec=170;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    B,parent,saved,broad,cache_error=install(p)
    record=json.loads((p/'whole_physical_and_true_material_step_toward_the_single_frozen_first_surface_metric.json').read_text())
    oldbank=np.load(p/'joint_normal_and_positive_material_chart_against_the_true_initial_gram.npz')
    if (B.bound['run']!=48488461370 or broad['physically_selected']!=11 or record['selected']!=0 or
            record['independent']!=[885,20206] or abs(record['peak'][0][1]-.9493881282033656)>1e-13):
        raise ArithmeticError('different first metric or accepted parent')
    bank=FixedWitnessBasis(B);rings=bank.rings()
    actual_sites=np.asarray(record['active']).reshape(-1,3)[:,1:]
    q=unique_rows(np.vstack((actual_sites,rings,points((45,49),.491),saved['material_sites'][::5])))
    b=bank.at(q);H=gram(B.jets(0.,q)[:,1:3])
    audit_error=audit(B,bank,np.vstack((rings[::max(1,len(rings)//50)],actual_sites,points((6,7),.219))))
    chart_clock=np.unique(np.r_[np.linspace(0,1,25),B.ts[[0,1,2,3,23,77,139,140,144,164,168,191,192,193,194,195,291,327,-1]]])
    integer=[];limits=[];local=[]
    for t in chart_clock:
        c,L,s=fit(B,t,q,b,H,bank);integer.append(c);limits.append(L);local.append(s)
    ticks=np.asarray(integer,np.int64)
    if ticks[0].any():raise ArithmeticError('first metric moved')
    np.savez_compressed(o/'positive_material_controls_preserving_exact_terminal_witnesses_and_the_embedded_first_metric.npz',
                        clock=chart_clock,ticks=ticks,denominator=DEN,labels=bank.labels)
    working_time=np.unique(np.r_[chart_clock,B.ts[::7],(np.arange(41)+.462)/41])
    gains=[0.,1.,.5,.25,.125]
    work,wa=measure(B,working_time,q,bank,chart_clock,ticks,gains)
    selected=[i for i in range(1,len(gains)) if work[i].max()<work[0].max()-1e-8]
    ids=sorted(selected,key=lambda i:work[i].max())[:2]
    formerly_q=unique_rows(np.vstack((points((41,47),.313),saved['material_sites'][::5])))
    oldsites=unique_rows(np.vstack((saved['material_sites'],formerly_q,points((57,67),.431))))
    oldtime=np.unique(np.r_[saved['reference_times'],oldbank['clock'],(np.arange(83)+.719)/83])
    if [len(oldtime),len(oldsites)]!=record['independent']:raise ArithmeticError('restored held grid')
    extraq=unique_rows(np.vstack((rings,actual_sites,points((41,47),.731))))
    extrat=np.unique(np.r_[B.ts,chart_clock,(np.arange(87)+.357)/87])
    extra,extra_at=measure(B,extrat,extraq,bank,chart_clock,ticks,[gains[i] for i in [0,*ids]])
    old=np.array(record['peak'][0]);baseline=np.maximum(old,extra[0])
    if ids:
        held,held_at=measure(B,oldtime,oldsites,bank,chart_clock,ticks,[gains[i] for i in ids])
        combined=np.maximum(held,extra[1:])
    else:
        held=np.zeros((0,2));held_at=np.zeros((0,2,3));combined=np.zeros((0,2))
    good=[k for k,x in enumerate(combined) if x.max()<baseline.max()-1e-8]
    chosen=ids[min(good,key=lambda k:combined[k].max())] if good else 0
    ans=dict(parent_run=48488461370,world=11,initial_metric='actual first induced matrix',protected_labels=bank.labels,
             global_derivative_upper=max(limits),knots=len(chart_clock),knot_data=local,differential_audit=audit_error,
             working=[len(working_time),len(q)],work=work.tolist(),working_active=wa.tolist(),gains=gains,
             incoming_held_grid=record['independent'],incoming_held_peaks=old.tolist(),new_ring_grid=[len(extrat),len(extraq)],
             comparison_sites='union of the two material-time samples',tested=ids,extra=extra.tolist(),extra_active=extra_at.tolist(),
             held=held.tolist(),held_active=held_at.tolist(),base=baseline.tolist(),combined=combined.tolist(),chosen=chosen,
             exact_area_periods_and_images='unchanged from world 11 by the degree-one material charts',cache_error=cache_error)
    report(o,'new_fixed_initial_metric_peaks_after_material_jacobian_motion_at_the_exact_preserved_witnesses.json',ans)
    print('freed material neighborhoods of the exact terminal witnesses',ans,flush=True)


if __name__=='__main__':main()

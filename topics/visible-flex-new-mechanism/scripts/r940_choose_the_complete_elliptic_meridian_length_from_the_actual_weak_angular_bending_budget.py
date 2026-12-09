"""Choose a whole realized radial metric after releasing meridian arclength."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from r940_search_complete_realized_references_with_a_delayed_curvature_return_and_the_actual_periodic_elliptic_initial_frame import (
    family, prove, continuation, exact_perimeter, certify_geometry, true_target
)

def bounded_reference(reference, factor, depth, coefficient, height_rows=None):
    data=dict(reference)
    data['velocity_coefficients']=reference['velocity_coefficients']*factor
    params=family(data, .6 if height_rows is not None else 0.)
    _,_,length,_=true_target(data,data['radius_controls'],exact_perimeter())
    length=float(length)
    left=length*params['left'];right=length*params['right']
    C,H=params['C'],params['H'];keep=left<2.
    # H is the second radius derivative in physical arclength; K=-H/C.
    cap=np.minimum(.75,.008+coefficient*np.maximum(left-depth,0.)**2)
    cap[right<=depth]=0.
    low=-.022-.010*np.minimum(left,2.)**2
    constraints=params['rows']+[-H[keep]-cap[keep,None]*C[keep],H[keep]+low[keep,None]*C[keep]]
    rhs=params['rhs']+[np.zeros(keep.sum()),np.zeros(keep.sum())]
    if height_rows is not None:
        hr,hb=height_rows(data,length,reference)
        constraints.extend(hr);rhs.extend(hb)
    n=params['n'];eq=np.eye(n)[params['eqfixed']]
    values=params['bs'](np.linspace(0.,1.,385));old=values@data['radius_controls']
    A=np.vstack((np.c_[np.vstack(constraints),np.zeros(sum(len(x) for x in constraints))],
                 np.c_[values,-np.ones(len(old))],np.c_[-values,-np.ones(len(old))]))
    fit=linprog(np.r_[np.zeros(n),1.],A_ub=A,b_ub=np.r_[np.concatenate(rhs),old,-old],
                A_eq=np.c_[eq,np.zeros(len(eq))],b_eq=params['eqv'],
                bounds=[(.275,7.)]*n+[(0,None)],method='highs')
    if not fit.success:return None,length,None
    data['radius_controls']=fit.x[:-1]
    return data,length,float(fit.fun)

def physical_frame(history,frames):
    n=frames.shape[1];modes=np.arange(n//2+1);iq=1j*modes.copy();iq[-1]=0.
    reports=[]
    for row,state in zip(history,frames):
        rad,K=row[1:3];k,tors=state[:,0],state[:,1];T=state[:,2:5]
        V=state[:,5:8];N=state[:,8:11];X=state[:,11:14]
        xf=np.fft.rfft(X,axis=0);vf=np.fft.rfft(V,axis=0)
        ft=np.fft.irfft(iq[:,None]*xf,n=n,axis=0)/rad
        ftt=np.fft.irfft(-(modes**2)[:,None]*xf,n=n,axis=0)/rad**2
        vtheta=np.fft.irfft(iq[:,None]*vf,n=n,axis=0)/rad
        vv=(K+tors*tors)[:,None]*N/k[:,None]
        normal=np.cross(ft,V);normal/=np.linalg.norm(normal,axis=1)[:,None]
        J=np.stack((ft,V),axis=1);G=J@J.swapaxes(1,2)
        B=np.einsum('nid,nd->ni',np.stack((ftt,vtheta,vtheta,vv),axis=1),normal).reshape(-1,2,2)
        L=np.linalg.inv(np.linalg.cholesky(G))
        curv=np.linalg.eigvalsh(L@B@L.swapaxes(1,2))
        reports.append([float(row[0]),float(np.max(abs(np.linalg.eigvalsh(G)-1))),
                        float(.938*np.max(abs(curv))),float(np.max(abs(ft-T))),
                        float(np.max(abs(np.sum(normal*N,axis=1)-1)))])
    r=np.array(reports)
    return dict(last=r[-1].tolist(),max_metric_error=float(r[:,1].max()),
                max_actual_principal_radius_product=float(r[:,2].max()),
                max_position_angular_derivative_error=float(r[:,3].max()))

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2])
    ref=dict(np.load(root/'complete-new-reference-selected-with-its-true-periodic-entrance.npz'))
    shoulder=np.load(sys.argv[3]);out=Path(sys.argv[4]);out.mkdir(exist_ok=True,parents=True)
    for n in (256,512):
        old=np.load(root/('new-cauchy-development-%d.npz'%n))
        print('PHYSICAL_FIFTH_SAVED_POSITIONS',n,json.dumps(physical_frame(old['checkpoints'],old['periodic_states'])),flush=True)
    results=[];feasible=[]
    for fac,dep,rise in cfg['length_and_entrance']:
        data,length,change=bounded_reference(ref,fac,dep,rise)
        row=dict(factor=fac,negative_depth=dep,rise_coefficient=rise,length=length,admissible=data is not None)
        if data is not None:
            shot,hh,st,_=continuation(shoulder,data,128)
            actual=physical_frame(hh,st)
            row.update(change=change,physical_depth=length*shot['reached_free_coordinate'],angular_128=shot,physical_128=actual)
            # Rank only the part backed by an actual position-based two-jet check.
            first_stop=0.
            for x,y in zip(hh,st):
                ck=physical_frame(np.array([x]),np.array([y]))
                if ck['max_actual_principal_radius_product']>1.025 or ck['max_metric_error']>.0001:break
                first_stop=x[0]
            row['consecutive_resolved_meridional_distance']=length*first_stop
            feasible.append((length*first_stop,data,row))
        print('ACTUAL_COMPLETE_LENGTH_WITH_NONROUND_RETURN',json.dumps(row),flush=True)
        results.append(row)
    feasible.sort(key=lambda item:-item[0])
    for rank,(_,data,row) in enumerate(feasible[:2]):
        row['whole_profile_proof']=prove(data,exact_perimeter())
        file=out/('complete-new-physical-length-reference-%d.npz'%rank);np.savez_compressed(file,**data)
        sys.argv=[sys.argv[0],str(file),str(out/('whole-round-geometry-%d.json'%rank))];certify_geometry()
        for n in (256,512):
            shot,hist,state,angle=continuation(shoulder,data,n)
            row['angular_'+str(n)]=shot;row['positions_'+str(n)]=physical_frame(hist,state)
            np.savez_compressed(out/('actual-new-length-frame-%d-%d.npz'%(rank,n)),checkpoints=hist,periodic_states=state,material_angle=angle)
        print('ACTUAL_FREE_LENGTH_COMPLETE_REFERENCE',json.dumps(row),flush=True)
    (out/'realized-length-and-nonround-return.json').write_text(json.dumps(results,indent=2))
if __name__=='__main__':main()

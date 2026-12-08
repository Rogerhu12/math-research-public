"""Use the reconnected physical meshes and the weak normalized-gradient Riesz response in one shape-and-diameter step."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
import complete_geometry_proposal as old
from all_soft_release import H, direction, envelope, prices
from joined_material import member
from normalized_gradient_pressure import weak_transnormal


def set_diameter(d):
    old.DIAMETER=d
    old.RADIUS=d/10


def augmented_rows(z,N,ids):
    mat,res=old.geometry_rows(z,N,ids)
    n=N[ids]
    dr=np.r_[np.full(4*len(n),.1/old.RADIUS**2),
             .1*(n*n)@old.RAY,-np.ones(len(n))]
    return np.column_stack((mat,dr)),res


def proposal(rows,slack,works,d):
    p=old.WIDTH
    fields=rows[:,:p]
    n=len(rows)
    A=np.vstack((np.column_stack((fields,-fields,rows[:,p],np.zeros(n))),
                 np.column_stack((works,-works,np.zeros(len(works)),-np.ones(len(works)))),
                 np.r_[8+old.WAVENUMBER,8+old.WAVENUMBER,0.,0.][None,:]))
    b=np.r_[.85*np.maximum(slack,0),np.zeros(len(works)),.32]
    sol=linprog(np.r_[np.zeros(2*p+1),1.],A,b,
            bounds=[(0.,None)]*(2*p)+[(max(-.045,9.25-d),min(.045,9.40-d)),(None,None)],method='highs')
    if not sol.success:raise ArithmeticError(('constrained six-price proposal',sol.message))
    return sol.x[:p]-sol.x[p:2*p],float(sol.x[-2]),float(sol.x[-1])


def make_weak(state,gradient):
    s=state['s'];n=len(s);height=2*np.pi*H/((s[1]-s[0])*n)
    val,psi,G,report=weak_transnormal(state['W6'][:,0],state['F'],state['u'],n,height,gradient)
    return val,psi,G,report


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    states=[];previous=[];history=[];d=9.34
    with np.load(member(root,'last-global-linear-proposal.npz')) as z:
        previous=[np.asarray(z[k],dtype=int) for k in ('geometry_active0','geometry_active1')]
    for j in range(2):
        with np.load(member(root,f'reconnected-three-step-registered-whole-physical-annulus-{j}.npz')) as a:
            fields=['V','F','W6','s','L','strip_shape','side_shape','cap_shape','T','I','u','G','GI','levels','left','right']
            z={k:a[k] for k in fields}
        for k in ('L','T','I'):z[k]=float(z[k])
        if np.max(abs(z['V']-z['W6'][:,0]))>3e-12:raise ArithmeticError('physical registration changed')
        states.append(z)
    for step in range(cfg['new_steps']):
        set_diameter(d)
        works=[];normals=[];active=[]
        for j,z in enumerate(states):
            N,K,part,m=old.evaluate_geometry(z,z['W6'])
            if m.min() < -2e-9:raise ArithmeticError(('base lost geometry',d,m.min(axis=0)))
            sel=np.union1d(old.selected_stations(z,part,m),previous[j]).astype(int)
            if 'GI' not in z:
                _,z['GI']=old.objective_rows(z)
            if 'GX' not in z:
                z['J'],z['psi'],z['GX'],report=make_weak(z,True)
                print('NORMALIZED_TANGENT_FIELD_GLOBAL_RIESZ_ADJOINT',step,j,json.dumps(report),flush=True)
            if z['J']<=1e-18:raise ArithmeticError('weak pressure normalization is unresolved')
            ww=prices(z['V'],z['L'],[z['G']/z['T'],z['GI']/z['I'],z['GX']/z['J']])
            works.extend(ww);normals.append(N);active.append(sel)
            old.save(out,f'last-three-registered-physical-world-loads-{j}',G=z['G'],GI=z['GI'],GX=z['GX'],
                     T=z['T'],I=z['I'],J=z['J'],psi=z['psi'],works=ww,stage=step)
            print('ACTUAL_RECONNECTED_SHAPE_ALL_THREE_REFERENCES',step,j,d,z['T'],z['I'],z['J'],m.min(axis=0).tolist(),flush=True)
        works=np.asarray(works);accepted=False
        for attempt in range(4):
            set_diameter(d)
            rows=[];budgets=[]
            for z,N,sel in zip(states,normals,active):
                mat,rhs=augmented_rows(z,N,sel);rows.append(mat);budgets.append(rhs)
            c,dd,slope=proposal(np.vstack(rows),np.concatenate(budgets),works,d)
            del rows,mat
            if slope>=-1e-9:
                history.append(dict(base=step,attempt=attempt,stop='no resolved common descent in this finite working space',slope=slope))
                break
            D=[direction(z['W6'],z['L'],c) for z in states]
            for z,f in zip(states,D):
                n=len(z['s'])
                if max(np.max(abs(f[:n])),np.max(abs(f[-n:])))>3e-9:raise ArithmeticError('retained ring jets changed')
            if step==0 and attempt==0:
                # Independent directional audit on the actual coarser mesh; these are new physical states.
                h=1e-4;z=states[0];vals=[]
                for sign in (-1.,1.):
                    W=z['W6']+sign*h*D[0];temp=dict(z,**old.new_objectives(z,W))
                    val,_,_,_=make_weak(temp,False);vals.append(val)
                numerical=(vals[1]-vals[0])/(2*h)
                analytic=float(np.sum(z['GX']*D[0][:,0]))
                print('NEW_TRUE_PHYSICAL_WEAK_PRESSURE_CENTERED_DIFFERENCE',numerical,analytic,abs(analytic-numerical),flush=True)
                if abs(analytic-numerical)>3e-6*max(1.,abs(analytic)):
                    raise ArithmeticError(('weak physical adjoint audit',numerical,analytic))
            old.save(out,f'world-proposal-step-{step:02d}-attempt-{attempt:02d}',
                     coefficients=c,diameter_change=dd,base_diameter=d,all_normalized_works=works@c,
                     geometry_active0=active[0],geometry_active1=active[1])
            print('NEW_SIX_GLOBAL_PRICES_PROPOSAL',step,attempt,dd,(works@c).tolist(),flush=True)
            added=False
            for alpha in (1.,.75,.5,.32,.2,.12,.066,.033,.015,.007):
                trial_d=d+alpha*dd;set_diameter(trial_d)
                test=[z['W6']+alpha*W for z,W in zip(states,D)];margin=[]
                for j,(z,W) in enumerate(zip(states,test)):
                    _,_,_,m=old.evaluate_geometry(z,W);margin.append(m.min(axis=0).tolist())
                    for k in range(3):
                        ids=np.flatnonzero(m[:,k]<-2e-10)
                        if len(ids):
                            pool=ids[np.argsort(m[ids,k])[:26]]
                            new=np.setdiff1d(pool,active[j])
                            if len(new):
                                active[j]=np.union1d(active[j],new)
                                added=True
                entry=dict(step=step,attempt=attempt,d=trial_d,alpha=alpha,geometry=margin)
                history.append(entry)
                if min(map(min,margin))< -2e-10:
                    if added and attempt<2:break
                    continue
                shapes=[old.new_objectives(z,W) for z,W in zip(states,test)]
                for z,sh in zip(states,shapes):
                    temp=dict(z);temp.update(sh)
                    sh['J'],sh['psi'],sh['GX'],_=make_weak(temp,True)
                entry['prices']=[[float(sh[k]) for k in ('T','I','J')] for sh in shapes]
                if not all(all(sh[k]<z[k] for k in ('T','I','J')) for sh,z in zip(shapes,states)):
                    print('NEW_FINITE_GEOMETRY_RECONNECTED_PRICES_FAIL_DESCENT',json.dumps(entry),flush=True)
                    continue
                entry['accepted']=True
                old.save(out,f'accepted-smooth-ambient-coefficients-step-{step+1:02d}',
                         c=alpha*c,d0=d,d1=trial_d,source_basis=old.MODES)
                for j,(z,sh) in enumerate(zip(states,shapes)):
                    z.pop('GI',None);z.update(sh)
                    old.save(out,f'last-actual-reconnected-six-pressure-global-shape-{j}',**z,
                             diameter_epigraph=trial_d,reach_parameter=trial_d/10,accepted=step+1)
                previous=[i.copy() for i in active];d=trial_d
                print('NEW_ACTUAL_ACCEPTED_FREE_PHYSICAL_SHAPE',json.dumps(entry),flush=True)
                accepted=True;break
            (out/'all-actual-weak-pressure-trials.json').write_text(json.dumps(history,indent=2))
            if accepted or not added:break
        if not accepted:break
    (out/'all-actual-weak-pressure-trials.json').write_text(json.dumps(history,indent=2))


if __name__=='__main__':
    main()

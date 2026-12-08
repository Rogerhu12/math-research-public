"""Continue both closed prices on one frozen physical sphere with persistent contacts and independent material points."""
import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

from complete_frozen_world import read
from six_world_pressures import set_diameter
from open_orbit_green import OrbitFields
from two_closed_physical_prices import choose,geometry
from whole_round_green import closed_test
import complete_geometry_proposal as old


def tree_usage():
    try:
        names='topics/visible-flex-new-mechanism'
        sha=subprocess.check_output(['git','rev-parse','HEAD:'+names],text=True,timeout=8).strip()
        p=subprocess.run(['gh','api','repos/'+os.environ['GITHUB_REPOSITORY']+'/git/trees/'+sha+'?recursive=1'],
                         capture_output=True,text=True,timeout=30)
        if p.returncode:
            print('TOPIC_TREE_TOTAL_UNAVAILABLE',p.returncode,flush=True)
            return
        tree=json.loads(p.stdout)
        if tree['truncated']:
            print('TOPIC_TREE_TOTAL_UNAVAILABLE','truncated',flush=True)
            return
        sizes=[x['size'] for x in tree['tree'] if x['type']=='blob']
        print('CURRENT_TOPIC_TREE_BYTES',sha,len(sizes),sum(sizes),flush=True)
    except (ValueError,KeyError,subprocess.SubprocessError,OSError) as e:
        print('TOPIC_TREE_TOTAL_UNAVAILABLE',type(e).__name__,flush=True)


def proposal(A,b,work,radii,d,trust):
    n=len(radii)
    constraints=np.vstack((np.column_stack((A[:,:n],-A[:,:n],A[:,-1],np.zeros(len(A)))),
                           np.column_stack((work,-work,np.zeros(2),-np.ones(2))),
                           np.r_[1+1/radii,1+1/radii,0.,0.]))
    rhs=np.r_[b,0.,0.,trust]
    bounds=[(0.,.09*min(1.,r*r/.55**2)) for r in radii]*2
    bounds.extend([(max(9.-d,-.055),min(9.58-d,.055)),(None,0.)])
    res=linprog(np.r_[np.zeros(2*n+1),1.],A_ub=constraints,b_ub=rhs,bounds=bounds,method='highs')
    if not res.success:
        return None,None,None,res.message
    c=res.x[:n]-res.x[n:2*n];dd=float(res.x[-2])
    return c,dd,float(res.fun),res.message


def cluster(z,ids,score,want=30,separate=.08):
    if not len(ids):return np.empty(0,dtype=int)
    X=abs(z['W6'][ids,0])
    selected=[]
    for i in np.argsort(score):
        if not selected or np.min(np.linalg.norm(X[selected]-X[i],axis=1))>separate:
            selected.append(int(i))
        if len(selected)>=want:break
    return np.asarray(ids,dtype=int)[selected]


def add_contact_columns(bank,extra):
    centers=list(bank.centers);radii=list(bank.radii);axes=list(bank.components)
    for x,n in extra:
        x=np.abs(x)
        for axis in np.argsort(-abs(n))[:2]:
            if x[axis]<.012:continue
            for r in (.38,.85):
                if any(r==rr and axis==k and np.linalg.norm(x-p)<.20*r for p,rr,k in zip(centers,radii,axes)):
                    continue
                centers.append(x);radii.append(r);axes.append(axis)
    return OrbitFields(np.array(centers),np.array(radii),np.array(axes))


def save_state(out,j,z,cost,load):
    keys=('V','W6','F','s','L','strip_shape','side_shape','cap_shape','T','I','u')
    data={k:z[k] for k in keys if k in z}
    np.savez_compressed(out/f'single-frozen-sphere-most-recent-closed-state-{j}.npz',
                        **data,d=z['d'],J=cost,world_load=load)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    tree_usage()
    d=9.267050948742597;n0=16155184615
    z0=read(root,n0,'single-frozen-fourteenth-carrier-material-coordinates-and-physical-jets-0.npz')
    z1=read(root,n0,'single-frozen-fourteenth-carrier-material-coordinates-and-physical-jets-1.npz')
    old1=read(root,16154652494,'last-real-closed-pressure-material-load-1.npz',['J','physical_vertices','G','soft_physical_F'])
    gap=float(np.max(abs(z1['V']-old1['physical_vertices'])))
    if gap>1.05e-13 or not np.array_equal(z1['F'],old1['soft_physical_F']):
        raise ArithmeticError(('retained fine-adjoint material registration',gap))
    print('FINE_PARENT_REGISTRATION_MAX_WORLD_GAP',gap,flush=True)
    costs=[float(z0.pop('full_J')),float(old1['J'])];loads=[z0.pop('full_load'),old1['G']]
    del old1
    other=read(root,n0,'independently-shifted-fourteenth-single-model-world-two-jets.npz')
    s=other['strip_s'];n=len(s);nstrip=len(other['strip_y']);nside=len(other['side_t']);npole=len(other['polar_x'])
    audit=dict(W6=other['W6'],s=s,L=float(z1['L']),strip_shape=(nstrip,n,6,3),side_shape=(nside,n,6,3),
               cap_shape=(npole,6,3),V=other['W6'][:,0]);del other
    states=[z0,z1,audit];mem=[np.empty(0,dtype=int) for z in states];hist=[]
    history=out/'single-model-persistent-contact-steps.json'
    for step in range(cfg['steps']):
        set_diameter(d);norm=[];active=[];extra=[];base_report=[]
        for j,z in enumerate(states):
            N,K,part,m=old.evaluate_geometry(z,z['W6'])
            base_report.append(m.min(axis=0).tolist())
            if m.min()<-2e-9:raise ArithmeticError(('parent geometry',j,base_report[-1]))
            norm.append(N);active.append(np.union1d(old.selected_stations(z,part,m),mem[j]))
            ids=np.argsort(m[:,0])[:min(1200,len(m))]
            selected=cluster(z,ids,m[ids,0],8,.18)
            extra.extend((z['V'][i],N[i]) for i in selected)
        full=OrbitFields.cover(z0,cfg['centers'])
        w=np.array([full.work(z,[p/q])[0] for z,p,q in zip(states[:2],loads,costs)])
        pick=choose(full,w,cfg['pressure_columns'])
        bank=add_contact_columns(full.subset(pick),extra)
        work=np.array([bank.work(z,[p/q])[0] for z,p,q in zip(states[:2],loads,costs)])
        print('THREE_COMPLETE_PARENT_SCREENS',step,base_report,'columns',len(bank.radii),'persistent',[len(a) for a in mem],flush=True)
        added_caps=[];cap_rhs=[];accepted=False
        for it in range(cfg['exchanges']):
            set_diameter(d)
            rows=[geometry(z,N,idx,bank,d) for z,N,idx in zip(states,norm,active)]
            A=np.vstack([a for a,b in rows]+added_caps);b=np.r_[np.concatenate([.98*np.maximum(0.,b) for a,b in rows]),np.concatenate(cap_rhs) if cap_rhs else []]
            c,dd,cost,status=proposal(A,b,work,bank.radii,d,cfg['trust'])
            hist.append(dict(step=step,rebuild=it,linear_upper=cost,model_status=status,station_count=[len(a) for a in active]))
            history.write_text(json.dumps(hist,indent=2))
            if c is None or cost>=-1e-9:break
            D=[bank.move(z['W6'],float(z['L']),c) for z in states];new_contacts=False
            for alpha in (1.,.67,.46,.30,.20,.13,.086,.057,.038,.025,.017,.011,.0073,.0048,.0032,.0021,.0013,.0008):
                de=d+alpha*dd;set_diameter(de);margins=[]
                tests=[z['W6']+alpha*v for z,v in zip(states,D)]
                bad_info=[]
                for j,(z,ww) in enumerate(zip(states,tests)):
                    if j<2:
                        n=len(z['s'])
                        if max(np.max(abs(ww[:n]-z['W6'][:n])),np.max(abs(ww[-n:]-z['W6'][-n:])))>3e-9:
                            raise ArithmeticError('moving a true hard interface')
                    NN,K,part,mm=old.evaluate_geometry(z,ww);margins.append(mm.min(axis=0).tolist())
                    sel=[]
                    for k in range(3):
                        ids=np.flatnonzero(mm[:,k]<-2e-10)
                        if len(ids):sel.extend(cluster(z,ids,mm[ids,k],18,.055))
                    if sel:bad_info.append((j,np.unique(sel),NN))
                entry=dict(step=step,rebuild=it,alpha=alpha,d=de,margins=margins);hist.append(entry)
                if bad_info:
                    for j,ids,NN in bad_info:
                        z=states[j]
                        mem[j]=np.union1d(mem[j],ids);active[j]=np.union1d(active[j],ids)
                        if it+1<cfg['exchanges'] and alpha>=.13:
                            trial=dict(z,W6=tests[j])
                            M,bb=geometry(trial,NN,ids,bank,de,base=z)
                            bad=bb< -2e-10
                            if bad.any():
                                # First derivative at the actual rejected shape, not the parent derivative.
                                # The plane is a search constraint; only nonlinear geometry is used to accept.
                                right=bb[bad]+M[bad]@np.r_[alpha*c,alpha*dd]
                                added_caps.append(M[bad]);cap_rhs.append(np.maximum(0.,right))
                                new_contacts=True
                    if new_contacts and alpha>=.13:break
                    continue
                newcost=[];newloads=[];evaluate=[];reports=[]
                for j,(z,ww) in enumerate(zip(states[:2],tests[:2])):
                    nv=old.new_objectives(z,ww)
                    J,phi,G,rep=closed_test(dict(z,**nv),cfg['rows'][j],8.,cfg['aliases'][j],True)
                    evaluate.append(nv);newcost.append(float(J));newloads.append(G);reports.append(rep)
                entry['closed_prices']=newcost;entry['old_prices']=list(costs)
                print('THREE_SCREENED_TRUE_SOFT_WORLD_STEP',json.dumps(entry),flush=True)
                if max(u/v-1 for u,v in zip(newcost,costs))>=-1e-10:continue
                d=de;costs=newcost;loads=newloads;entry['accepted']=True;accepted=True
                for j,z in enumerate(states):
                    z.update(W6=tests[j],V=tests[j][:,0],d=d)
                    if j<2:z.update(evaluate[j]);save_state(out,j,z,costs[j],loads[j])
                nonzero=abs(c)>0
                np.savez_compressed(out/f'accepted-single-model-three-screen-step-{step+1:02d}.npz',
                                    c=alpha*c[nonzero],radii=bank.radii[nonzero],components=bank.components[nonzero],
                                    centers=bank.centers[nonzero],d=d)
                np.savez_compressed(out/'last-shifted-physical-guard-and-contact-stations.npz',W6=tests[2],
                                    **{f'contact_{k}':x for k,x in enumerate(mem)})
                print('ACCEPTED_ONE_FROZEN_CARRIER_FULL_STEP',step+1,d,costs,entry['margins'],flush=True)
                break
            history.write_text(json.dumps(hist,indent=2))
            if accepted or not new_contacts:break
        if not accepted:break


if __name__=='__main__':
    main()

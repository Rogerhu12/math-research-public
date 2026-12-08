"""Take actual open-world steps for the complete, registered, closed-sphere weak radial metric test."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from joined_material import member
from six_world_pressures import set_diameter,make_weak
from open_orbit_green import OrbitFields,geometry_rows
from whole_round_green import closed_test
import complete_geometry_proposal as old


def choose(bank,w,count):
    importance=np.abs(w)*np.minimum(1.,(bank.radii/.65)**1.5)
    importance/=np.maximum(importance.max(axis=1,keepdims=True),1e-12)
    score=importance.min(axis=0)+.25*importance.sum(axis=0)
    chosen=[]
    def add(j):
        for k in chosen:
            if bank.components[k]==bank.components[j] and bank.radii[k]==bank.radii[j] and np.linalg.norm(bank.centers[k]-bank.centers[j])<.2*bank.radii[j]:return False
        chosen.append(int(j));return True
    for label in (0,1):
        lim=min(count,len(chosen)+9)
        for j in np.argsort(-importance[label]):
            add(j)
            if len(chosen)>=lim:break
    polar=np.flatnonzero((bank.radii<.5)&(np.hypot(bank.centers[:,0],bank.centers[:,2])<.50))
    lim=min(count,len(chosen)+4)
    for j in polar[np.argsort(-score[polar])]:
        add(j)
        if len(chosen)>=lim:break
    for j in np.argsort(-score):
        if len(chosen)>=count:break
        add(j)
    return np.sort(chosen)


class FrozenColumns:
    def __init__(self,bank,base,L):
        self.components=bank.components
        self.jets=bank.fields(base,L)
    def fields(self,W,L):
        if len(W)!=len(self.jets):raise ValueError('wrong shape at the trial')
        return self.jets


def geometry(z,N,ids,bank,d,base=None):
    test=bank if base is None else FrozenColumns(bank,base['W6'][ids],float(z['L']))
    A,b=geometry_rows(z,N,ids,test,d/10,d,old.RAY,old.SUPPORT_FLOOR)
    nn=N[ids];dr=np.r_[np.full(4*len(nn),.1/(d/10)**2),.1*(nn*nn)@old.RAY,-np.ones(len(nn))]
    return np.column_stack((A,dr)),b


def propose(A,b,W,bank,d):
    n=len(bank.radii)
    # x=[positive,negative,absolute diameter shift,common relative first-order cost].
    M=np.vstack((np.column_stack((A[:,:n],-A[:,:n],A[:,-1],np.zeros(len(A)))),
                 np.column_stack((W,-W,np.zeros(2),-np.ones(2))),
                 np.r_[1+1/bank.radii,1+1/bank.radii,0.,0.][None,:]))
    right=np.r_[b,np.zeros(2),.54]
    bounds=[(0.,.055*min(1.,r*r/.45**2)) for r in bank.radii]*2+[(max(-.045,9.0-d),min(.045,9.40-d)),(None,None)]
    sol=linprog(np.r_[np.zeros(2*n+1),1.],A_ub=M,b_ub=right,bounds=bounds,method='highs')
    if not sol.success:return None,None,dict(status=str(sol.message))
    c=sol.x[:n]-sol.x[n:2*n];eta=float(sol.x[-1])
    return c,float(sol.x[-2]),dict(status=str(sol.message),firstorder=eta,all_work=(W@c).tolist())


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    d=float(cfg['parent_diameter']);states=[];costs=[];loads=[];history=[]
    for j in range(2):
        with np.load(member(root,cfg['physical_member'].format(grid=j))) as a:
            if abs(float(a['diameter_epigraph'])-d)>2e-12:raise ArithmeticError('wrong physical parent')
            fields=('V','F','W6','s','L','strip_shape','side_shape','cap_shape','T','I','u','G','levels','left','right','J','psi','GX')
            z={k:a[k] for k in fields}
        with np.load(member(root,cfg['load_member'].format(grid=j))) as f:
            if not np.array_equal(z['V'],f['physical_vertices']) or not np.array_equal(z['F'],f['soft_physical_F']):
                raise ArithmeticError('closed load not evaluated at this physical parent')
            costs.append(float(f['J']));loads.append(f['G'])
        states.append(z)
    for step in range(cfg['steps']):
        set_diameter(d);full=OrbitFields.cover(states[0],cfg['centers']);work=[];norm=[];active=[]
        for j,z in enumerate(states):
            work.append(full.work(z,[loads[j]/costs[j]])[0])
            N,K,part,m=old.evaluate_geometry(z,z['W6'])
            if m.min()<-2e-9:raise ArithmeticError(('parent geometry',step,j,m.min(axis=0)))
            norm.append(N);active.append(old.selected_stations(z,part,m))
        W=np.asarray(work);ids=choose(full,W,cfg['columns']);bank=full.subset(ids);W=W[:,ids]
        extras=[];right=[];accepted=False
        for it in range(9):
            set_diameter(d);base=[geometry(z,n,a,bank,d) for z,n,a in zip(states,norm,active)]
            A=np.vstack([v[0] for v in base]+extras);b=np.concatenate([.92*np.maximum(v[1],0.) for v in base]+right)
            c,dd,rep=propose(A,b,W,bank,d);history.append(dict(step=step,it=it,model=rep))
            (out/'actual-full-sphere-cone-trials.json').write_text(json.dumps(history,indent=2))
            if c is None or rep['firstorder']>=-1e-11:break
            old.save(out,f'step-{step+1:02d}-new-closed-Green-proposal-{it:02d}',c=c,dd=dd,centers=bank.centers,radii=bank.radii,components=bank.components)
            directions=[bank.move(z['W6'],float(z['L']),c) for z in states];added=False
            for alpha in (1.,.75,.55,.38,.25,.15,.09,.05,.025,.012,.006,.003,.001):
                de=d+alpha*dd;set_diameter(de)
                test=[z['W6']+alpha*D for z,D in zip(states,directions)]
                margins=[];cuts=[]
                for j,(z,ww) in enumerate(zip(states,test)):
                    n=len(z['s'])
                    if max(np.max(abs(ww[:n]-z['W6'][:n])),np.max(abs(ww[-n:]-z['W6'][-n:])))>3e-9:
                        raise ArithmeticError('true hard interface jets changed')
                    N,K,part,m=old.evaluate_geometry(z,ww);margins.append(m.min(axis=0).tolist())
                    bad=np.unique(np.concatenate([x[np.argsort(m[x,k])[:18]] for k in range(3) for x in [np.flatnonzero(m[:,k]<-2e-10)]]))
                    if len(bad) and it<5:
                        active[j]=np.union1d(active[j],bad);temporary=dict(z,W6=ww)
                        M0,b0=geometry(temporary,N,bad,bank,de,base=z)
                        jj=np.flatnonzero(b0< -2e-10)
                        if len(jj):
                            M0=M0[jj];rc=np.maximum(0.,b0[jj]+M0@np.r_[alpha*c,alpha*dd])
                            extras.append(M0);right.append(rc);added=True
                entry=dict(step=step,it=it,alpha=alpha,d=de,margins=margins);history.append(entry)
                if min(map(min,margins))<-2e-10:
                    if added and it<5:break
                    continue
                sh=[old.new_objectives(z,ww) for z,ww in zip(states,test)]
                newcost=[];newloads=[];reports=[]
                for j,(z,new) in enumerate(zip(states,sh)):
                    temp=dict(z);temp.update(new)
                    J,phi,G,report=closed_test(temp,cfg['rows'][j],cfg['extent'],cfg['aliases'][j],True)
                    newcost.append(J);newloads.append(G);reports.append(report)
                entry['full_sphere_prices']=newcost
                print('ACTUAL_TWO_COMPLETELY_FILLED_SPHERE_PRICES',entry,flush=True)
                if max(val/base-1 for val,base in zip(newcost,costs))>=-1e-10:continue
                entry['accepted']=True;entry['old_prices']=list(costs);accepted=True;d=de;costs=newcost;loads=newloads
                for j,(z,new) in enumerate(zip(states,sh)):
                    tmp=dict(z);tmp.update(new);new['J'],new['psi'],new['GX'],_=make_weak(tmp,True)
                    z.update(new)
                    old.save(out,f'last-real-closed-pressure-physical-shape-{j}',**z,diameter_epigraph=d)
                    old.save(out,f'last-real-closed-pressure-material-load-{j}',J=costs[j],G=loads[j],physical_vertices=z['V'],soft_physical_F=z['F'],report=json.dumps(reports[j]))
                old.save(out,f'accepted-closed-pressure-increment-step-{step+1:02d}',centers=bank.centers,radii=bank.radii,components=bank.components,c=alpha*c,d1=d)
                print('ACCEPTED_ACTUAL_WHOLE_CLOSED_SPHERE_STEP',json.dumps(entry),[(float(z['T']),float(z['I']),float(z['J'])) for z in states],flush=True)
                break
            (out/'actual-full-sphere-cone-trials.json').write_text(json.dumps(history,indent=2))
            if accepted or not added:break
        if not accepted:break


if __name__=='__main__':
    main()

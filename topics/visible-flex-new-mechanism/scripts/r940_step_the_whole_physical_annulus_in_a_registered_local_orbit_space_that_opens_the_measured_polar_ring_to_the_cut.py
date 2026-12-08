"""Re-evaluate a complete accepted annulus with compact world shapes open to the actual two integration cuts."""
import json,sys
from pathlib import Path
import clarabel
import numpy as np
from scipy.sparse import csc_matrix,vstack
import complete_geometry_proposal as old
from joined_material import member
from six_world_pressures import set_diameter,make_weak
from open_orbit_green import OrbitFields,geometry_rows,residual_quadratics


def selected_bank(bank,works,count):
    weights=bank.radii**2/(.49+bank.radii**2)
    score=np.abs(works)*weights
    score/=np.maximum(score.max(axis=1,keepdims=True),1e-15)
    overall=np.sqrt(np.sum(score**2,axis=0))
    chosen=[]
    def add(j,limit):
        if j in chosen or len(chosen)>=limit:return
        for k in chosen:
            if bank.components[k]==bank.components[j] and abs(bank.radii[k]-bank.radii[j])<.001 and np.linalg.norm(bank.centers[k]-bank.centers[j])<.24*bank.radii[j]:return
        chosen.append(int(j))
    # Keep local polar directions that enter immediately after the actual cut.
    polar=np.flatnonzero((np.hypot(bank.centers[:,0],bank.centers[:,2])<.57)&(bank.radii<.5))
    for j in polar[np.argsort(-overall[polar])]:add(j,min(6,count))
    for row in score:
        lim=min(len(chosen)+3,count)
        for j in np.argsort(-row):
            add(j,lim)
            if len(chosen)>=lim:break
    for j in np.argsort(-overall):
        add(j,count)
        if len(chosen)>=count:break
    return np.sort(chosen)


def cone(rows,slack,works,grams,bank,d):
    idx=np.arange(len(bank.radii))
    n=len(idx);dim=2*n+2;ds=.035
    scale=.015*np.minimum(1.,bank.radii**2/.7**2)
    blocks=[];right=[];cone_list=[]
    weights=1.+1./bank.radii
    def block(m):return np.zeros((m,dim))
    geo=block(len(rows));geo[:,:n]=rows[:,idx]*scale;geo[:,-2]=rows[:,-1]*ds
    bound=block(2*n);I=np.eye(n)
    bound[:n,:n]=I;bound[n:,:n]=-I;bound[:n,n:2*n]=-I;bound[n:,n:2*n]=-I
    trust=block(3);trust[0,n:2*n]=weights*scale;trust[1,-2]=ds;trust[2,-2]=-ds
    coarea=block(2);coarea[:,:n]=works[[1,4]][:,idx]*scale;coarea[:,-1]=-1.
    lin=np.vstack((geo,bound,trust,coarea))
    blocks.append(csc_matrix(lin));right.extend(np.r_[.90*np.maximum(slack,0),np.zeros(2*n),
                        .42,min(.045,9.40-d),.045,0.,0.])
    cone_list.append(clarabel.NonnegativeConeT(len(lin)))
    for row,H in zip((0,2,3,5),grams):
        eig,P=np.linalg.eigh((H+H.T)/2)
        rt=np.sqrt(np.maximum(eig,0))[:,None]*P.T
        M=block(2+n)
        M[0,:n]=works[row,idx]*scale;M[0,-1]=-1
        M[1,:n]=-works[row,idx]*scale;M[1,-1]=1
        M[2:,:n]=-np.sqrt(2)*rt*scale
        blocks.append(csc_matrix(M));right.extend(np.r_[1.,1.,np.zeros(n)])
        cone_list.append(clarabel.SecondOrderConeT(2+n))
    obj=np.zeros(dim);obj[-1]=1.
    st=clarabel.DefaultSettings();st.verbose=False;st.max_iter=160
    st.tol_gap_abs=1e-9;st.tol_feas=1e-9
    sol=clarabel.DefaultSolver(csc_matrix((dim,dim)),obj,vstack(blocks,format='csc'),np.asarray(right),cone_list,st).solve()
    if str(sol.status) not in ('Solved','AlmostSolved'):
        return None,None,dict(status=str(sol.status),iterations=sol.iterations)
    x=np.asarray(sol.x);coef=x[:n]*scale;dd=float(x[-2]*ds)
    rel=works@coef
    for j,H in zip((0,2,3,5),grams):rel[j]+=.5*coef[idx]@H@coef[idx]
    return coef,dd,dict(status=str(sol.status),iterations=sol.iterations,model=float(max(rel)),
                         all_normalized_predictions=rel.tolist(),step_spectrum=[[float(np.linalg.eigvalsh(H)[0]),float(np.linalg.eigvalsh(H)[-1])] for H in grams])



def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    states=[];d=float(cfg['parent_diameter'])
    for j in range(2):
        with np.load(member(root,cfg['physical_member'].format(grid=j))) as a:
            z={k:a[k] for k in ('V','F','W6','s','L','strip_shape','side_shape','cap_shape','T','I','u','G','levels','left','right','J','psi','GX')}
            if abs(float(a['diameter_epigraph'])-d)>2e-12:raise ArithmeticError('physical diameter restore mismatch')
        states.append(z)
    full=OrbitFields.cover(states[0],cfg['center_count'])
    work=[];normals=[];active=[]
    set_diameter(d)
    for j,z in enumerate(states):
        _,GI=old.objective_rows(z)
        work.extend(full.work(z,[z['G']/z['T'],GI/z['I'],z['GX']/z['J']]))
        N,K,part,m=old.evaluate_geometry(z,z['W6'])
        if m.min()<-2e-9:raise ArithmeticError(('original full-field geometry',j,m.min(axis=0)))
        normals.append(N);active.append(old.selected_stations(z,part,m))
    work=np.asarray(work)
    ids=selected_bank(full,work,cfg['columns']);bank=full.subset(ids);works=work[:,ids]
    old.save(out,'actual-complete-open-orbit-bank-and-six-physical-works',centers=full.centers,radii=full.radii,
             components=full.components,works=work,selected=ids)
    print('NEW_UNFROZEN_POLAR_AND_WHOLE_ANNULUS_WORLD_BANK',len(full.radii),ids.tolist(),np.max(abs(works),axis=1).tolist(),flush=True)
    grams=[]
    for j,z in enumerate(states):
        hard,weak,dh,dw,rep=residual_quadratics(z,bank)
        err=float(max(np.max(abs(dh-works[3*j])),np.max(abs(dw-works[3*j+2])))/max(1.,np.max(abs(works[3*j:3*j+3]))))
        old.save(out,f'new-compact-orbit-whole-residual-model-{j}',GT=hard,GW=weak,dh=dh,dw=dw,err=err)
        print('ACTUAL_NEW_ORBIT_FULL_RESIDUAL_AUDIT',j,err,rep,flush=True)
        if err>2e-6:raise ArithmeticError(('independent local world and full Green Jacobian powers disagree',j,err))
        grams.extend((hard,weak))
    history=[]
    for attempt in range(6):
        set_diameter(d);rows=[];slack=[]
        for j,z in enumerate(states):
            n=normals[j][active[j]];M,b=geometry_rows(z,normals[j],active[j],bank,old.RADIUS,d,old.RAY,old.SUPPORT_FLOOR)
            dr=np.r_[np.full(4*len(n),.1/old.RADIUS**2),.1*(n*n)@old.RAY,-np.ones(len(n))]
            rows.append(np.column_stack((M,dr)));slack.append(b)
        c,dd,rep=cone(np.vstack(rows),np.concatenate(slack),works,grams,bank,d)
        if c is not None:old.save(out,f'full-released-orbit-candidate-{attempt}',c=c,dd=dd,active0=active[0],active1=active[1])
        history.append(dict(attempt=attempt,proposal=rep));hist=out/'whole-orbit-history.json';hist.write_text(json.dumps(history,indent=2))
        print('FULL_OPEN_ANNULUS_PHYSICAL_CONE',attempt,rep,flush=True)
        if c is None or rep['model']>=-1e-12:break
        D=[bank.move(z['W6'],float(z['L']),c) for z in states];added=False;accepted=False
        for fac in (1.,.8,.60,.4,.25,.15,.08,.04,.02,.01,.005):
            de=d+fac*dd;set_diameter(de);W=[z['W6']+fac*Y for z,Y in zip(states,D)];marg=[]
            for j,(z,sh) in enumerate(zip(states,W)):
                for cut in (slice(None,len(z['s'])),slice(-len(z['s']),None)):
                    if np.max(abs(sh[cut]-z['W6'][cut]))>3e-9:raise ArithmeticError('integrating cut six-jet moved')
                _,_,_,m=old.evaluate_geometry(z,sh);marg.append(m.min(axis=0).tolist())
                for k in range(3):
                    bad=np.flatnonzero(m[:,k]<-2e-10)
                    if len(bad):
                        new=np.setdiff1d(bad[np.argsort(m[bad,k])[:32]],active[j])
                        if len(new):active[j]=np.union1d(active[j],new);added=True
            e=dict(attempt=attempt,factor=fac,diameter=de,real_margins=marg);history.append(e)
            if min(map(min,marg))<-2e-10:
                if added and attempt<3:break
                continue
            upd=[old.new_objectives(z,sh) for z,sh in zip(states,W)]
            for z,sh in zip(states,upd):
                tmp=dict(z);tmp.update(sh);sh['J'],sh['psi'],sh['GX'],_=make_weak(tmp,True)
            e['six_prices']=[[float(sh[k]) for k in ('T','I','J')] for sh in upd]
            if not all(all(sh[k]<z[k] for k in ('T','I','J')) for sh,z in zip(upd,states)):continue
            accepted=True;e['accepted']=True
            old.save(out,'accepted-whole-open-physical-orbit-increment',centers=bank.centers,radii=bank.radii,components=bank.components,c=fac*c,d0=d,d1=de)
            for j,(z,sh) in enumerate(zip(states,upd)):
                z.update(sh);old.save(out,f'last-real-fully-open-orbit-Green-annulus-{j}',**z,diameter_epigraph=de)
            print('ACCEPTED_PHYSICAL_ANNULAR_SHAPE_WITH_THE_FULL_POLAR_RING_OPEN',json.dumps(e),flush=True);break
        hist.write_text(json.dumps(history,indent=2))
        if accepted or not added:break


if __name__=='__main__':
    main()

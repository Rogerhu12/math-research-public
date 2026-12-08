"""One complete coarea and all-trace, all-weak-row Gauss-Newton step in a common ambient world subspace."""
import json
from pathlib import Path
import sys

import clarabel
import numpy as np
from scipy.sparse import csc_matrix, vstack

import complete_geometry_proposal as old
from six_world_pressures import set_diameter,augmented_rows,make_weak
from entire_green_jacobian import residual_quadratics
from all_soft_release import prices,direction
from joined_material import member


def choose_modes(works,previous,max_count):
    w=8+old.WAVENUMBER
    signal=np.abs(works)/w
    normalized=signal/np.maximum(np.max(signal,axis=1,keepdims=True),1e-12)
    importance=np.sqrt(np.sum(normalized**2,axis=0))
    previous=np.flatnonzero(np.max(abs(previous),axis=0)>1e-12)
    ids=list(map(int,previous[np.argsort(-importance[previous])][:max_count//2]))
    for row in normalized:
        for k in np.argsort(-row)[:4]:
            if int(k) not in ids:ids.append(int(k))
    for k in np.argsort(-importance):
        if int(k) not in ids:ids.append(int(k))
        if len(ids)>=max_count:break
    return np.array(sorted(ids[:max_count]),dtype=int)


def cone(rows,slack,works,grams,idx,d):
    n=len(idx);dim=2*n+2;ds=.035
    scale=.025/(1+.18*old.WAVENUMBER[idx])
    blocks=[];right=[];cone_list=[]
    weights=8+old.WAVENUMBER[idx]
    def block(m):return np.zeros((m,dim))
    geo=block(len(rows));geo[:,:n]=rows[:,idx]*scale;geo[:,-2]=rows[:,-1]*ds
    bound=block(2*n);I=np.eye(n)
    bound[:n,:n]=I;bound[n:,:n]=-I;bound[:n,n:2*n]=-I;bound[n:,n:2*n]=-I
    trust=block(3);trust[0,n:2*n]=weights*scale;trust[1,-2]=ds;trust[2,-2]=-ds
    coarea=block(2);coarea[:,:n]=works[[1,4]][:,idx]*scale;coarea[:,-1]=-1.
    lin=np.vstack((geo,bound,trust,coarea))
    blocks.append(csc_matrix(lin));right.extend(np.r_[.90*np.maximum(slack,0),np.zeros(2*n),
                        .48,min(.045,9.40-d),min(.045,d-9.25),0.,0.])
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
    x=np.asarray(sol.x);coef=np.zeros(old.WIDTH);coef[idx]=x[:n]*scale;dd=float(x[-2]*ds)
    rel=works@coef
    for j,H in zip((0,2,3,5),grams):rel[j]+=.5*coef[idx]@H@coef[idx]
    return coef,dd,dict(status=str(sol.status),iterations=sol.iterations,model=float(max(rel)),
                         all_normalized_predictions=rel.tolist(),step_spectrum=[[float(np.linalg.eigvalsh(H)[0]),float(np.linalg.eigvalsh(H)[-1])] for H in grams])


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    states=[];d=cfg['parent_diameter']
    for j in range(2):
        with np.load(member(root,cfg['physical_member'].format(grid=j))) as a:
            z={k:a[k] for k in ('V','F','W6','s','L','strip_shape','side_shape','cap_shape','T','I','u','G','levels','left','right','J','psi','GX')}
            if abs(float(a['diameter_epigraph'])-d)>1e-12:raise ArithmeticError('wrong diameter parent')
        states.append(z)
    prior=[]
    for name in cfg['prior_coefficients']:
        with np.load(member(root,name)) as a:prior.append(a['c'])
    previous=np.asarray(prior)
    work=[];normal=[];active=[]
    set_diameter(d)
    for j,z in enumerate(states):
        _,GI=old.objective_rows(z);z['GI']=GI
        work.extend(prices(z['V'],float(z['L']),[z['G']/z['T'],GI/z['I'],z['GX']/z['J']]))
        N,K,part,m=old.evaluate_geometry(z,z['W6'])
        if m.min()<-2e-9:raise ArithmeticError(('baseline geometry',j,m.min(axis=0)))
        normal.append(N);active.append(old.selected_stations(z,part,m))
    works=np.asarray(work);idx=choose_modes(works,previous,cfg['columns'])
    grams=[]
    for j,z in enumerate(states):
        GT,GW,lt,lw,rep=residual_quadratics(z,idx)
        err=float(max(np.max(abs(lt-works[3*j,idx])),np.max(abs(lw-works[3*j+2,idx]))))
        rel=err/max(1.,np.max(abs(works[3*j:3*j+3,idx])))
        print('ALL_END_TRACES_AND_FULL_INTERIOR_WEAK_TANGENT',j,idx.tolist(),err,rel,rep,flush=True)
        old.save(out,f'actual-whole-residual-Gauss-Newton-matrix-{j}',indices=idx,GT=GT,GW=GW,trace_derivative=lt,
                 weak_derivative=lw,existing_direct_works=works[3*j:3*j+3,idx],relative_error=rel)
        if rel>2e-6:raise ArithmeticError(('global derivative disagrees with independent physical adjoints',err,rel))
        grams.extend((GT,GW))
    history=[]
    for attempt in range(5):
        set_diameter(d)
        lst=[augmented_rows(z,N,ii) for z,N,ii in zip(states,normal,active)]
        c,dd,report=cone(np.vstack([x[0] for x in lst]),np.concatenate([x[1] for x in lst]),works,grams,idx,d)
        history.append(dict(attempt=attempt,proposal=report))
        if c is None or report['model']>=-1e-9:break
        old.save(out,f'actual-full-residual-candidate-{attempt}',c=c,dd=dd,selected=idx,active0=active[0],active1=active[1])
        D=[direction(z['W6'],z['L'],c) for z in states];added=False;accepted=False
        for alpha in (1.,.8,.60,.4,.25,.15,.08,.04,.02,.01):
            dnew=d+alpha*dd;set_diameter(dnew)
            shapes=[z['W6']+alpha*delta for z,delta in zip(states,D)]
            mins=[]
            for j,(z,W) in enumerate(zip(states,shapes)):
                if np.max(abs(W[:len(z['s'])]-z['W6'][:len(z['s'])]))>3e-9:raise ArithmeticError('true waist jets changed')
                if np.max(abs(W[-len(z['s']):]-z['W6'][-len(z['s']):]))>3e-9:raise ArithmeticError('true pole rim jets changed')
                _,_,_,m=old.evaluate_geometry(z,W)
                mins.append(m.min(axis=0).tolist())
                for k in range(3):
                    bad=np.flatnonzero(m[:,k]<-2e-10)
                    if len(bad):
                        new=np.setdiff1d(bad[np.argsort(m[bad,k])[:24]],active[j])
                        if len(new):active[j]=np.union1d(active[j],new);added=True
            entry=dict(attempt=attempt,alpha=alpha,d=dnew,whole_margins=mins);history.append(entry)
            if min(map(min,mins))<-2e-10:
                if added and attempt<2:break
                continue
            new=[old.new_objectives(z,W) for z,W in zip(states,shapes)]
            for z,sh in zip(states,new):
                tmp=dict(z);tmp.update(sh)
                sh['J'],sh['psi'],sh['GX'],_=make_weak(tmp,True)
            entry['actual_prices']=[[float(sh[k]) for k in ('T','I','J')] for sh in new]
            if not all(all(sh[k]<z[k] for k in ('T','I','J')) for sh,z in zip(new,states)):
                continue
            entry['accepted']=True;accepted=True
            old.save(out,'accepted-complete-smooth-Gauss-Newton-increment',c=alpha*c,d0=d,d1=dnew)
            for j,(z,sh) in enumerate(zip(states,new)):
                z.pop('GI',None);z.update(sh)
                old.save(out,f'last-real-full-residual-Gauss-Newton-sphere-{j}',**z,diameter_epigraph=dnew)
            print('ACCEPTED_TRUE_WHOLE_GAUSS_NEWTON_PHYSICAL_STEP',json.dumps(entry),flush=True)
            break
        (out/'actual-full-residual-Gauss-Newton-history.json').write_text(json.dumps(history,indent=2))
        if accepted or not added:break
    (out/'actual-full-residual-Gauss-Newton-history.json').write_text(json.dumps(history,indent=2))


if __name__=='__main__':
    main()

"""Use seven physical/material controls per actual time knot and both marked torus moduli."""
from pathlib import Path
import json

import numpy as np
from flint import arb,ctx
from scipy.optimize import linprog

import affine_conformal_rows as aff
import finite_physical_knot_graph as graph
from released_affine_harmonic_endpoints import columns,coordinates
from selected_current_harmonic_movie import ID,ZIP

fit=graph.fit
OUT='the_complete_period_and_tensor_knot_correction_on_the_actual_released_torus.json'
PAR='retained_physical_shape_and_positive_material_knot_updates_with_both_marked_rows.npz'
DEN=2**22


def ticksum(a,b,x,y):
    if max(abs(int(x)),abs(int(y)))*(int(abs(a).max())+int(abs(b).max()))>=2**61:
        raise ArithmeticError('integer addition exceeds the chosen rational workspace')
    return (x*a+y*b+DEN//2)//DEN


def world(P,D,M,u,amp):
    Y=np.empty_like(P);m=np.empty_like(M[0])
    for j,row in enumerate(u):
        c=np.rint(DEN*amp*row).astype(np.int64)
        delta=ticksum(D[0][j],D[1][j],c[5],c[6])
        m[j]=ticksum(M[0][j],M[1][j],c[5],c[6])
        C=np.einsum('i,ijk->jk',c[:5],aff.E.astype(np.int64))
        base=P[j]+delta
        if int(abs(base).max())*int(np.max(abs(C).sum(axis=0)))>=2**61:
            raise ArithmeticError('integer spatial affine product overflows')
        Y[j]=base+(base@C+DEN//2)//DEN
    return Y,m


def restore(p):
    shape=json.loads((p/graph.incoming.OUT).read_text())
    rec=json.loads((p/graph.OUT).read_text())
    if not rec.get('finished'):raise ArithmeticError('incomplete discrete world-node parent')
    graph.ID,graph.ZIP=ID,ZIP
    K,ts,g,layers,ref,_,proj,spots=graph.recover()
    if fit.digest(K)!=shape['source'] or ref.sha!=shape['target'] or ref.sha!=rec['target']:
        raise ArithmeticError('different fixed metric or integer ancestor')
    with np.load(p/graph.incoming.PAR) as inputs:
        orig=graph.incoming
        nodes=inputs['nodes'].copy()
        fields=inputs['complete_directions'].copy()
        q,held,gt=[inputs[k].copy() for k in ('held_material','held_time','geometry_time')]
        C=inputs['selected_ticks'].copy();M=inputs['material_ticks'].copy()
    if rec['selected']:
        with np.load(p/graph.PAR) as chosen:
            C=chosen['selected_ticks'].copy();M=chosen['material_ticks'].copy()
        ep=rec['endpoint'];sides=rec['material_sides'];digest=rec['world_sha']
    else:
        ep=shape['endpoint'];sides=shape['trials'][shape['selected']]['held_sides'];digest=shape['world_sha']
    recent=np.asarray(shape['trials'][shape['selected']]['held_sites'])
    if rec['selected']:
        for a in rec['rounds']:
            if a.get('sites'):recent=np.vstack((recent,np.asarray(a['sites']).reshape(-1,3)))
    spots=np.unique(np.vstack((recent[:32,:3],np.asarray(spots)[:,:3])),axis=0)
    base=proj.world(K,C)
    if fit.digest(base)!=digest:raise ArithmeticError('incorrect admitted starting shape')
    fit.det_margin(M,g['locks'].radius)
    D=[];V=[]
    for f in fields:
        a=fit.ticks(ts,nodes,f[:,:fit.ND],1.)
        D.append(proj.world(base,a)-base)
        V.append(fit.material_ticks(ts,nodes,f[:,fit.ND:],1.))
    return base,ts,g,layers+[M],ref,ep,spots,q,held,gt,D,V,sides


def rows(sheet):
    z=sheet.shape(np.zeros(5),False)
    ids=[]
    for x,num in ((z[0],34),(z[1],32),(z[2][:,None],8)):
        chosen=[]
        for j in range(x.shape[1]):
            take=np.argsort(x[:,j])[-num:]
            chosen.extend(take*x.shape[1]+j)
        ids.append(np.array(chosen,dtype=int))
    def pick(result):
        return [result[k].ravel()[idx] for k,idx in enumerate(ids)]
    return pick(z),pick


def harmonic(P,B,sh):
    H=aff.Periods(B.jets(P)[:,1:3].reshape(*sh,2,3))
    return H,coordinates(H.H)


def character_data(P,B,sh,b,with_loads):
    H,coord=harmonic(P,B,sh);X=B.jets(P)[:,0]
    old=graph.incoming.old
    if not with_loads:
        z=old.spectrum(H,X,b);m=old.seven.mode(H,X,b)
        return np.r_[coord,z,m]
    z,g=old.spectrum(H,X,b,True);m,dx,dt=old.seven.mode(H,X,b,True)
    return H,np.r_[coord,z,m],[*g,(dx,dt)]


def character_columns(loads,B,raw_directions):
    values=[]
    for d in raw_directions:
        w=B.jets(d)
        values.append([float(np.sum(dx*w[:,0])+np.sum(dt*w[:,1:3])) for dx,dt in loads])
    return np.asarray(values).T


def proposal(v,jac,h,J,target,w,radius,first):
    # x[0:7] are the actual globally shared coefficients of this entire spatial section.
    # The last three variables are the local spectral peak, both H errors, and geometric debt.
    F=[];y=[]
    for a,d in zip(v[0],jac[0]):
        F.append([*d,-1.,0.,0.]);y.append(-a)
    for a,d in zip(v[1],jac[1]):
        F.append([*d,0.,0.,-1.]);y.append(.9988-a)
    for a,d in zip(h-target,J):
        F.append([*d,0.,-1.,0.]);y.append(-a)
        F.append([*(-d),0.,-1.,0.]);y.append(a)
    if first:
        dmax=max(v[2])
        for a,d in zip(v[2],jac[2]):
            F.append([*(d/dmax),0.,0.,-1.]);y.append((dmax-a)/dmax+.001)
    cost=np.r_[np.zeros(7),1.,w,24.]
    ans=linprog(cost,A_ub=F,b_ub=y,bounds=[(-radius,radius)]*5+[(-.30,.30)]*2+[(0,None)]*3,method='highs')
    if not ans.success:raise ArithmeticError(ans.message)
    return ans.x[:7]


def coupled(bank,n,target):
    """Share both amplitudes of each off-knot constraint between its actual adjacent controls."""
    from scipy.sparse import coo_matrix
    F=[];I=[];C=[];rhs=[]
    N=7*n;spec=N;herm=N+1;geo=N+2;diam=N+3
    def push(knots,d,extra,right):
        row=len(rhs)
        for j,k in enumerate(knots):
            for b,val in enumerate(d[7*j:7*j+7]):
                if val:F.append(val);I.append(row);C.append(7*k+b)
        for col,val in extra:
            if val:F.append(val);I.append(row);C.append(col)
        rhs.append(float(right))
    for knots,v,jac,h,J in bank:
        for a,d in zip(v[0],jac[0]):push(knots,d,[(spec,-1.)],-a)
        for a,d in zip(v[1],jac[1]):push(knots,d,[(diam,a),(geo,-1.)],.9990-a)
        for a,d in zip(h-target,J):
            push(knots,d,[(herm,-1.)],-a)
            push(knots,-d,[(herm,-1.)],a)
        if knots==[0]:
            peak=max(v[2])
            for a,d in zip(v[2],jac[2]):push(knots,d/peak,[(diam,-1.)],1.-a/peak)
    mat=coo_matrix((F,(I,C)),shape=(len(rhs),N+4)).tocsr()
    weights=np.r_[np.zeros(N),1.,1.20,24.,0.]
    bounds=([(-.055,.055)]*5+[(-.30,.30)]*2)*n+[(0,None)]*3+[(-.025,.025)]
    lp=linprog(weights,A_ub=mat,b_ub=rhs,bounds=bounds,method='highs')
    if not lp.success:raise ArithmeticError(lp.message)
    return lp.x[:N].reshape(n,7),dict(rows=len(rhs),variables=N+4,
                model_spectral=lp.x[spec],model_harmonic=lp.x[herm],model_diameter=lp.x[diam])

def main():
    ctx.prec=185
    p,o=Path('previous'),Path('world');o.mkdir(exist_ok=True)
    K,ts,g,layers,ref,ep,spots,q,held,gt,D,V,base_sides=restore(p)
    d=float(arb(ep['initial_physical_diameter']).upper())
    g['D']=d;g['proof']=ep
    A=g['BA']=fit.Basis(fit.points((97,109),.437),*fit.SH,1)
    sh=(31,35)
    B=fit.Basis(fit.points(sh),*fit.SH,1)
    allsites=np.unique(np.r_[np.arange(0,len(q),max(1,len(q)//625)),[
        np.argmin(np.linalg.norm((q-xy+.5)%1.-.5,axis=1)) for xy in spots[:,1:3]]]).astype(int)
    xyz=fit.unique_rows(np.vstack((g['BG'].x,fit.points((45,53),.591),spots[:,1:3],fit.points((61,67),.749))))
    localg=dict(g,BG=fit.Basis(xyz[::max(1,len(xyz)//1450)],*fit.SH,2),q=q[allsites],
                Hinv=np.linalg.inv(np.linalg.cholesky(ref.at(q[allsites]))),BH=B,hgrid=sh)
    geom=dict(g,BG=fit.Basis(xyz,*fit.SH,2),q=q,Hinv=np.linalg.inv(np.linalg.cholesky(ref.at(q))))
    zero=np.zeros_like(V[0],dtype=float)
    localg['material_map']=lambda z,t:fit.material(z,t,fit.context_at(g,ts,t,layers+[zero]))
    target=np.r_[coordinates(ref.period(sh)),graph.incoming.old.metric_values(ref,sh)];base=float(max(base_sides));L=geom['Hinv']
    choices=np.zeros((4,len(ts),7));sv=[];checks=[];h0=[];bank=[]
    S=dict(source=fit.digest(K),target=ref.sha,baseline=base_sides,marked_target=target.tolist(),trials=[],selected=None)
    data=dict(source=S['source'],target=ref.sha)
    def save():
        fit.report(o,OUT,S);np.savez_compressed(o/PAR,coefficients=choices,knots=ts,**data)
    for k,t in enumerate(ts):
        P=K[k]/aff.DEN;sheet=aff.Sheet(P,t,localg);v,pick=rows(sheet)
        H,h,character_loads=character_data(P,B,sh,sheet.b,True);h0.append(h)
        E,J=columns(H);sv.append(np.linalg.svd(J,compute_uv=False).tolist())
        if not np.array_equal(E,aff.E):raise ArithmeticError('inconsistent affine derivative basis')
        jac=[[] for z in v];J=J.T.tolist();step=2**-17
        def price_axis(a,c):
            if a<5:
                cc=np.eye(5)[a]*c
                return pick(sheet.shape(cc,False)),None
            u=a-5;zero[k]=c*V[u][k]
            try:
                Pnew=P+c*D[u][k]/aff.DEN
                temp=aff.Sheet(Pnew,t,localg)
                temp.ids=sheet.ids;temp.ip=sheet.ip
                return pick(temp.shape(np.zeros(5),False)),harmonic(Pnew,B,sh)[1]
            finally:zero[k]=0.
        for a in range(7):
            plus,ha=price_axis(a,step);minus,hb=price_axis(a,-step)
            for j in range(3):jac[j].append((plus[j]-minus[j])/(2*step))
            if a>=5:J.append(((ha-hb)/(2*step)).tolist())
        for j in range(3):jac[j]=np.array(jac[j]).T
        J=np.vstack((np.array(J).T,character_columns(character_loads,B,[*(P@a for a in aff.E),*(z[k]/aff.DEN for z in D)])))
        if k in (0,164,315,len(ts)-1):
            vv=np.array([.31,-.27,.13,-.20,.18])
            _,ha=harmonic(P@(np.eye(3)+np.einsum('j,jab->ab',step*vv,E)),B,sh)
            _,hb=harmonic(P@(np.eye(3)-np.einsum('j,jab->ab',step*vv,E)),B,sh)
            err=float(np.max(np.abs((ha-hb)/(2*step)-J[:2,:5]@vv)))
            if err>8e-6:raise ArithmeticError(('two harmonic derivative mismatch',k,err))
            raw=np.einsum('j,jab->ab',vv,E);eps=step
            sig0=character_data(P@(np.eye(3)-eps*raw),B,sh,sheet.b,False)
            sig1=character_data(P@(np.eye(3)+eps*raw),B,sh,sheet.b,False)
            cerr=float(np.max(abs((sig1-sig0)/(2*eps)-J[:,:5]@vv)))
            if cerr>2e-5:raise ArithmeticError(('marked character and period derivative mismatch',k,cerr))
            checks.append([k,err,cerr])
        bank.append(([k],v,jac,h,J))
        for j,(w,radius) in enumerate(((1.,.045),(3.5,.06),(.28,.055))):
            count=2 if j==0 else len(h)
            choices[j,k]=proposal(v,jac,h[:count],J[:count],target[:count],w,radius,k==0)
        if k%24==0:
            S['constructed_sections']=k+1;S['derivative_checks']=checks;save()
    # The recorded strains peak between early knots; differentiate each adjoining coefficient
    # on the true smoothstep clock at those sites, without replacing the clock by a linear model.
    prices=graph.incoming.previous.local_price
    wideL=geom['Hinv']
    peak_times=np.unique(np.r_[spots[:,0],0.,1.])
    vp,fp,_=prices(K,ts,g,layers,q,wideL,A,peak_times)
    affected=np.unique(np.r_[fp[:,0],np.array([.004257731958762887,.0015861815051261899])])
    for t in affected:
        k=int(np.clip(np.searchsorted(ts,t,side='right')-1,0,len(ts)-2))
        if min(abs(ts[k:k+2]-t))<1e-14:continue
        w1=float(fit.mix(ts,t,np.arange(len(ts),dtype=float))-k)
        w=np.array([1.-w1,w1])
        P=fit.mix(ts,t,K)/aff.DEN
        sheet=aff.Sheet(P,t,localg);v,pick=rows(sheet)
        _,h,character_loads=character_data(P,B,sh,sheet.b,True);jac=[[] for _ in range(3)];J=[];raw_directions=[]
        for side in (0,1):
            index=k+side
            for a in range(7):
                raw_der=K[index]@aff.E[a] if a<5 else D[a-5][index]
                dx=raw_der*(w[side]/aff.DEN);raw_directions.append(dx)
                values=[];hm=[]
                for sign in (-1,1):
                    if a>=5:zero[index]=sign*step*V[a-5][index]
                    Pnew=P+sign*step*dx
                    f=aff.Sheet(Pnew,t,localg);f.ids=sheet.ids;f.ip=sheet.ip
                    values.append(pick(f.shape(np.zeros(5),False)));hm.append(harmonic(Pnew,B,sh)[1])
                    zero[index]=0.
                for j in range(3):jac[j].append((values[1][j]-values[0][j])/(2*step))
                J.append((hm[1]-hm[0])/(2*step))
        bank.append(([k,k+1],v,[np.asarray(x).T for x in jac],h,np.vstack((np.asarray(J).T,character_columns(character_loads,B,raw_directions)))))
    choices[-1],S['shared_adjacent_control_model']=coupled(bank,len(ts),target)
    S['actual_off_knot_times']=affected.tolist()
    h0=np.asarray(h0)
    S.update(constructed_sections=len(ts),derivative_checks=checks,affine_singular_limits=np.max(sv,axis=0).tolist(),
        smallest_second_singular=float(np.min(np.array(sv)[:,1])),initial_two_coordinate_range=np.ptp(h0[:,:2],axis=0).tolist(),initial_character_range=np.ptp(h0[:,2:],axis=0).tolist())
    data['initial_marked_coordinates']=h0[:,:2];data['initial_character_values']=h0[:,2:];save()
    weights=np.load(p/'feasible_jet_entire_world_step_with_coefficient_supports_outside_the_actual_tight_focal_and_two_foot_neighborhoods.npz')['weights']
    quick=np.unique(np.r_[held[::10],0.,1.,spots[:,0]])
    cases=[];marked_candidates=[]
    probe=np.unique(np.r_[np.arange(0,len(ts),13),0,164,315,len(ts)-1]).astype(int)
    old_marked=float(np.max(abs(h0[probe,:2]-target[:2])))
    for j,U in enumerate(choices):
        for gain in (1.,.5,.25,.125,.0625,.03125):
            Y,m=world(K,D,V,U,gain)
            r=dict(model=j,gain=gain);i=len(S['trials']);S['trials'].append(r)
            try:r['determinant']=float(np.min(fit.det_margin(m,g['locks'].radius)))
            except ArithmeticError as e:
                if 'nonpositive continuous material chart margin' not in str(e):raise
                r['determinant']=0.;save();continue
            v,feet,num=graph.incoming.previous.local_price(Y,ts,g,layers+[m],q[allsites],L[allsites],A,quick,base+.0008)
            r.update(screen=v.tolist(),sampled=num);save()
            if max(v)<base:cases.append((float(max(v)),i))
            if j in (1,3) and max(v)<base+.0008:
                peak=float(np.max(abs(np.array([harmonic(Y[k]/aff.DEN,B,sh)[1] for k in probe])-target[:2])))
                r['screened_two_marked_peak']=peak
                if peak<old_marked-1e-4:marked_candidates.append((peak,i))
            save()
    best=base
    for _,i in sorted(cases):
        r=S['trials'][i];Y,m=world(K,D,V,choices[r['model']],r['gain'])
        cep=fit.preserved(Y,g['source'],g['f'],g['c'],g['ix'],g['chart'],g['maps']['centers'][[0,-1]],weights,ep)
        marks=[float(arb(b['lower']).lower()) for b in cep['signed']]
        dnew=float(arb(cep['initial_physical_diameter']).upper())
        r.update(marks=marks,diameter=dnew,image=cep['image_motion'])
        if min(marks)<=.3 or not arb(r['image'])>0:save();continue
        ll=layers+[m]
        order=np.r_[np.intersect1d(quick,held),np.setdiff1d(held,quick)]
        y,sites,n=graph.incoming.previous.local_price(Y,ts,g,ll,q,L,A,order,best-1e-7)
        r.update(held_sides=y.tolist(),held_sites=sites.tolist(),times=n);save()
        if n!=len(held) or max(y)>=best-1e-7:continue
        geom['material_map']=lambda x,t:fit.material(x,t,fit.context_at(g,ts,t,ll))
        gp=0.;total=0
        for block in np.array_split(gt,max(1,(len(gt)+15)//16)):
            z=fit.price(Y,ts,block,geom,())[0]
            total+=len(z);gp=max(gp,float(np.max(z[:,2:4]))*dnew/d)
            if gp>=1.:break
        r.update(geometry=gp,geometry_times=total);save()
        if gp>=1. or total!=len(gt):continue
        hh=np.array([harmonic(P/aff.DEN,B,sh)[1] for P in Y])
        r['two_coordinate_ranges']=np.ptp(hh,axis=0).tolist()
        r['two_coordinate_peaks']=np.max(abs(hh-target[:2]),axis=0).tolist()
        r['held_area_characters']=graph.incoming.old.world_values(Y,ts,g,np.unique(np.r_[gt[::4],affected]),ref,(39,45))
        best=float(max(y));S.update(selected=i,world=fit.digest(Y),endpoint=cep)
        data.update(raw_world=Y,added_material=m,accepted_marked_coordinates=hh);save()
    for _,i in sorted(marked_candidates)[:2]:
        r=S['trials'][i];Y,m=world(K,D,V,choices[r['model']],r['gain']);ll=layers+[m]
        a=dict(trial=i);S.setdefault('separate_harmonic_candidates',[]).append(a)
        y,sites,n=graph.incoming.previous.local_price(Y,ts,g,ll,q,L,A,held,base+.0008)
        a.update(held_sides=y.tolist(),times=n);save()
        if n!=len(held) or max(y)>base+.0008:continue
        cep=fit.preserved(Y,g['source'],g['f'],g['c'],g['ix'],g['chart'],g['maps']['centers'][[0,-1]],weights,ep)
        dnew=float(arb(cep['initial_physical_diameter']).upper())
        a.update(diameter=dnew,marks=[v['lower'] for v in cep['signed']],image=cep['image_motion'])
        if any(not arb(v['lower'])>arb(3)/10 for v in cep['signed']) or not arb(cep['image_motion'])>0:save();continue
        geom['material_map']=lambda x,t:fit.material(x,t,fit.context_at(g,ts,t,ll))
        gp=0.;ngeom=0
        for block in np.array_split(gt,max(1,(len(gt)+15)//16)):
            z=fit.price(Y,ts,block,geom,())[0];ngeom+=len(z)
            gp=max(gp,float(np.max(z[:,2:4]))*dnew/d)
            if gp>=1.:break
        a.update(geometry=gp,geometry_times=ngeom);save()
        if gp>=1. or ngeom!=len(gt):continue
        hh=np.array([harmonic(P/aff.DEN,B,sh)[1] for P in Y])
        measures=np.max(abs(hh-target[:2]),axis=0);old_measures=np.max(abs(h0[:,:2]-target[:2]),axis=0)
        a.update(old_coordinate_peak=old_measures.tolist(),returned_coordinate_peak=measures.tolist());save()
        if max(measures)>=max(old_measures)-1e-5:continue
        from directed_energy_pairs import integrate,distance
        mat,count=integrate([Y[k] for k in (0,164,315,len(ts)-1)],o)
        lows=[]
        for b in range(len(mat)):
            for k in range(b):
                lo,hi=distance(mat[k],mat[b]);lows.append([k,b,str(lo),str(hi),str(((lo-1)/(lo+1)).lower())])
        a['directed_marked_pairs']=lows
        a['held_area_characters']=graph.incoming.old.world_values(Y,ts,g,np.unique(np.r_[gt[::4],affected]),ref,(39,45))
        S['separate_harmonic_world']=dict(source=fit.digest(Y),trial=i,endpoint=cep)
        data['separate_harmonic_raw_world']=Y;data['separate_harmonic_material']=m;save();break
    S['finished']=True;save()
    print('all physical knots under both marked rows and the frozen full tensor',
          {k:S.get(k) for k in ('source','baseline','selected','world','initial_two_coordinate_range')},flush=True)
    if S['selected'] is not None:print('accepted complete estimates',S['trials'][S['selected']],flush=True)


if __name__=='__main__':
    main()

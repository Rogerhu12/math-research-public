"""Finish unevaluated physical and material proposals from an interrupted actual affine-torus calculation."""
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
import solve_the_frozen_metric_material_and_affine_quarter_torus as parent
from completed_partial_chart_and_affine_world_bank import ID,ZIP,ARCHIVE,COEFFICIENTS

op=parent.op;reg=parent.reg;fit=parent.fit;aff=parent.aff
OUT='independent_screening_and_exact_endpoint_charge_of_the_returned_mixed_quarter_torus_proposals.json'
PAR='attained_new_material_chart_and_affine_world_from_the_returned_finite_fields.npz'


def main():
    ctx.prec=180;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    read=lambda n:json.loads((p/n).read_text())
    h=read('bound_complete_physical_parent.json');old=read(ARCHIVE);base_report=read(parent.OLD)
    if h['run']!=ID or h['sha256']!=ZIP or not base_report['finished'] or old['selected'] is not None:raise ArithmeticError('unexpected saved world')
    M,view=parent.pos.portable.load(p/parent.ref.PAR);ep=read(parent.ref.REPORT)['endpoint']
    if fit.digest(M.K)!=old['world'] or old['target']!=view['reference_sha']:raise ArithmeticError('different material tensor or world')
    with np.load(p/parent.FIELD) as z:
        coeff=z['coefficients'].copy();atoms=z['atom_deltas_times_sixteen'].copy();kn=z['knots'].copy()
        den=int(z['denominator']);beta=int(z['initial_squared_numerator'])/int(z['initial_squared_denominator'])
    with np.load(p/COEFFICIENTS) as z:
        F=z['fields'].copy();numbers=z['programs'].copy();nodes=z['knots'].copy()
        if str(z['world'])!=old['world'] or int(z['denominator'])!=parent.DEN or not np.array_equal(nodes,old['clock_nodes']):raise ArithmeticError('different retained candidate bank')
    labs=sorted({int(i) for z in ep['signed'] for i in z['labels']});kx,ky,locked=op.chart.knots_and_end_indices(aff.epcheck.points((25,29)),labs)
    nm=3*(len(kx)+len(ky));q=view['price_material'];W=np.linalg.inv(np.linalg.cholesky(view['held_reference_tensor']));ts=M.ts
    area=reg.Basis(fit.points((97,109),.437),*reg.SH,1);marks=aff.endpoints(M,ep)
    base=lambda t:op.physical_matrix(t,kn,coeff,atoms,den)
    fine=np.unique(np.r_[ts,(ts[1:]+ts[:-1])/2,view['price_times'],view['geometry_times'],(np.arange(119)+.316)/119,(np.arange(211)+.4129)/211,(3*ts[1:]+ts[:-1])/4,(ts[1:]+3*ts[:-1])/4])
    if 'independent_baseline' in old:inc=np.asarray(old['independent_baseline'],float)
    else:inc=op.all_spectra(M,q,W,fine,area,base,np.zeros_like(F[0],float),nodes,(kx,ky),nm,beta)[0]
    if not (len(F)==len(numbers)>0) or any(not np.isfinite(x).all() for x in (F,nodes)):raise ArithmeticError('empty or nonfinite retained affine proposals')
    fields=[];keys=[];rows=[];seen=set();S=dict(finished=False,selected=None,source=old['world'],reference=old['target'],clock=nodes.tolist(),baseline=inc.tolist(),trials=rows)
    def save():fit.report(o,OUT,S)
    S['parent_programs']=len(old['programs']);S['parent_work_trials']=len(old['trials']);S['saved_programs']=numbers.tolist();save();oldrows={(int(z['source']),int(z['divisor'])):z for z in old['trials']}
    for v,k in zip(F,numbers):
        for d in (1,2,4,8,16,32):
            c=np.rint(v/d).astype(np.int64)
            if c.tobytes() in seen:continue
            seen.add(c.tobytes());prior=oldrows.get((int(k),d),{})
            row=dict(program=int(k),divisor=d);rows.append(row)
            if 'independent' in prior and max(prior['independent'])>=max(inc)-1e-9:
                row['already_excluded']=prior['independent'];continue
            if 'marks' in prior and not prior['marks']['valid']:
                row['already_excluded_marks']=True;continue
            if 'geometry' in prior and max(prior['geometry'])>=1:
                row['already_excluded_geometry']=prior['geometry'];continue
            bound=prior.get('marks') or op.endpoints_after_both(c[:,nm:],parent.DEN,coeff,den,atoms,beta,ep,marks)
            row['marks']=bound
            if not bound['valid']:continue
            fields.append(c/parent.DEN);keys.append(len(rows)-1)
    active=set(range(len(fields)));best=float(max(inc));qall=np.arange(len(q));all_t=np.arange(len(fine))
    hot=np.asarray([f for a in old['trials'] for f in a['feet']]+list(old.get('work_baseline',[[],[]])[1])).reshape(-1,3)
    iq=np.array([int(np.argmin(np.linalg.norm(q-x[1:],axis=1))) for x in hot],int)
    itime=np.array([int(np.argmin(abs(fine-x[0]))) for x in hot],int)
    stg=[(np.unique(np.r_[all_t[::9],itime]),np.unique(np.r_[qall[::23],iq])),
         (np.unique(np.r_[all_t[::3],itime]),np.unique(np.r_[qall[::5],iq])),(all_t,qall)]
    for stage,(jj,ii) in enumerate(stg):
        current=np.zeros((len(fields),2));vis=np.zeros(len(fields),int)
        for j in jj:
            if not active:break
            t=float(fine[j]);st=M.state(t);_,P,b,_=st
            U=reg.rational_jets(area.jets(P),b)[:,1:3]
            n,w=op.normal_rule(U);L0=base(t)
            for i in list(active):
                a=op.interpolate(t,nodes,fields[i]);z,J=op.chart.chart(q[ii],a[:nm],kx,ky)
                L=L0@np.linalg.cholesky(np.eye(3)+np.einsum('k,kij->ij',a[nm:],op.E))
                scale=np.sqrt(beta/aff.theta(L@L.T,n,w));T=(W[ii]@J)@(M.jets(t,z,st,1)@L)*scale
                v=np.linalg.eigvalsh(T@T.swapaxes(1,2));current[i]=np.maximum(current[i],[1-v[:,0].min(),v[:,1].max()-1]);vis[i]+=1
                if max(current[i])>=best-1e-9:active.remove(i)
        for i in np.flatnonzero(vis):
            rows[keys[i]].setdefault('held_windows',[]).append([stage,int(vis[i]),len(ii),current[i].tolist()])
        S['active']=[keys[i] for i in active];save()
    gq=fit.unique_rows(np.vstack((M.g['BG'].x,fit.points((47,53),.719),fit.points((61,67),.435))))
    gb=reg.Basis(gq,*reg.SH,2);geo=np.unique(np.r_[view['geometry_times'],ts,(np.arange(163)+.351)/163]);hb=reg.Basis(fit.points((39,43)),*reg.SH,1)
    for i in sorted(active,key=lambda i:max(current[i])):
        if max(current[i])>=best-1e-9:continue
        row=rows[keys[i]];r=np.nextafter(float((arb(row['marks']['initial_diameter_upper'])/10).upper()),np.inf)
        score=np.zeros(3);cf=fields[i]
        for j,t in enumerate(geo):
            ac=op.interpolate(t,nodes,cf)[nm:];st,L,f,_=op.model_factors(M,t,area,base(t),beta,ac);_,P,b,s=st
            score=np.maximum(score,aff.contact_price(s*f*(reg.rational_jets(gb.jets(P),b)@L),r))
            if max(score)>=1:break
        row.update(geometry=score.tolist(),geometry_times=j+1);save()
        if j+1!=len(geo) or max(score)>=1:continue
        hs=[]
        for t in ts:
            v=op.interpolate(t,nodes,cf)[nm:];st,L,_,_=op.model_factors(M,t,area,base(t),beta,v);_,P,b,_=st
            T=(reg.rational_jets(hb.jets(P),b)[:,1:3]@L).reshape(39,43,2,3)
            hs.append(parent.pos.parent.coordinates(parent.pos.aff.Periods(T).H))
        row['actual_period_ranges']=np.ptp(hs,axis=0).tolist();S['selected']=keys[i];best=max(current[i])
        np.savez_compressed(o/PAR,world=old['world'],target=old['target'],knots=nodes,coefficients=np.rint(cf*parent.DEN).astype(np.int64),
            denominator=parent.DEN,xknots=kx,yknots=ky,endpoint_indices=locked)
        save()
    S['finished']=True;save();print('true remainder of the saved material-and-affine quarter world',len(fields),len(rows),len(fine),len(q),S['baseline'],S['selected'],
        (rows[S['selected']] if S['selected'] is not None else None),flush=True)


if __name__=='__main__':main()

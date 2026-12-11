"""Fit a positive material chart and a second area-normalized physical affinity to the returned quarter torus."""
import json
from pathlib import Path
import numpy as np
from flint import ctx,arb
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

import material_and_physical_shear_jet_rows as op
import reopen_the_true_two_world_quarter_and_certify_its_five_periods_and_tube as ref
from selected_positive_fraction_of_the_changed_closed_axis_torus import ID,ZIP

aff=op.aff;pos=op.pos;fit=aff.fit;reg=aff.reg
OLD='new_signed_fractional_equal_area_world_affinities_and_the_best_shared_scale.json'
FIELD='retained_signed_fractional_affinity_on_the_actual_combined_quarter_torus.npz'
OUT='fixed_tensor_after_two_anchored_material_shears_and_an_independent_equal_area_world_affinity.json'
PAR='anchored_material_and_physical_rows_on_the_selected_equal_area_affine_torus.npz'
DEN=2**36


def sparse_program(work,nodes,nw,nm,locked,allow_physical,trust,weight):
    rid=[];col=[];val=[];rhs=[]
    def add(t,co,r,gslot,initial=None):
        ix=np.flatnonzero(co)
        for j,s in pos.interpolate(float(t),nodes):
            rid.extend([len(rhs)]*len(ix));col.extend(j*nw+ix);val.extend(s*co[ix])
        if initial is not None:
            idx=np.flatnonzero(initial);rid.extend([len(rhs)]*len(idx));col.extend(idx);val.extend(initial[idx])
        rid.append(len(rhs));col.append(nw*len(nodes)+gslot);val.append(-1.);rhs.append(r)
    for t,(A,b,m,h,D,hzero) in work:
        for row,rr in zip(A,b):add(t,row,rr,0)
        for j in range(2):
            for sg in (-1,1):
                row=np.zeros(nw);row[nm:]=sg*D[j]
                initial=np.zeros(nw);initial[nm:]=-sg*work[0][1][4][j]
                add(t,row,-sg*(h[j]-hzero[j]),1,initial)
    total=nw*len(nodes);bound=[]
    for j,t in enumerate(nodes):
        for i in range(nw):
            fixed=(j in (0,len(nodes)-1) and i in locked) or (i>=nm and not allow_physical)
            rad=(trust if i<nm else 8*trust)
            bound.append((0,0) if fixed else (-rad,rad))
    c=np.r_[np.zeros(total),1.,weight]
    A=coo_matrix((val,(rid,col)),shape=(len(rhs),total+2)).tocsr()
    sol=linprog(c,A_ub=A,b_ub=rhs,bounds=[*bound,(0,None),(0,None)],method='highs')
    if not sol.success:return None,dict(status=int(sol.status),message=str(sol.message))
    field=np.rint(sol.x[:total].reshape(len(nodes),nw)*DEN).astype(np.int64)
    if np.any(field[[0,-1]][:,list(locked)]):raise ArithmeticError('actual protected endpoint')
    return field,dict(peak=sol.x[-2],period=sol.x[-1],objective=sol.fun,rows=A.shape[0],variables=A.shape[1])


def main():
    ctx.prec=179;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    read=lambda n:json.loads((p/n).read_text())
    bind=read('bound_complete_physical_parent.json');s=read(OLD);q=read(ref.OUT);ep=read(ref.REPORT)['endpoint']
    if bind['run']!=ID or bind['sha256']!=ZIP or not s['finished'] or s['selected'] is None:raise ArithmeticError('parent')
    par=s['candidates'][int(s['selected'])]
    if not par['marks']['valid'] or not q['finished']:raise ArithmeticError('complete actual parent required')
    M,v=pos.portable.load(p/ref.PAR)
    with np.load(p/FIELD) as z:
        if str(z['source'])!=s['world'] or fit.digest(M.K)!=s['world'] or str(z['target'])!=v['reference_sha']:raise ArithmeticError('physical field or frozen target')
        old=z['coefficients'].copy();kn=z['knots'].copy();di=z['atom_deltas_times_sixteen'].copy();den=int(z['denominator'])
        beta=int(z['initial_squared_numerator'])/int(z['initial_squared_denominator'])
    base=lambda t:op.physical_matrix(t,kn,old,di,den)
    real_marks=aff.endpoints(M,ep)
    points=v['price_material'];W=np.linalg.inv(np.linalg.cholesky(v['held_reference_tensor']))
    lab=sorted(set(int(j) for row in ep['signed'] for j in row['labels']))
    kx,ky,locked=op.chart.knots_and_end_indices(aff.epcheck.points((25,29)),lab);nodes=np.unique(np.r_[np.linspace(0,1,21),kn])
    nm=3*(len(kx)+len(ky));nw=nm+5;area=reg.Basis(fit.points((97,109),.437),*reg.SH,1)
    hb=reg.Basis(fit.points((25,29)),*reg.SH,1)
    qH=np.zeros(2);work=[];ts=M.ts
    # Use all 333 original knots, midpoint stations and independent samples for full acceptance below.
    when=np.unique(np.r_[nodes,ts[::4],ts[-1],v['price_times'][::8],.5*(ts[1::8]+ts[:-1:8][:len(ts[1::8])])])
    S=dict(world=s['world'],target=v['reference_sha'],starting_shape=s['selected'],protected_endpoint=par['marks'],
           material_nodes=[len(kx),len(ky)],terminal_fixed=list(map(int,locked)),clock_nodes=list(nodes),work_times=len(when),
           registered_sites=len(points),derivative_checks=[],programs=[],trials=[],selected=None,finished=False)
    save=lambda:fit.report(o,OUT,S)
    save()
    for i,t in enumerate(when):
        st,L,f,U=op.model_factors(M,t,area,base(t),beta,np.zeros(5));F=f*(M.jets(float(t),points,st,2)@L)
        n,w=op.normal_rule(U@L);A,b,m,active=op.peak_rows(F,W,points,(kx,ky),w,n,active=True)
        if i in (0,len(when)//2,len(when)-1):
            vtest=np.sin((np.arange(nw)+1)*1.71);vtest[:nm]*=.007;vtest[nm:]*=.04
            diff=op.finite_difference(M,float(t),points,area,base(t),beta,(kx,ky),vtest,active,A)
            S['derivative_checks'].append([float(t),diff]);save()
        _,P,mo,_=st;H=(reg.rational_jets(hb.jets(P),mo)[:,1:3]@L).reshape(25,29,2,3)
        h,D=pos.marked_jet(H,op.E)
        if i==0:qH=np.array(h)
        work.append((t,(A,b,m,np.asarray(h),np.asarray(D),qH)))
    proposals=[]
    for phys,trust,weight in ((False,.0008,0.),(True,.0008,.22),(True,.0016,.48),(True,.0004,.1)):
        f,info=sparse_program(work,nodes,nw,nm,locked,phys,trust,weight)
        info.update(physical=phys,trust=trust,weight=weight)
        S['programs'].append(info)
        if f is not None:proposals.append((len(S['programs'])-1,f))
        save()
    if proposals:np.savez_compressed(o/'all_actual_mixed_material_area_normalized_physical_proposals.npz',
        fields=np.stack([f for j,f in proposals]),programs=[j for j,f in proposals],knots=nodes,denominator=DEN,world=s['world'])
    test=np.unique(np.r_[when,(np.arange(123)+.419)/123])
    def price(field,grid):return op.all_spectra(M,points,W,grid,area,base,field/DEN,nodes,(kx,ky),nm,beta)
    z=np.zeros((len(nodes),nw),np.int64)
    oldscore,oldfeet=price(z,test)
    S['work_baseline']=[oldscore.tolist(),oldfeet.tolist()];save()
    candidates=[]
    for i,f in proposals:
        for power in (1,2,4,8):
            c=np.rint(f/power).astype(np.int64)
            if any(np.array_equal(c,x) for _,x in candidates):continue
            sides,feet=price(c,test)
            j=len(S['trials']);S['trials'].append(dict(source=i,divisor=power,sides=sides.tolist(),feet=feet.tolist()))
            candidates.append((j,c));save()
    fine=np.unique(np.r_[ts,(ts[1:]+ts[:-1])/2,v['price_times'],v['geometry_times'],(np.arange(119)+.316)/119,
                         (np.arange(211)+.4129)/211,(3*ts[1:]+ts[:-1])/4,(ts[1:]+3*ts[:-1])/4])
    orig,_=price(z,fine);S['independent_baseline']=orig.tolist();save()
    geo=np.unique(np.r_[v['geometry_times'],ts,(np.arange(163)+.351)/163])
    gq=fit.unique_rows(np.vstack((M.g['BG'].x,fit.points((47,53),.719),fit.points((61,67),.435))));gb=reg.Basis(gq,*reg.SH,2)
    if abs(max(orig)-max(par['error'],par['independent_error']))>5e-7:raise ArithmeticError('frozen metric replay disagrees before the new step')
    best=float(max(orig))
    for j,c in sorted(candidates,key=lambda item:max(S['trials'][item[0]]['sides'])):
        row=S['trials'][j]
        if max(row['sides'])>=max(oldscore)-1e-8:continue
        sides,feet=price(c,fine);row.update(independent=sides.tolist(),independent_feet=feet.tolist());save()
        if max(sides)>=best-1e-8:continue
        bound=op.endpoints_after_both(c[:,nm:],DEN,old,den,di,beta,ep,real_marks)
        row['marks']=bound;save()
        if not bound['valid']:continue
        rg=float(arb(bound['initial_diameter_upper']))/10
        contact=np.zeros(3);charges=[];cf=c/DEN
        for t in geo:
            ac=op.interpolate(float(t),nodes,cf)[nm:];st,L,f,U=op.model_factors(M,t,area,base(t),beta,ac)
            _,P,mo,a=st;F=a*f*(reg.rational_jets(gb.jets(P),mo)@L)
            contact=np.maximum(contact,aff.contact_price(F,rg));charges.append(float(t))
            if max(contact)>=1:break
        row.update(geometry=contact.tolist(),geometry_times=len(charges),geometry_sites=len(gq));save()
        if len(charges)!=len(geo) or max(contact)>=1:continue
        hh=[]
        hbf=reg.Basis(fit.points((39,43)),*reg.SH,1)
        for t in ts:
            ac=op.interpolate(float(t),nodes,cf)[nm:];st,L,f,U=op.model_factors(M,t,area,base(t),beta,ac)
            _,P,mo,_=st;H=(reg.rational_jets(hbf.jets(P),mo)[:,1:3]@L).reshape(39,43,2,3)
            hh.append(pos.parent.coordinates(pos.aff.Periods(H).H))
        span=np.ptp(hh,axis=0);row['actual_period_ranges']=span.tolist()
        S['selected']=j;best=float(max(sides))
        np.savez_compressed(o/PAR,world=s['world'],target=v['reference_sha'],knots=nodes,coefficients=c,denominator=DEN,
            xknots=kx,yknots=ky,fixed_endpoint_indices=locked,physical_atoms=op.E,coefficient_parent_sha=ZIP,
            endpoint_signed=bound['signed'],baseline_affine_return=s['selected'])
        save()
    S['finished']=True;save()
    print('changed whole physical and material torus',dict(selected=S['selected'],baseline=S['independent_baseline'],
        attained=None if S['selected'] is None else S['trials'][S['selected']],endpoint=S['protected_endpoint']),flush=True)

if __name__=='__main__':main()

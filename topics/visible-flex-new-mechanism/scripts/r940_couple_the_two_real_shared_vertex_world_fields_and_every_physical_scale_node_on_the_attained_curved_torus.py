"""Mix saved integrable shared-node fields and optimize one positive squared inverse scale over every curved arc."""
import inspect
import json
from pathlib import Path

import numpy as np
from flint import arb,ctx
from scipy.optimize import linprog

import update_shared_actual_curved_vertices as nodes
from selected_shared_physical_node_fields import ID, ZIP

p0=nodes.parent;gram=nodes.gram;fit=nodes.fit
OUT='a_common_clock_and_a_true_convex_combination_of_the_returned_shared_torus_node_fields.json'
PAR='one_changing_closed_torus_with_its_shared_physical_disk_coefficients_and_optimized_complete_scale_clock.npz'
WD=2**25


def setup():
    src=inspect.getsource(nodes.main).split('    ranking=[]')[0]
    if 'complete corrected' in src or not src.endswith('\n'):raise ArithmeticError('changed section recovery')
    src+='    return record,rec,row,seq,n,q,qg,qh,L,W,G,H,H0,term,qt,qden,r,old_diam,g,hshape\n'
    env={**nodes.__dict__,'ID':ID,'ZIP':ZIP}
    exec(compile(src,'reopen-only-the-selected-registered-curved-arc-data','exec'),env)
    return env['main']()


def controls(curve,a,b):
    x,y,z=curve.controls(a,b);z0=gram.symprod
    return np.stack((z0(x,x),z0(x,y),(z0(x,z)+2*z0(y,y))/3,z0(y,z),z0(z,z)))


def training(W,U,coeff,eta,ix,div,amplitude):
    base=[];linear=[];quad=[]
    for k,src in enumerate(W):
        local=gram.Curve(src.left[ix],src.left[ix],src.left[ix]+src.delta[ix],0.);local.bend=src.bend[ix]
        fields=[]
        for C,a in zip(coeff,eta):
            left=U[ix]@C[k]
            if k==0:left=left+a*local.left
            right=U[ix]@C[k+1]
            dc=gram.Curve(amplitude*left,amplitude*left,amplitude*right,0.)
            dc.bend=np.zeros_like(dc.bend);fields.append(dc)
        for j in range(div):
            a=j/div;b=(j+1)/div
            B=controls(local,a,b);base.append(B)
            ls=[];qs=[]
            for d in fields:
                Q=controls(d,a,b);both=gram.Curve(local.left+d.left,local.left,local.left+local.delta+d.left+d.delta,0.)
                both.bend=local.bend
                ls.append(controls(both,a,b)-B-Q);qs.append(Q)
            linear.append(np.asarray(ls));quad.append(np.asarray(qs))
    base=np.asarray(base);linear=np.moveaxis(np.asarray(linear),1,0);quad=np.moveaxis(np.asarray(quad),1,0)
    # The pointwise convex upper and tangent lower hold as polynomial inequalities
    # in actual time. Bernstein-elevate those bounds, with the same weights at every site.
    return base,np.concatenate((linear,-linear)),np.concatenate((linear+quad,-linear+quad))


def exchange(B,lo,hi,old_clock,epsilon):
    d=len(lo);cells=len(B);n=d+cells+2;w=np.zeros(d);q=old_clock.copy();constraints=[];rhs=[]
    v=np.zeros(n);v[:d]=1;constraints.append(v);rhs.append(1.)
    lower=np.minimum(old_clock*.86,old_clock-.018);upper=np.maximum(old_clock*1.14,old_clock+.018)
    bounds=[(0.,1.)]*d+[(float(x),float(y)) for x,y in zip(lower,upper)]+[(-.3,.20)]
    bounds[d]=(1.,1.);bounds[d+cells]=(float(old_clock[-1]),float(old_clock[-1]))
    history=[];vectors=[]
    for _ in range(12):
        for j in range(cells):
            for k in range(5):
                z=k/4;c=(1-z)*q[j]+z*q[j+1]
                for sign,A,a in ((1,hi,1+epsilon),(-1,lo,1-epsilon)):
                    M=B[j,k]+np.tensordot(w,A[:,j,k],axes=1)
                    ev,V=np.linalg.eigh(sign*M);vv=V[:,:,-1]
                    bad=ev[:,-1]-sign*a*c
                    for i in np.argsort(bad)[-2:]:
                        u=vv[i];r=np.zeros(n);r[:d]=sign*np.einsum('a,jab,b->j',u,A[:,j,k,i],u)
                        r[d+j]=-sign*a*(1-z);r[d+j+1]=-sign*a*z;r[-1]=1.
                        constraints.append(r);rhs.append(-sign*float(u@B[j,k,i]@u))
        obj=np.zeros(n);obj[:d]=5.e-7;obj[-1]=-1
        x=linprog(obj,A_ub=np.asarray(constraints),b_ub=rhs,bounds=bounds,method='highs')
        if not x.success:break
        nw=x.x[:d];nq=x.x[d:-1]
        history.append(float(x.x[-1]));vectors.append(nw.copy())
        if max(abs(nw-w).max(),abs(nq-q).max())<2.e-6:break
        w=nw;q=nq
    return vectors,history


def main():
    ctx.prec=185;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    read=lambda n:json.loads((p/n).read_text())
    rec0=read(nodes.OUT)
    if not rec0['finished'] or rec0['selected']!=-1:raise ArithmeticError('different retained shared-node study')
    record,rec,row,seq,n,q,qg,qh,L,W,G,H,H0,term,oldq,qd,r,diam,g,hshape=setup()
    with np.load(p/nodes.PAR) as a:
        centers=a['centers'];radii=a['radii'];banks=a['data'];eta=a['initial_similarity_ticks']
        den=int(a['denominator']);allowed=a['terminal_allowed'].astype(bool)
        if int(a['selected'])!=-1 or not np.array_equal(a['scale_ticks'],oldq):raise ArithmeticError('different physical bank')
    unique=[]
    for i in range(len(banks)):
        if not any(np.array_equal(banks[i],banks[j]) and eta[i]==eta[j] for j in unique):unique.append(i)
    banks=banks[unique];eta=eta[unique];nb=len(banks)
    if np.any(banks[:,0]) or np.any(banks[:,-1,~np.repeat(allowed,3)]):raise ArithmeticError('terminal or initial material constraints')
    coeff=banks/den;eta=eta/den
    U=L@nodes.shape(q,centers,radii)[:,1:3];V=nodes.shape(qg,centers,radii);Z=nodes.shape(qh,centers,radii)[:,1:3]
    hot=[]
    for c in W:
        for t in np.linspace(0.,1.,17):
            T=c.at(t);e=np.linalg.eigvalsh(T@T.swapaxes(1,2));hot.extend(np.argsort(e[:,0])[:6]);hot.extend(np.argsort(e[:,1])[-6:])
    ix=np.unique(np.r_[np.arange(0,len(q),max(1,len(q)//403)),hot]).astype(int)
    base=rec0['rows'][0]['all_time_material_site_upper']
    S=dict(source=rec0['source'],target=rec0['target'],baseline=base,unique_banks=unique,
           training_sites=len(ix),histories=[],prices=[],selected=None,finished=False)
    def save():fit.report(out,OUT,S)
    save();vecs=[np.zeros(nb,dtype=np.int64)]
    # The zero mixture also releases the common scale clock; it gives the actual
    # comparison needed to distinguish a physical improvement from a clock improvement.
    for amplitude in (.125,.375):
        div=4
        B,lo,hi=training(W,U,coeff,eta,ix,div,amplitude)
        initial=np.interp(np.linspace(0,n,n*div+1),np.linspace(0,n,len(oldq)),oldq/qd)
        w,h=exchange(B,lo,hi,initial,base)
        S['histories'].append(dict(amplitude=amplitude,margins=h));save()
        for v in w[-3:]:
            gains=(v[:nb]-v[nb:])*amplitude
            for factor in (1.,.375):
                ticks=np.rint(WD*factor*gains).astype(np.int64)
                if not any(np.array_equal(ticks,z) for z in vecs):vecs.append(ticks)
    for j in range(nb):
        for sign in (-1,1):
            x=np.zeros(nb,dtype=np.int64);x[j]=sign*(WD//32)
            if not any(np.array_equal(x,z) for z in vecs):vecs.append(x)
    saved={};score=base
    for idx,ticks in enumerate(vecs):
        gain=ticks/WD;C=np.tensordot(gain,coeff,axes=1)
        dt=sum(int(x)*int(y) for x,y in zip(ticks,np.rint(eta*den).astype(np.int64)))
        u=arb(WD*den+dt)/(WD*den);ini=dt/(WD*den)
        ranges=[];observed=[];div=16
        # All term centers are dyadic. Use interval arithmetic for the terminal
        # displacement of the combined fields before comparing the unmarked motion.
        cost=arb(0)
        for k in range(C.shape[1]):
            xyz=[sum(int(t)*int(B[-1,k,a]) for t,B in zip(ticks,banks)) for a in range(3)]
            cost+=arb(float(radii[k//3]))**2*arb(sum(z*z for z in xyz)).sqrt()/(WD*den)
        for k in range(n):
            bc=nodes.candidate(W,k,U,C,ini);m,v=gram.windows(bc,div);ranges.extend(m);observed.extend(v[:-1])
        observed.append(v[-1]);bounds=np.array(ranges);obs=np.array(observed)
        def admits(lo,hi):
            m,e=term.price(lo/u,hi/u)
            return min(m)>arb(3)/10 and u*e-hi*cost>0
        endscale=(arb(qd)/int(oldq[-1])).sqrt()
        if not admits(endscale,endscale):
            S['prices'].append(dict(ticks=ticks.tolist(),terminal=False));save();continue
        ends=[]
        for factor in (.87,1.13):
            a,b=1.,factor
            for _ in range(16):
                z=.5*(a+b)
                if admits(min(1.,z)*endscale,max(1.,z)*endscale):a=z
                else:b=z
            ends.append(a)
        win=(np.nextafter(float((1/(ends[1]*endscale)**2).upper()),np.inf),
             np.nextafter(float((1/(ends[0]*endscale)**2).lower()),-np.inf))
        # Obtain a true candidate metric window before paying for the two-foot scan.
        best=gram.optimize(bounds,obs,min(.99,score+1.e-6),None,win)
        val=best.get('all_time_site_upper',np.inf)
        pr=dict(ticks=ticks.tolist(),trial=idx,metric_floor=best.get('necessary_sample_floor'),metric_clock_upper=None if not np.isfinite(val) else val)
        S['prices'].append(pr);save()
        if val>=score-1.e-9:continue
        contacts=[]
        for k in range(n):
            curve=nodes.candidate(G,k,V,C,ini)
            for j in range(2*div):contacts.append(p0.sections.geometry(curve.at(j/(2*div)),r*(1+ini),g['fun']))
        contacts.append(p0.sections.geometry(curve.at(1.),r*(1+ini),g['fun']))
        result=gram.optimize(bounds,obs,min(.99,score+1.e-6),np.array(contacts),win)
        v=result.get('all_time_site_upper',np.inf)
        if v>=score-1.e-9 or max(result['finite_geometry'])>=1.:continue
        final=(arb(result['denominator'])/int(result['q_ticks'][-1])).sqrt()
        marks,image=term.price(final/u,final/u);image=(u*image-final*cost).lower()
        if min(marks)<=arb(3)/10 or image<=0:continue
        hprice=0.
        for k in range(n):
            curve=nodes.candidate(H,k,Z,C,ini)
            for j in range(2*div+1):
                if k and not j:continue
                Ph=nodes.phys.Periods(curve.at(j/(2*div)).reshape(*hshape,2,3))
                hprice=max(hprice,float(fit.distances(Ph.H[None],H0)[0]))
        pr.update(actual_upper=v,scale_ticks=result['q_ticks'],scale_denominator=result['denominator'],actual_H=hprice,
            finite_geometry=result['finite_geometry'],sampled=result['sampled_sides'],initial_similarity=str(u),
            signed=list(map(str,marks)),image=str(image),diameter=str((u*diam).upper()))
        score=v;S['selected']=idx;saved.update(gain_ticks=ticks,scale_ticks=np.asarray(result['q_ticks'],np.int64));save()
    S['finished']=True;save()
    np.savez_compressed(out/PAR,source=rec0['source'],target=rec0['target'],gain_denominator=WD,saved_bank_indices=unique,
        marked_physical_source_denominator=den,selected=-1 if S['selected'] is None else S['selected'],**saved)
    print('physical field and shared scale mixture on all attained curved torus arcs',S,flush=True)


if __name__=='__main__':main()

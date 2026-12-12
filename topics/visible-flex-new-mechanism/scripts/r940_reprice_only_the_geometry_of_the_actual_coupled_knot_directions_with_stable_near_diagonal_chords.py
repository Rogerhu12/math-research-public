"""Recover the actual two stored fields, retain their full spectral and Hodge prices and re-evaluate their normal chords."""
from fractions import Fraction
from math import isqrt
from pathlib import Path
import json
import numpy as np
from direct_accepted_dyadic_world_and_protected_controls import repair,parent,previous,load_world
import attained_two_direction_solver as core
from stable_dyadic_normal_chords import StableChords

OUT=core.OUT
RUN=48922083814
ZIP='a817f4cbcf38b103c65239f064951c643dfa1f720ce4b7cbabf35605482322d1'


def rational_price(K,tk,t,q,detail,r,den):
    # The certification uses the literal dyadic feet and exact rational time interpolation.
    j,_=core.repair.at(t,tk);a,b=map(lambda s:Fraction(float(s)),tk[j:j+2]);w=(Fraction(float(t))-a)/(b-a)
    cert=parent.cert;cert.DEN=den
    def jet(site,i=0,k=0):return [(1-w)*x+w*y for x,y in zip(cert.exact_point(K[j],site,i,k),cert.exact_point(K[j+1],site,i,k))]
    kind,i,data=detail;site=q[i]
    T=[jet(site,1,0),jet(site,0,1)];N=[T[0][(h+1)%3]*T[1][(h+2)%3]-T[0][(h+2)%3]*T[1][(h+1)%3] for h in range(3)]
    dot=lambda x,y:sum(a*b for a,b in zip(x,y))
    rec=dict(kind=kind,t=float(t),q=list(map(float,site)))
    if kind=='chord':
        j2,sg=data;other=q[j2];d=[y-x for x,y in zip(jet(site),jet(other))]
        num=2*r*sg*dot(N,d);ss=dot(N,N)*dot(d,d)**2;rec.update(other=list(map(float,other)),sign=int(sg))
    else:
        v=np.asarray(data,float);v/=np.linalg.norm(v);u=[Fraction(int(x),2**30) for x in np.rint(v*2**30)]
        h=[jet(site,2,0),jet(site,1,1),jet(site,0,2)]
        dv=[u[0]*x+u[1]*y for x,y in zip(*T)]
        d2=[u[0]**2*x+2*u[0]*u[1]*y+u[1]**2*z for x,y,z in zip(*h)]
        num=r*abs(dot(N,d2));ss=dot(N,N)*dot(dv,dv)**2;rec['integer_direction']=[int(x*2**30) for x in u]
    if not ss>0:raise ValueError('singular exact geometric witness')
    e=num**2/ss;unit=10**11;k=isqrt(e.numerator*unit**2//e.denominator)
    rec['interval_numerators']=[k,k+1] if num>=0 else [-k-1,-k];rec['denominator']=unit
    return rec


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    K,tk,ep,mask,pick,ref=load_world(p,core.ID,core.ZIP);den=core.DEN
    S=json.loads((p/'unchanged_physical_and_period_prices_with_direct_normal_chords.json').read_text())
    if (S['source'],S['reference'],S['selected_parent'],S['source_zip'],S['finished'])!=(core.ID,ref,pick,core.ZIP,True):
        raise ValueError('wrong historical prices')
    if len(S['trials'])!=11 or S['selected_fixed'] is not None or S['selected_own'] is not None:raise ValueError('unexpected historical selections')
    fields=[]
    for i in range(2):
        with np.load(p/('all_coupled_knot_direction_%d.npz'%i),allow_pickle=False) as z:
            if int(z['source'])!=core.ID or int(z['denominator'])!=den or not np.array_equal(z['times'],tk):raise ValueError('unrelated physical direction')
            fields.append(z['field'].copy())
    wr=json.loads((p/'continuous_focal_and_double_normal_audit_of_the_attained_second_torus.json').read_text())
    seen=set();carried=[]
    for rec in sorted(wr['witnesses'],key=lambda a:-a['price']):
        key=(rec['knot'],rec['kind'],rec.get('sign',0))
        if key not in seen:seen.add(key);carried.append(rec)
        if len(carried)>=96:break
    v=parent.points;q=np.unique(np.vstack([v((47,53),.413),v((39,47),.827),v((61,67),.393),v((59,65),.817),v((53,59),.238),
                                         [x['q'] for x in carried],[x['other'] for x in carried if 'other' in x]]),axis=0)
    gt=np.unique(np.r_[tk,(tk[:-1]+tk[1:])/2,(np.arange(97)+.671)/97,(np.arange(109)+.831)/109])
    if [len(gt),len(q)]!=S['grid'][2:]:raise ValueError('different physical geometry footprints')
    # Evaluate each geometric material site once modulo its two periods.
    q=np.unique(q%1,axis=0);B=parent.geom.Basis(q,*core.SH,2);check=StableChords(q)
    S.update(previous_price_run=RUN,previous_price_zip=ZIP,stable_geometry_grid=[len(gt),len(q)],
             near_ordered_pairs=len(check.pairs),geometry_rows_closed=[],finished=False,evaluated=[])
    save=lambda:(out/OUT).write_text(json.dumps(S));save()
    best=[np.inf,np.inf];selected=[None,None];base=np.max(S['trials'][0]['spectrum'],axis=1)
    qmap={tuple(v):i for i,v in enumerate(q)}
    for h,tr in enumerate(S['trials']):
        ix,n=tr['key'];Y,nd=(K,den) if ix<0 else (K*256+int(n)*fields[ix].astype(np.int64),den*256)
        end=tr['endpoint'];r=Fraction(*end['D_rational'])/10
        tr['historical_direct_geometry']=tr['geometry'];bad=tr.get('focal_or_chord_failure')
        if bad and bad['kind']=='chord':
            i=qmap[tuple(np.asarray(bad['point'])%1)];j=qmap[tuple(np.asarray(bad['other'])%1)]
            tr['exact_former_worst_chord']=rational_price(Y,tk,bad['time'],q,('chord',i,(j,bad['sign'])),r,nd)
        # A large previous focal excess was already evaluated from two actual derivatives; certify that one site separately.
        cache={};peak=np.zeros(3);where=[None]*3;raw=np.full(2,-np.inf);oldpair=[None]*2
        repair.DEN=parent.cert.DEN=nd
        for t in gt:
            F=repair.packet(Y,t,tk,B,cache);j,w=repair.at(t,tk)
            coeff=((1-w)*Y[j]+w*Y[j+1])/nd
            val,hit,old,stats=check.price(F,coeff,np.nextafter(float(r),np.inf))
            for k in range(3):
                if val[k]>peak[k]:peak[k]=val[k];where[k]=(t,hit[k])
            for k in range(2):
                if old[k]>raw[k]:raw[k]=old[k];oldpair[k]=[float(t),stats[k]]
        carried_peak,fail=core.price_carried_points(Y,tk,carried,end,nd)
        tr.update(geometry=np.maximum(peak,carried_peak).tolist(),direct_nearest_three_max=raw.tolist(),direct_worst_details=oldpair,
                  stable_witnesses=[rational_price(Y,tk,t,q,d,r,nd) for t,d in where],carried_exact_overloads=fail)
        peaks=np.max(tr['spectrum'],axis=1)
        if h and end['valid'] and max(tr['geometry'])<1 and not fail:
            for k in range(2):
                if peaks[k]<min(best[k],base[k]-1e-9):
                    best[k]=peaks[k];selected[k]=h
                    dest=core.PAR if k else 'retained_all_knot_world_against_the_unchanged_parent_initial_metric.npz'
                    np.savez_compressed(out/dest,controls=Y,times=tk,denominator=nd,source=core.ID,choice=h,ref=ref)
        S['evaluated'].append(h);S['geometry_rows_closed'].append(h)
        S.update(selected_fixed=selected[0],selected_own=selected[1]);save()
        print('stable true two-jet normal chord world',h,peaks.tolist(),tr['geometry'],selected,
              'old exact',tr.get('exact_former_worst_chord'),'stable extrema',tr['stable_witnesses'],flush=True)
    S.update(finished=True,closed_checkpoint=True);save()


if __name__=='__main__':main()

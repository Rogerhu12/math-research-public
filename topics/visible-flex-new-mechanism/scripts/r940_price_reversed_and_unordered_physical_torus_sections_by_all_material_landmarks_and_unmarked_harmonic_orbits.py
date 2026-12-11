"""Compare actual joined torus subpaths in both directions; certify image separation without a diameter ordering."""
import json
from itertools import product
from pathlib import Path

import numpy as np
from flint import arb, ctx
from scipy.linalg import eigh

import true_physical_subinterval_with_both_material_ports as scan
import scale_the_actual_static_start_and_the_certified_physical_subpath as ramp
from selected_measured_physical_subinterval import ID, ZIP

end=scan.end
reg=scan.reg
fit=scan.fit
four=scan.four
energy=scan.directed
OUT='new_physical_subpaths_of_the_certified_joined_torus_with_both_diameter_orders_and_unmarked_period_orbits.json'
PAR='a_selected_physical_and_registered_time_arc_with_two_actual_signed_witnesses_at_new_endpoints.npz'


def chord_weights(a,bs,seeds,sign):
    """A feasible mass on all protected marks, independently for every actual terminal section."""
    J,N=bs.shape[:2]
    best=np.zeros(J);bestw=np.zeros((J,N))
    for seed in seeds:
        w=np.broadcast_to(seed,(J,N)).copy()
        for k in range(28):
            ca=w@a;cb=np.einsum('jn,jnd->jd',w,bs)
            x=a[None]-ca[:,None];y=bs-cb[:,None]
            cov=np.einsum('jni,jn,jnk->jik',x,w,y)
            u,s,v=np.linalg.svd(cov)
            u[:,:,-1]*=(sign*np.linalg.det(u@v))[:,None]
            e=np.sum((x@(u@v)-y)**2,axis=2)
            obj=np.sum(w*e,axis=1);good=obj>best
            best[good]=obj[good];bestw[good]=w[good]
            z=np.argmax(e,axis=1);step=2/(k+4)
            w*=1-step;w[np.arange(J),z]+=step
    return np.sqrt(np.maximum(0,best)),bestw


def orbit(A,B):
    """Every integer change of generators includes one of these two primitive column vectors."""
    trace=(A[0]+A[2]).upper()
    # det H_A=1 and H_A<=A imply H_A >= I/trace(A).
    # If P^T H_A P<=2H_B, its column j has squared norm <=2 trace(A) B_jj.
    col=[]
    for M in (B[0],B[2]):
        cap=(2*trace*M.upper()).upper()
        bound=int(np.ceil(float(cap.sqrt().upper())))+1
        if not arb(bound)**2>cap:raise ArithmeticError('integer column exhaustion')
        col.append([(x,y) for x,y in product(range(-bound,bound+1),repeat=2)
                    if np.gcd(x,y)==1 and not arb(x*x+y*y)>cap])
    candidates=0;least=None;ambiguous=[]
    for (a,b),(c,d) in product(*col):
        if abs(a*d-b*c)!=1:continue
        candidates+=1
        # This matrix is another trial upper; its determinant is unchanged.
        X=[energy.Q(A,(a,b)),a*c*A[0]+(a*d+b*c)*A[1]+b*d*A[2],energy.Q(A,(c,d))]
        ratio,_=energy.distance(X,B)
        def mid(T):
            x,y,z=[float(v.mid()) for v in T]
            return np.array([[x,y],[y,z]])
        _,vec=eigh(mid(X),mid(B))
        for v in [*vec.T,(1,0),(0,1),(1,1),(1,-1)]:
            u=np.rint(2**16*np.asarray(v)/np.linalg.norm(v)).astype(int).tolist()
            for C,D in ((X,B),(B,X)):
                # lower ratio for this direction is sufficient.
                lhs,_=energy.ratio(C,D,u)
                ratio=max(ratio,lhs)
        least=ratio if least is None else min(least,ratio)
        if not ratio>1:ambiguous.append([a,b,c,d])
    gap=arb(2) if least is None else min(least,arb(2))
    return dict(primitive_columns=list(map(len,col)),integer_matrices=candidates,
                all_classes_ratio_lower=str(gap.lower()),
                unresolved=ambiguous,not_congruent=len(ambiguous)==0)


def main():
    ctx.prec=187;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    read=lambda name:json.loads((p/name).read_text())
    bound=read('bound_complete_physical_parent.json');prior=read(scan.OUT)
    if bound['run']!=ID or bound['sha256']!=ZIP or not prior['finished']:
        raise ArithmeticError('different returned original subinterval calculation')
    parent=read(scan.REC);ep=read(scan.EP)['unchanged_endpoint_proof']
    chosen=parent['trials'][parent['selected']]
    model,view=scan.curved.load(p/scan.PRE);K,ts,g=model.K,model.ts,model.g
    if fit.digest(K)!=chosen['world'] or chosen['all_tube_slabs']!=332 or model.extra_pole is not None:
        raise ArithmeticError('different certified geometry')
    labels=np.asarray(g['locks'].labels,int);qs=end.points((25,29));v=qs[labels]
    n=len(ts);qg=fit.points((37,43),.273);bg=reg.Basis(qg,*reg.SH,1)
    shape=(25,29);bh=reg.Basis(fit.points(shape),*reg.SH,1)
    bases=[]
    for t in (0.,1.):
        c=fit.context_at(g,ts,t,model.layers)
        z,J,_=model.material(v,t,c);bases.append(reg.Basis(z,*reg.SH,1))
    xyz=[[],[]];diam=[];edges=[];h=[]
    for i,t in enumerate(ts):
        _,P,b,s=model.state(float(t))
        for a,B in zip(xyz,bases):a.append(s*reg.rational_jets(B.jets(P),b)[:,0])
        D,inds=scan.chord(s*reg.rational_jets(bg.jets(P),b)[:,0]);diam.append(D);edges.append(inds)
        h.append(scan.Periods(bh.jets(P)[:,1:3].reshape(*shape,2,3)).H)
    xyz=np.asarray(xyz);diam=np.asarray(diam);h=np.asarray(h);h/=np.sqrt(np.linalg.det(h))[:,None,None]
    dist=np.arccosh(np.maximum(1.,np.einsum('iab,jba->ij',np.linalg.inv(h),h)/2));width=np.zeros_like(dist)
    for i in range(n):
        for j in range(i+1,n):width[i,j]=max(width[i,j-1],dist[j,i:j].max())
    seed=[]
    for b in ep['signed']:
        w=np.zeros(len(labels));w[[g['locks'].labels.index(z) for z in b['labels']]]=b['weights'];seed.append(w/w.sum())
    # Material and physical time intervals are independent. A constant positive material
    # diffeomorphism is legal too. The raw physical image is always changing on i != j.
    # All pairs from each chosen initial knot are tested, including smaller terminal diameters.
    initials=np.unique(np.r_[0,1,2,3,4,np.arange(0,n,11),np.arange(n-7,n)]).astype(int)
    pool=[]
    for i in initials:
        for l,m in product((0,1),repeat=2):
            val=[chord_weights(xyz[l,i],xyz[m],[s,np.full(len(labels),1/len(labels))],sign)[0]
                 for s,sign in zip(seed,(1,-1))]
            sc=np.minimum(*val)/diam[i]
            for j in np.flatnonzero(sc>.290):
                # Cases 0->332 under the original ports and 1->332 under those ports have already been priced.
                if i==j or l==0 and m==1 and j==n-1 and i in (0,1):continue
                pool.append((i,int(j),l,m,float(sc[j]),float(width[min(i,j),max(i,j)])))
    S=dict(source=chosen['world'],search_initials=initials.tolist(),protected_labels=labels.tolist(),
           physical_knots=n,screened_pairs=len(initials)*(n-1)*4,nominations=len(pool),trials=[],selected=None,finished=False)
    def save():fit.report(out,OUT,S)
    save()
    if not pool:
        S['finished']=True;save();print('no alternative endpoint reached the protected marker nomination',flush=True);return
    chosen_rows=[]
    def nominate(seq,cap):
        count=0
        for a in seq:
            i,j,l,m,score,w=a
            if any(l==b[2] and m==b[3] and abs(i-b[0])+abs(j-b[1])<=7 for b in chosen_rows):continue
            chosen_rows.append(a);count+=1
            if count>=cap:return
    nominate(sorted((a for a in pool if a[0]==0),key=lambda z:(z[5],-z[4])),4)
    nominate(sorted((a for a in pool if diam[a[0]]<=diam[0]*1.001),key=lambda z:(z[5],-z[4])),4)
    nominate(sorted(pool,key=lambda z:(-z[4],z[5])),3)
    nominate(sorted(pool,key=lambda z:(z[5],-z[4])),4)
    dg=arb(read('prior_true_initial_cage_for_the_second_torus.json')['raw_cap'])
    aa0=list(map(arb,ep['raw_area'][0]));scale0=list(map(arb,ep['physical_s0']))
    astar=[(aa0[0]*scale0[0]**2).lower(),(aa0[1]*scale0[1]**2).upper()]
    chart=g['chart'];C=g['c'];cache={};dcache={0:dg};mcache={}
    mats=[[v[k] for v in chart['layers']]+[C['chart'][g['ix']][k]] for k in (0,-1)]
    dens=[int(chart['denominator'])]*len(chart['layers'])+[int(C['chart_denominator'])]
    def bounds(i):
        if i not in cache:
            u,b=scan.exact_pole(ts[i],g['maps'])
            cache[i]=(u,b,aa0 if i==0 else end.endpoint_area(K[i],b))
        return cache[i]
    def cage(i):
        if i not in dcache:dcache[i]=end.initial_cap(K[i],bounds(i)[1])[0]
        return dcache[i]
    def marks(i,s):
        if (i,s) not in mcache:
            b=bounds(i)[0];k=0 if s==0 else -1
            mcache[i,s]=[end.transformed(end.mapped_endpoint(K[i],qs[z],mats[s],dens,g['f']['registered_shift'][k]),b) for z in labels]
        return mcache[i,s]
    def chord(i):
        q0,q1=edges[i];b=bounds(i)[0]
        v=np.array(end.transformed(end.at(K[i],qg[q0],reg.DEN),b),object)-np.array(end.transformed(end.at(K[i],qg[q1],reg.DEN),b),object)
        return (v@v).sqrt().lower()
    eligible=[]
    for i,j,l,m,score,spread in chosen_rows:
        D=cage(i);aj=bounds(j)[2];ai=bounds(i)[2];xl=(ai[0]/aj[1]).sqrt().lower();xu=(ai[1]/aj[0]).sqrt().upper()
        A=marks(i,l);B=marks(j,m);ma=xyz[l,i];mb=xyz[m,j]
        sign_bounds=[];weights=[]
        for sign,w in zip((1,-1),seed):
            ticks=ramp.best_weights(ma,mb,sign,w);nz=np.flatnonzero(ticks);weights.append(ticks.tolist())
            E,F,T=end.quadratic([A[v] for v in nz],[B[v] for v in nz],dict(labels=list(range(len(nz))),
                      sign=sign,weights=(ticks[nz]/ramp.WDEN).tolist()))
            if not F>0:raise ArithmeticError('degenerate signed terminal variance')
            val=E-T*T/F
            if T/F<xl:val=E+F*xl**2-2*T*xl
            if T/F>xu:val=E+F*xu**2-2*T*xu
            sign_bounds.append((val.sqrt()/D).lower() if val>0 else arb(0))
        s0=(astar[0]/ai[1]).sqrt().lower();s1=(astar[1]/ai[0]).sqrt().upper()
        pos=(s0*(xl*chord(j)-D)/2).lower()
        neg=(s0*(chord(i)-xu*cage(j))/2).lower()
        transfer=i==0 or D/ai[0].sqrt()<=dg/aa0[1].sqrt()
        a=dict(physical=[i,j],material=[l,m],rough_score=score,rough_marked_span=spread,
               weights=weights,signed=list(map(str,sign_bounds)),own_diameter=str((s1*D).upper()),
               diameter_image=str(max(arb(0),pos,neg)),tube_transfer=bool(transfer))
        S['trials'].append(a)
        if min(sign_bounds)>arb(3)/10:eligible.append(a)
        save()
    known=dict(zip(parent['four_marked_knots'],[*parent['common_three_measures'],chosen['terminal_measure']]))
    mats_H={int(k):list(map(arb,v)) for k,v in known.items()}
    selected=sorted(eligible,key=lambda r:(not r['tube_transfer'],r['rough_marked_span']))[:4]
    missing=sorted(set(k for x in selected for k in x['physical'])-set(mats_H))
    if missing:
        E,t=energy.integrate([K[k] for k in missing],out);mats_H.update(zip(missing,E))
        S['new_period_work']=dict(zip(map(str,missing),t))
    S['new_trial_matrices']={str(k):list(map(str,mats_H[k])) for k in missing}
    tr=ep['diameter_tree']
    old_chord=(arb(int(tr['sq'])).sqrt()/2**24-2*arb(float(tr['rounding']))).lower()
    tube_radius=(old_chord*scale0[0]/10).lower()
    if not tube_radius>0:raise ArithmeticError('missing positive uniform reach witness')
    success=[]
    for a in selected:
        i,j=a['physical'];o=orbit(mats_H[i],mats_H[j]);a['unmarked_period_orbit']=o
        # Both physical endpoints belong to the original rigorously covered family.
        # A closest-point identification for image distance d<R would have
        # dilation <= (1+x)/(1-x)/sqrt(1-2x(1+1/(1-x))), x=d/R, for x<=1/16.
        gap=arb(o['all_classes_ratio_lower']);a0,b0=0,2**25
        while b0-a0>1:
            k=(a0+b0)//2;x=arb(k)/2**29
            den=1-2*x*(1+1/(1-x))
            if den>0 and (1+x)/((1-x)*den.sqrt())<gap:a0=k
            else:b0=k
        a['hodge_image_distance']=str((tube_radius*a0/2**29).lower())
        save()
        if a['tube_transfer'] and (arb(a['diameter_image'])>0 or a['unmarked_period_orbit']['not_congruent']):success.append(a)
    for a in success[:2]:
        i,j=a['physical'];l,m=a['material'];q=view['price_material'];H=view['held_reference_tensor']
        L=np.linalg.inv(np.linalg.cholesky(H))
        def coframe(t):
            tp=float(np.clip(ts[i]+t*(ts[j]-ts[i]),0.,1.));tc=l+t*(m-l)
            c=fit.context_at(g,ts,tc,model.layers);z,J,_=model.material(q,tc,c)
            _,P,b,s=model.state(tp)
            return s*(J@reg.rational_jets(reg.Basis(z,*reg.SH,1).jets(P),b)[:,1:3])
        E0=coframe(0.);W=np.linalg.inv(np.linalg.cholesky(E0@E0.swapaxes(1,2)))
        times=np.unique(np.clip(np.r_[np.linspace(0.,1.,129),view['price_times'],
                       (ts[min(i,j):max(i,j)+1]-ts[i])/(ts[j]-ts[i])],0.,1.))
        eps=np.zeros((2,2))
        for t in times:
            T=coframe(float(t));eps=np.maximum(eps,[scan.curved.saved.spectral(T,x)[0] for x in (L,W)])
        a.update(fixed_and_induced=eps.tolist(),held_size=[len(times),len(q)])
        save()
    tested=[x for x in success if 'fixed_and_induced' in x]
    if tested:
        win=min(tested,key=lambda x:max(x['fixed_and_induced'][0]));S['selected']=[win['physical'],win['material']]
        np.savez_compressed(out/PAR,source=chosen['world'],physical_indices=win['physical'],material_indices=win['material'],
                labels=labels,weights=np.asarray(win['weights']),witness_denominator=ramp.WDEN,reference_sha=view['reference_sha'])
    S['finished']=True;save()
    print('both-diameter-order closed physical torus subpaths with fixed and marked metric',[(x['physical'],x['material'],x['signed'],x['tube_transfer'],x.get('unmarked_period_orbit'),x.get('fixed_and_induced')) for x in S['trials']],S['selected'],flush=True)


if __name__=='__main__':main()

"""Move the true final spline of the proved torus and validate the change of both signed motion witnesses."""
import json
from pathlib import Path

import numpy as np
from flint import arb,ctx

import localized_confirmed_marked_class_on_original_integer_spline as local
import endpoint_conformal_proof as ends
from finite_conformal_gram_and_area_window import NormalizedPhysicalWindow
from selected_parent_for_terminal_marked_world import ID,ZIP,INDEPENDENT

saved=local.saved
fit=local.fit
reg=local.reg
OUT='the_released_terminal_spline_of_the_actual_marked_torus_with_fixed_initial_metric.json'
PAR='true_integer_knots_after_moving_the_terminal_marked_class_of_the_actual_closed_torus.npz'


def restore():
    p=Path('previous')
    incoming=json.loads((p/'bound_complete_physical_parent.json').read_text())
    if incoming['run']!=ID or incoming['sha256']!=ZIP:raise ArithmeticError('different local search return')
    old=saved.ID,saved.ZIP
    try:
        saved.ID,saved.ZIP=ID,ZIP
        base=saved.restore()
    finally:saved.ID,saved.ZIP=old
    K=base[0]
    if INDEPENDENT:
        return base,dict(selected=None,source=saved.WORLD)
    aft=json.loads((p/local.OUT).read_text())
    if not aft['finished'] or aft['source']!=saved.WORLD:raise ArithmeticError('unfinished original interior search')
    if aft['selected']>=0:
        first,last=aft['affected_raw_slabs']
        with np.load(p/local.PAR) as a:
            P=a['affected_integer_world']
            if (P.shape!=K[first:last+2].shape or np.any(P[0]!=K[first]) or
                np.any(P[-1]!=K[last+1]) or int(a['selected'])!=aft['selected']):
                raise ArithmeticError('interior interfaces')
            K[first:last+2]=P
        if fit.digest(K)!=aft['world_sha']:raise ArithmeticError('different local physical parent')
    return base,aft


def end_bounds(first,old,new,b,g,ep):
    # The conformal chord identity is exact. All estimates refer to the same
    # terminal registration, and every one of its marked labels is protected.
    if np.max(abs(new))>=2**52:raise ArithmeticError('nonexact binary control ticks')
    if not np.any(old!=new):
        return dict(valid=True,loss='0',signed=[v['lower'] for v in ep['signed']],
            image=ep['image_motion'],raw_area=ep['raw_area'][-1])
    ba=ends.I(b.astype(float)/ends.BDEN)
    lo,hi=ends.endpoint_area(new,ba)
    if lo<=0:raise ArithmeticError('nonpositive true terminal area bound')
    initlo,inithi=map(arb,ep['raw_area'][0])
    snlo=(initlo/hi).sqrt().lower();snhi=(inithi/lo).sqrt().upper()
    oldlo,oldhi=map(arb,ep['relative_scales'])
    diff=max((snhi-oldlo).upper(),(oldhi-snlo).upper())
    def norm_bound(A):
        # Axis maxima give an outward exact bound despite int64 square overflow.
        return sum(arb(int(x))**2 for x in np.max(np.abs(A),axis=(0,1))).sqrt()/reg.DEN
    R=norm_bound(old);D=norm_bound(new-old);B=sum(arb(int(x))**2 for x in b).sqrt()/ends.BDEN
    p=1-B*R;q=1-B*(R+D)
    loss=None
    if min(p,q)>0:loss=(snhi*D/(p*q)+diff*R/p).upper()
    h=ep['diameter_tree'];Dlow=(arb(int(h['sq'])).sqrt()/2**24-2*arb(float(h['rounding']))).lower()
    if Dlow<=0:raise ArithmeticError('unresolved initial diameter lower')
    sg=[arb(0),arb(0)];im=arb(0)
    if loss is not None:
        sg=[(arb(row['lower'])-loss/Dlow).lower() for row in ep['signed']]
        im=(arb(ep['image_motion'])-arb(ep['physical_s0'][1])*loss).lower()
    # All later registered shear layers fix these labels exactly. The older
    # nontrivial shears are evaluated with directed errors right through the
    # final conformal transformation and the new terminal area normalization.
    pole=[[arb(int(z))/ends.BDEN for z in g['maps']['centers'][k]] for k in (0,-1)]
    c=g['c'];chart=g['chart']
    mats=[[z[k] for z in chart['layers']]+[c['chart'][g['ix']][k]] for k in (0,-1)]
    den=[int(chart['denominator'])]*len(chart['layers'])+[int(c['chart_denominator'])]
    qmat=fit.points((25,29));dcap=arb(ep['raw_diameter']);direct=[]
    if int(g['maps']['denominator'])!=ends.BDEN:raise ArithmeticError('different rational pole denominator')
    for j,(sign,row) in enumerate(zip((1,-1),ep['signed'])):
        ids=row['labels']
        if not set(ids).issubset(g['locks'].labels):raise ArithmeticError('an additional endpoint layer moves the selected labels')
        xy=[[ends.transformed(ends.mapped_endpoint(P,qmat[i],mats[e],den,g['f']['registered_shift'][k]),pole[e])
             for i in ids] for P,e,k in ((first,0,0),(new,1,-1))]
        A,B,C=ends.quadratic(*xy,dict(labels=list(range(len(ids))),weights=row['weights'],sign=sign))
        if not B>0:raise ArithmeticError('degenerate terminal marked covariance')
        value=A+B*snlo**2-2*C*snlo if C/B<snlo else A+B*snhi**2-2*C*snhi if C/B>snhi else A-C*C/B
        local_bound=(value.sqrt()/dcap).lower() if value>0 else arb(0)
        direct.append(str(local_bound));sg[j]=max(sg[j],local_bound)
    pair=[np.array(ends.transformed(ends.at(new,q,reg.DEN),pole[1]),object) for q in ep['terminal_chord_labels']]
    d=pair[0]-pair[1];chord=(d@d).sqrt().lower()
    fresh=(arb(ep['physical_s0'][0])*(snlo*chord-dcap)/2).lower()
    im=max(im,fresh)
    return dict(valid=bool(min(sg)>arb(3)/10 and im>0),uniform_loss=None if loss is None else str(loss),
                direct_landmark_signs=direct,signed=list(map(str,sg)),image=str(im),true_new_chord=str(chord),
                raw_area=list(map(str,[lo,hi])),relative_area_scale=list(map(str,[snlo,snhi])))


def new_knots(K,ts,ids,c,modes,gain):
    Y=K.copy()
    for i in range(ids[0]+1,len(ts)):
        a,w=reg.time_row(ts[ids],ts[i]);h=w[1]**2*(3-2*w[1])
        v=((1-h)*c[a]+h*c[a+1])*(gain*reg.DEN/local.DEN)
        Y[i]+=np.rint(modes@v).astype(np.int64)
    if not np.array_equal(Y[:ids[0]+1],K[:ids[0]+1]):raise ArithmeticError('earlier knot changed')
    return Y


def main():
    ctx.prec=186;out=Path('world');out.mkdir(exist_ok=True)
    base,interior=restore();K,ts,g,layers,ref,ep,heldq,held,gt,spots=base
    parent_world=fit.digest(K);movie=saved.Movie(K,ts,g,layers);modes=local.wave_coefficients()
    ids=np.array([327,329,331,332]);bank=np.zeros((2,len(ids),60,3),np.int64)
    initial=movie.state(0.);r=np.nextafter(float((arb(ep['initial_physical_diameter'])/10).upper()),np.inf)
    original=json.loads((Path('previous')/'directed_marked_energies_of_the_second_accepted_one_thirty_second_world.json').read_text())
    matrices={int(i):list(map(arb,H)) for i,H in zip(original['knots'],original['matrices'])}
    old_bounds=local.directed.distance(matrices[0],matrices[332])
    S=dict(parent_world=parent_world,interior_selected=interior['selected'],original=saved.WORLD,
        initial_net_sha=fit.digest(K[0:1]),unchanged_terminal_input_sha=fit.digest(K[327:]),
        directed_terminal_before=list(map(str,old_bounds)),unchanged_initial=ep['initial_physical_diameter'],
        unchanged_through_knot=int(ids[0]),selected=-1,working=[],finished=False)
    extra={};raw_fields={}
    def save():
        fit.report(out,OUT,S)
        np.savez_compressed(out/PAR,source=parent_world,indices=ids,coefficient_ticks=bank,wave_numbers=local.WAVES,
                            denominator=local.DEN,selected=S['selected'],**extra,**raw_fields)
    def H0(shape):
        T=reg.Basis(fit.points(shape),*reg.SH,1).jets(K[0]/reg.DEN)[:,1:3]
        return local.Periods(T.reshape(*shape,2,3)).H
    Hshape=(31,35);qh=fit.points(Hshape);target=H0(Hshape)
    q=fit.unique_rows(np.vstack((fit.points((37,41),.319),spots[:,1:3],heldq[::11])))
    gf=fit.unique_rows(np.vstack((fit.points((37,43),.691),g['BG'].x[::4],spots[:,1:3])))
    T=movie.jets(0.,q,initial,1);W=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(-1,-2)))
    save()
    work_ceiling=0.
    for k in range(ids[0],ids[-1]+1):
        st=movie.state(float(ts[k]));V=W@movie.jets(float(ts[k]),q,st,1)
        ev=np.linalg.eigvalsh(V@V.swapaxes(1,2))
        work_ceiling=max(work_ceiling,1-ev[:,0].min(),ev[:,1].max()-1)
    for j,k in enumerate(ids[1:],1):
        s=local.Section(movie,float(ts[k]),q,gf,qh,W,modes,True)
        (T,F,TH),(E,B,EHH)=s.linearize()
        eig=np.linalg.eigvalsh(T@T.swapaxes(1,2));e0=float(max(1-eig[:,0].min(),eig[:,1].max()-1))
        h0=local.spectrum(TH,(target,Hshape))
        if k==332:
            S['actual_derivative_error']=s.check([E,B,EHH],modes)
            if S['actual_derivative_error']>2e-6:raise ArithmeticError('terminal world derivative')
        for method in range(2):
            lim=.99995*work_ceiling if method and 0.<work_ceiling<1. else None
            win=NormalizedPhysicalWindow(s,g['astar'],lim,.0007) if lim is not None else None
            if win is not None and k==332:
                S['actual_normalized_finite_area_checks']=[win.check(np.zeros(180)),
                    win.check(.00065*np.sin(np.arange(180)*.37))]
            proposals=local.cone.register_at_time(T,E,F,B,TH,EHH,Hshape,target,r,g['fun'],
                np.full(180,.05),None,lim,method==1,1.65,win)
            raw_fields[f'node_{k}_method_{method}']=np.rint(local.DEN*proposals[:,:180]).astype(np.int64).reshape(-1,60,3)
            best=(h0,e0);chosen=np.zeros((60,3),np.int64)
            for a in sorted(set([0,len(proposals)//2,len(proposals)-1])) if len(proposals) else []:
                for gain in (1.,.5,.25,.125,.0625,.03125,.0078125,.001953125):
                    z=np.rint(proposals[a,:180]*gain*local.DEN).astype(np.int64).reshape(60,3)
                    P=K[k]+np.rint((reg.DEN/local.DEN)*(modes@z)).astype(np.int64)
                    V,G,H=s.at(P/reg.DEN)
                    eig=np.linalg.eigvalsh(V@V.swapaxes(1,2));e=float(max(1-eig[:,0].min(),eig[:,1].max()-1))
                    if e>work_ceiling+1e-9 or max(saved.shape_rows(G,r,g['fun']))>=1:continue
                    h=local.spectrum(H,(target,Hshape))
                    if h<h0-1e-9 and (h,e)<best:best=(h,e);chosen=z
            bank[method,j]=chosen;S['working'].append([int(k),method,h0,e0,*best])
        save()
    q=fit.unique_rows(np.vstack((q,heldq,fit.points((49,53),.563))))
    gf=fit.unique_rows(np.vstack((gf,g['BG'].x,fit.points((45,53),.591),fit.points((61,67),.749))))
    Hshape=(43,47);qh=fit.points(Hshape);target=H0(Hshape)
    T=movie.jets(0.,q,initial,1);W=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(-1,-2)))
    V0=np.linalg.inv(np.linalg.cholesky(ref.at(q)))@np.linalg.inv(W)
    variants=[(0,0)]+[(k,a) for k in range(2) for a in (1.,.5,.25,.125,.03125)]
    worlds=[new_knots(K,ts,ids,bank[k],modes,a) for k,a in variants]
    times=np.unique(np.r_[held,gt,ts,(ts[:-1]+ts[1:])/2,ts[327]+(1-ts[327])*(np.arange(47)+.363)/47])
    times=times[times>=ts[327]];scores=np.zeros((len(worlds),8));terminal=np.zeros(len(worlds))
    for k,t in enumerate(times):
        s=local.Section(movie,t,q,gf,qh,W,modes,False)
        for i,Y in enumerate(worlds):
            V,F,H=s.at(reg.mix(ts,t,Y)/reg.DEN)
            a=np.linalg.eigvalsh(V@V.swapaxes(1,2));U=V0@V;b=np.linalg.eigvalsh(U@U.swapaxes(1,2))
            h=local.spectrum(H,(target,Hshape))
            row=np.r_[1-a[:,0].min(),a[:,1].max()-1,1-b[:,0].min(),b[:,1].max()-1,saved.shape_rows(F,r,g['fun']),h]
            scores[i]=np.maximum(scores[i],row)
            if t==ts[-1]:terminal[i]=h
        if (k+1)%15==0:S.update(compared=k+1,finite=scores.tolist());save()
    S.update(grid=[len(times),len(q),len(gf),*Hshape],finite=scores.tolist(),terminal_marked=terminal.tolist(),
        variants=variants,terminal_proofs={})
    order=sorted((i for i in range(1,len(worlds)) if terminal[i]<terminal[0]-1e-7 and
        max(scores[i,:2])<=max(scores[0,:2])+1e-9 and max(scores[i,4:7])<1.),
        key=lambda i:(max(0.,scores[i,7]-scores[0,7]-1e-7),terminal[i],max(scores[i,:2])))
    for i in order:
        Y=worlds[i];key=fit.digest(Y[-1:])
        if key not in S['terminal_proofs']:
            S['terminal_proofs'][key]=end_bounds(K[0],K[-1],Y[-1],g['maps']['centers'][-1],g,ep)
            save()
        p=S['terminal_proofs'][key]
        if not p['valid']:continue
        S.update(selected=i,world_sha=fit.digest(Y),endpoint=p);extra['terminal_integer_world']=Y[327:]
        save()
        H,work=local.directed.integrate([Y[-1]],out)
        lo,hi=local.directed.distance(matrices[0],H[0])
        S.update(directed_terminal_after=list(map(str,[lo,hi])),directed_leaves=work,
            strict_terminal_improvement=bool(hi<old_bounds[0]),additional_initial_metric_error_lower=str(((lo**2-1)/(lo**2+1)).lower()))
        break
    S['finished']=True;save()
    print('released terminal marked class of the actual original integer torus',S,flush=True)


if __name__=='__main__':main()

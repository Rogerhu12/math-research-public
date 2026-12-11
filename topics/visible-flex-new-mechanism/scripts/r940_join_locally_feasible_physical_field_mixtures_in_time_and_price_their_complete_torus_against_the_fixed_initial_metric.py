"""Select and verify a continuous time-dependent mixture of actual returned torus displacements."""
import json
from pathlib import Path

import numpy as np
from flint import arb,ctx

import registered_world_fourier_correction_on_the_closed_second_torus as saved
import physical_fourier_bend_fields as fields
import convex_registered_time_mixtures as cone
from selected_physical_fourier_fields import ID,ZIP

fit=saved.fit
WD=2**27
OUT='one_time_continuous_mix_of_returned_fields_with_the_same_true_reference_metric.json'
PAR='the_coefficients_and_exact_denominators_of_the_registered_time_dependent_world_mixture.npz'


def interpolate(nodes,data,t):
    i=np.clip(np.searchsorted(nodes,t,'right')-1,0,len(nodes)-2)
    a=(t-nodes[i])/(nodes[i+1]-nodes[i]);a=a*a*(3-2*a)
    return (1-a)*data[i]+a*data[i+1]


def read():
    p=Path('previous')
    bound=json.loads((p/'bound_complete_physical_parent.json').read_text())
    if bound['run']!=ID or bound['sha256']!=ZIP:raise ArithmeticError('different original finite world fit')
    rec=json.loads((p/saved.OUT).read_text())
    if rec['source']!=saved.WORLD or not rec['finished']:raise ArithmeticError('partial prior physical comparison')
    with np.load(p/saved.PAR) as f:
        if str(f['source'])!=saved.WORLD or int(f['denominator'])!=fields.CDEN or not np.array_equal(f['wave_numbers'],fields.WAVES):
            raise ArithmeticError('different material Fourier conventions')
        clock=f['clock'].copy();u=f['integer_fields'].copy();which=int(f['selected'])
        if which!=rec['selected'] or len(u)!=7 or np.any(u[:,0]) or np.any(u[0]):raise ArithmeticError('different prior amplitudes')
    if not np.any(u[[1,4]]):raise ArithmeticError('no nonzero real physical loads to mix')
    # restore() verifies the exact saved global geometry and old material tables.
    old=saved.ID,saved.ZIP
    try:
        saved.ID,saved.ZIP=ID,ZIP
        raw=saved.restore()
    finally:saved.ID,saved.ZIP=old
    return clock,u[max(0,which)],u[[1,4]],which,rec,raw


def field_at(st,clock,base,bank,t):
    b=interpolate(clock,base,t)/fields.CDEN
    C=np.stack([interpolate(clock,v,t) for v in bank])/fields.CDEN
    return st@b,np.stack([st@c for c in C])


def diam_lower(ep):
    d=ep['diameter_tree'];return (arb(ep['physical_s0'][0])*(
        arb(int(d['sq'])).sqrt()/2**24-2*arb(float(d['rounding'])))).lower()


def endpoint(ep,b,c,w,den=WD):
    # All arithmetic before the square root is integer, including the two
    # products between the old field ticks and the new terminal weights.
    co=np.asarray(b,dtype=object)*den
    for z,a in zip(c,w):co=co+z.astype(object)*int(a)
    wave=np.tile((fields.WAVES**2).sum(1),2)
    loss=sum(arb(sum(int(x)**2 for x in z)).sqrt()/int(n) for z,n in zip(co,wave))/(4*arb.pi()**2*den*fields.CDEN)
    D=diam_lower(ep);mark=[(arb(v['lower'])-loss/D).lower() for v in ep['signed']]
    img=(arb(ep['image_motion'])-loss).lower()
    return dict(mark=list(map(str,mark)),image=str(img),displacement_upper=str(loss.upper()),
        valid=bool(min(mark)>arb(3)/10 and img>0))


def marked_budget_from_original():
    from directed_energy_pairs import ratio
    from scipy.linalg import eigh
    raw=json.loads((Path('previous')/'directed_marked_energies_of_the_second_accepted_one_thirty_second_world.json').read_text())
    if raw['world']!=saved.WORLD or 315 not in raw['knots']:raise ArithmeticError('different marked-energy body')
    metrics=[list(map(arb,row)) for row in raw['matrices']]
    early,late=[metrics[raw['knots'].index(i)] for i in (0,315)]
    def matrix(row):
        a,b,c=[float(x.mid()) for x in row];return np.array([[a,b],[b,c]])
    _,Z=eigh(matrix(late),matrix(early));v=np.rint(2**20*Z[:,-1]/np.linalg.norm(Z[:,-1])).astype(np.int64)
    lo,hi=ratio(late,early,[int(x) for x in v])
    if not lo>1:raise ArithmeticError('chosen marking did not witness the original gap')
    k=((arb(1000001)/999999).sqrt()).upper()
    cap=arb(28)/25;bad=(cap+1/cap)/2
    return v/np.linalg.norm(v),dict(integer_class=v.tolist(),ratio=[str(lo),str(hi)],
                required_excess_for_one_ppm=str((lo/k-1).lower()),
                required_mass_within_45_degrees_for_dilation_1p12=str(((lo/k-bad)/(cap-bad)).lower()))


def actual_marked_budget(T,V,grid,v,Hnew):
    old=saved.Periods(T.reshape(*grid,2,3))
    oldC=old.C.reshape(-1,2,2);alpha=old.D.reshape(-1,2,2)@v
    flux=(oldC@alpha[...,None])[...,0]
    site=np.sum(flux*alpha,axis=1);energy=float(np.mean(site))
    G=T@T.swapaxes(-1,-2);L=np.linalg.inv(np.linalg.cholesky(G))
    Z=L@V;ev,axes=np.linalg.eigh(Z@Z.swapaxes(-1,-2))
    dil=np.sqrt(ev[:,1]/ev[:,0]);omega=site/site.sum()
    direction=(np.linalg.cholesky(G).swapaxes(-1,-2)@flux[...,None])[...,0]
    cs=np.sum(direction*axes[:,:,1],axis=1)**2/np.maximum(1.e-30,np.sum(direction*direction,axis=1))
    positive_angle=(dil>1.+2e-12)&(cs>.5)
    area=np.linalg.norm(np.cross(V[:,0],V[:,1]),axis=1)
    trace=np.einsum('ni,nij->nj',flux,V)
    trial=float(np.mean(np.sum(trace*trace,axis=1)/area)/energy)
    realized=energy/float(v@Hnew@v)
    if realized>trial+1e-7 or trial>1+omega@(dil-1)+1e-7:
        raise ArithmeticError('discrete Dirichlet/flux or dilation comparison')
    return dict(weighted_excess=float(omega@(dil-1)),complementary_flux_ratio=trial,
                actual_class_reduction=float(realized),harmonic_fraction_above_five_percent=float(omega[dil>=1.05].sum()),
                harmonic_fraction_inside_45_degrees=float(omega[positive_angle].sum()),
                largest_relative_dilation=float(dil.max()))


def main():
    ctx.prec=183;o=Path('world');o.mkdir(exist_ok=True)
    clock,base,bank,oldsel,record,raw=read()
    K,ts,g,layers,ref,ep,qheld,held,gt,spots=raw
    model=saved.Movie(K,ts,g,layers)
    r=np.nextafter(float((arb(ep['initial_physical_diameter'])/10).upper()),np.inf)
    ht=(31,35);qh=fit.points(ht)
    q=fit.unique_rows(np.vstack((fit.points((47,51),.327),qheld[::3],spots[:,1:3],
                                 np.array(record['peak_sites']).reshape(-1,3)[:,1:3])))
    qg=fit.unique_rows(np.vstack((g['BG'].x,fit.points((43,47),.613),spots[:,1:3])))
    init=model.state(0.);TT=model.jets(0.,q,init,1);L=np.linalg.inv(np.linalg.cholesky(TT@TT.swapaxes(-1,-2)))
    grid=[L@fields.basis(q)[:,1:3],fields.basis(qg),fields.basis(qh)[:,1:3]]
    H0=saved.Periods(model.jets(0.,qh,init,1).reshape(*ht,2,3)).H
    cls,cert=marked_budget_from_original()
    nodes=np.unique(np.r_[clock,ts[::10],ts[[164,315]],np.array(record['peak_sites']).reshape(-1,3)[:,0],
                          (clock[:-1]+clock[1:])/2,0.,1.])
    weights=np.zeros((len(nodes),2),np.int64)
    oldproof=endpoint(ep,base[-1],bank[:,-1],np.zeros(2,np.int64))
    unit=(1/(4*np.pi**2*np.tile((fields.WAVES**2).sum(1),2)))
    norm=lambda C:float(unit@np.linalg.norm(C/fields.CDEN,axis=1))
    allowance=min(float(arb(ep['image_motion']).lower()),float(diam_lower(ep))*
                  float(min(arb(v['lower']) for v in ep['signed'])-arb(3)/10))
    cap=.975*max(0.,allowance-norm(base[-1]))
    S=dict(base_world=saved.WORLD,previous_selection=oldsel,target=record['target'],
           moving_end_bounds_on_parent=oldproof,selected=-1,finished=False,local=[],fixed_class=cert,physical_budgets=[])

    def save():
        fit.report(o,OUT,S)
        np.savez_compressed(o/PAR,weights=weights,nodes=nodes,weight_denominator=WD,
            parent_selection=oldsel,physical_clock=clock,source=saved.WORLD,
            selected=S['selected'],scales=np.array([0.,1.,.5,.25,.125]))
    save()
    for i,t in enumerate(nodes[1:],1):
        raw=model.state(t)
        j0=model.jets(t,q,raw,1);j1=model.jets(t,qg,raw,2);j2=model.jets(t,qh,raw,1)
        bt,be=field_at(grid[0],clock,base,bank,t)
        bg,bg2=field_at(grid[1],clock,base,bank,t)
        bh,bh2=field_at(grid[2],clock,base,bank,t)
        T=L@j0+bt;F=j1+bg;Th=j2+bh
        if i in (1,len(nodes)-1) or t==ts[315]:
            test=cone.MarkedEnergyBound(Th,bh2,ht,H0).check(Th,bh2,ht,H0,np.array([.071,-.053]))
            S.setdefault('finite_variational_bound_and_derivative_checks',[]).append([float(t),test])
            if test is not None and (test[0]<-3e-7 or test[1]>2e-6):raise ArithmeticError('period variational bound or shape derivative')
        end=(np.array([norm(v[-1]) for v in bank]),cap) if t==1 else None
        candidate=cone.register_at_time(T,be,F,bg2,Th,bh2,ht,H0,r,g['fun'],[1.5,1.5],end)
        def price(v):
            U=cone.trial(T,be,v);x=np.linalg.eigvalsh(U@U.swapaxes(-1,-2))
            spec=max(1-x[:,0].min(),x[:,1].max()-1)
            geo=saved.shape_rows(cone.trial(F,bg2,v),r,g['fun']).max()
            HH=saved.Periods(cone.trial(Th,bh2,v).reshape(*ht,2,3))
            d=float(fit.distances(HH.H[None],H0)[0])
            return np.asarray([spec,geo,d])
        p=price([0.,0.]);best=p.copy();choice=np.zeros(2);seen=set()
        indices=sorted(set([0,len(candidate)//2,len(candidate)-1]),reverse=True) if len(candidate) else []
        directions=[candidate[index] for index in indices]
        if p[0]>.78*max(np.max(record['peak'][max(0,oldsel)]),1.e-6) and 1.e-5<p[0]<.999:
            for polar in (False,True):
                separate=cone.register_at_time(T,be,F,bg2,Th,bh2,ht,H0,r,g['fun'],[1.5,1.5],end,.993*p[0],polar)
                if len(separate):directions.extend([separate[-1],separate[0]])
        for row in directions:
            for a in (1.,.5,.25):
                v=np.rint(WD*a*row[:2]).astype(np.int64)
                if tuple(v) in seen:continue
                seen.add(tuple(v))
                cost=price(v/WD)
                if cost[1]<1. and cost[0]<=p[0]+2e-12 and cost[0]+.08*cost[2]<best[0]+.08*best[2]-1e-10:
                    best=cost;choice=v
        weights[i]=choice;S['local'].append([float(t),p.tolist(),best.tolist(),weights[i].tolist()])
        if i%12==0:save()
    comparison=fit.unique_rows(np.vstack((q,qheld,fit.points((55,61),.791))))
    testg=fit.unique_rows(np.vstack((qg,fit.points((45,53),.591),fit.points((61,67),.749))))
    testH=(37,41);qq=fit.points(testH)
    T0=model.jets(0.,comparison,init,1);LL=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(-1,-2)))
    Lo=np.linalg.inv(np.linalg.cholesky(ref.at(comparison)))
    Hstar=saved.Periods(model.jets(0.,qq,init,1).reshape(*testH,2,3)).H
    FF=[fields.basis(comparison)[:,1:3],fields.basis(testg),fields.basis(qq)[:,1:3]]
    gt=set(np.r_[gt,nodes,(nodes[:-1]+nodes[1:])/2])
    ht=set(np.r_[clock,ts[::7],nodes,(nodes[:-1]+nodes[1:])/2])
    tests=np.unique(np.r_[held,list(gt),list(ht),(np.arange(113)+.317)/113])
    gains=[0.,1.,.5,.25,.125];cost=np.zeros((len(gains),8));worst=np.zeros((len(gains),2,3))
    limits=[endpoint(ep,base[-1],bank[:,-1],int(8*a)*weights[-1],8*WD) for a in gains]
    S['terminal_bounds']=limits
    for j,t in enumerate(tests):
        s=model.state(t);w=interpolate(nodes,weights,t)/WD
        V=model.jets(t,comparison,s,1);bx,bv=field_at(FF[0],clock,base,bank,t)
        U=V+bx;DV=np.einsum('a,a...->...',w,bv)
        if t in gt:
            F=model.jets(t,testg,s,2);bx,bv=field_at(FF[1],clock,base,bank,t)
            G=F+bx;dG=np.einsum('a,a...->...',w,bv)
        if t in ht:
            T=model.jets(t,qq,s,1);bx,bv=field_at(FF[2],clock,base,bank,t)
            H=T+bx;dH=np.einsum('a,a...->...',w,bv)
        for k,a in enumerate(gains):
            X=U+a*DV;v,ids=saved.spectral(X,LL)
            for i in range(2):
                if v[i]>cost[k,i]:worst[k,i]=[t,*comparison[ids[i]]]
            cost[k,:2]=np.maximum(cost[k,:2],v);cost[k,2:4]=np.maximum(cost[k,2:4],saved.spectral(X,Lo)[0])
            if t in gt:cost[k,4:7]=np.maximum(cost[k,4:7],saved.shape_rows(G+a*dG,r,g['fun']))
            if t in ht:
                phi=saved.Periods((H+a*dH).reshape(*testH,2,3))
                cost[k,7]=max(cost[k,7],float(fit.distances(phi.H[None],Hstar)[0]))
                if t==ts[315]:S['physical_budgets'].append(actual_marked_budget(T,H+a*dH,testH,cls,phi.H))
        if (j+1)%40==0:
            S.update(compared_times=j+1,peaks=cost.tolist(),worst_sites=worst.tolist());save()
    eligible=[k for k in range(1,len(gains)) if max(cost[k,:2])<max(cost[0,:2])-1e-8 and max(cost[k,4:7])<1.
              and limits[k]['valid']]
    simultaneous=[k for k in eligible if cost[k,7]<cost[0,7]-1e-8]
    prioritized=simultaneous or eligible
    S.update(finished=True,simultaneously_improved_periods=simultaneous,peaks=cost.tolist(),worst_sites=worst.tolist(),grids=[len(tests),len(comparison),len(gt),len(testg),len(ht)],
             selected=int(min(prioritized,key=lambda k:(max(cost[k,:2]),cost[k,7])) if prioritized else -1),
             accepted_scales=gains)
    save();print('actual time-dependent three-dimensional field mixture',
        {k:S[k] for k in ('grids','selected','peaks','previous_selection')},flush=True)


if __name__=='__main__':main()

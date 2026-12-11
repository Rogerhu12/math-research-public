"""Apply 180 independent integrable spatial world loads to a returned continuous registered torus mixture."""
import json
from pathlib import Path

import numpy as np
from flint import arb,ctx

import continuous_registered_mixtures_of_actual_physical_fields as mix
import convex_registered_time_mixtures as cone
from selected_continuous_physical_mix import ID,ZIP,KIND

saved=mix.saved
fit=saved.fit
WAVES=np.asarray([(i,j) for i in range(6) for j in range(-5,6)
                  if 0<abs(i)+abs(j)<=5 and (i>0 or j>0)],int)
DEN=2**34
OUT='the_full_physical_cone_of_the_actually_returned_time_dependent_torus_mixture.json'
PAR='accepted_large_registered_torus_field_with_all_modes_gains_and_material_time_nodes.npz'


def basis(q):
    k=2*np.pi*WAVES
    u=np.exp(1j*(q@k.T))/np.sum(k*k,axis=1)
    return np.stack([np.concatenate(((u*v).real,(u*v).imag),axis=1) for v in
        (1.,1j*k[:,0],1j*k[:,1],-k[:,0]**2,-k[:,0]*k[:,1],-k[:,1]**2)],axis=1)


def components(x):
    # Index coefficients by (spatial basis function, world coordinate).
    U=x.transpose(2,0,1)
    return (U[:,None,:,:,None]*np.eye(3)[None,:,None,None,:]).reshape(-1,*x.shape[:2],3)


def restore():
    path=Path('previous')
    if KIND=='direct':
        rec=json.loads((path/saved.OUT).read_text())
        if not rec['finished'] or rec['source']!=saved.WORLD:raise ArithmeticError('incomplete registered physical parent')
        bound=json.loads((path/'bound_complete_physical_parent.json').read_text())
        if bound['run']!=ID or bound['sha256']!=ZIP:raise ArithmeticError('different direct parent')
        with np.load(path/saved.PAR) as f:
            clock=f['clock'].copy();j=int(f['selected']);full=f['integer_fields'][max(0,j)].copy()
            if j!=rec['selected'] or int(f['denominator'])!=mix.fields.CDEN or np.any(full[0]):
                raise ArithmeticError('direct field coefficients or frozen initial value')
        oldid=saved.ID,saved.ZIP
        try:saved.ID,saved.ZIP=ID,ZIP;raw=saved.restore()
        finally:saved.ID,saved.ZIP=oldid
        def physical(t):return mix.interpolate(clock,full,t)/mix.fields.CDEN
        side=np.asarray(rec['peak']);sites=np.asarray(rec['peak_sites'])
        local=[[float(sites[k,l,0]),[],[float(side[k,l])],[]] for k in range(len(side)) for l in range(2)]
        for t in np.linspace(0.,1.,27):local.append([float(t),[],[0.],[]])
        proofs=[dict(mark=p['signed'],image=p['image'],valid=p['valid']) for p in rec['endpoint_bounds']]
        actual=dict(target=rec['target'],terminal_bounds=proofs,worst_sites=sites.tolist(),local=local)
        return physical,actual,j,raw
    if KIND!='mix':raise ArithmeticError('unsupported physical parent')
    rec=json.loads((path/mix.OUT).read_text())
    if not rec['finished'] or rec['base_world']!=saved.WORLD:raise ArithmeticError('incomplete physical field mixture')
    with np.load(path/mix.PAR) as f:
        tt=f['nodes'].copy();aa=f['weights'].copy();j=int(f['selected']);oldj=int(f['parent_selection'])
        if (j!=rec['selected'] or oldj!=rec['previous_selection'] or int(f['weight_denominator'])!=mix.WD
            or str(f['source'])!=saved.WORLD):raise ArithmeticError('a different returned physical mixture')
    m=rec['accepted_scales'][max(j,0)]
    old=mix.ID,mix.ZIP
    try:mix.ID,mix.ZIP=ID,ZIP;clock,base,bank,prior,record,raw=mix.read()
    finally:mix.ID,mix.ZIP=old
    if oldj!=prior:raise ArithmeticError('the prior true world selection changed')
    def field(t):
        initial=mix.interpolate(clock,base,t)
        directions=np.stack([mix.interpolate(clock,b,t) for b in bank])
        weight=m*mix.interpolate(tt,aa,t)/mix.WD
        return (initial+np.einsum('i,ijk->jk',weight,directions))/mix.fields.CDEN
    return field,rec,j,raw


def certified_terminal(rec,j):
    proof=rec['terminal_bounds'][max(0,j)]
    if not proof['valid']:raise ArithmeticError('terminal motion is not covered for this baseline')
    return list(map(arb,proof['mark'])),arb(proof['image'])


def endprice(C,ep,marks,image,gs):
    n=np.tile((WAVES*WAVES).sum(1),2)
    loss=sum(arb(sum(int(v)**2 for v in row)).sqrt()/int(k) for row,k in zip(C,n))
    loss=loss/(4*arb.pi()**2*DEN)*gs
    D=mix.diam_lower(ep);M=[(x-loss/D).lower() for x in marks];I=(image-loss).lower()
    return dict(signed=list(map(str,M)),image=str(I),valid=bool(min(M)>arb(3)/10 and I>0))


def main():
    ctx.prec=185;out=Path('world');out.mkdir(exist_ok=True)
    old,rec,sel,raw=restore();K,ts,g,layers,ref,ep,qheld,held,gt,spots=raw
    movie=saved.Movie(K,ts,g,layers);init=movie.state(0.)
    r=np.nextafter(float((arb(ep['initial_physical_diameter'])/10).upper()),np.inf)
    marks,image=certified_terminal(rec,sel);D=mix.diam_lower(ep)
    budget=.96*min(float(image.lower()),float((min(marks)-arb(3)/10)*D))
    q=fit.unique_rows(np.vstack((fit.points((37,41),.311),spots[:,1:3],qheld[::7],
                                      np.array(rec['worst_sites']).reshape(-1,3)[:,1:])))
    qg=fit.unique_rows(np.vstack((fit.points((41,43),.491),spots[:,1:3],g['BG'].x[::3])))
    shape=(31,35);qh=fit.points(shape)
    T0=movie.jets(0.,q,init,1);L=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(-1,-2)))
    H0=saved.Periods(movie.jets(0.,qh,init,1).reshape(*shape,2,3)).H
    bp=[L@mix.fields.basis(q)[:,1:3],mix.fields.basis(qg),mix.fields.basis(qh)[:,1:3]]
    field=[components(L@basis(q)[:,1:3]),components(basis(qg)),components(basis(qh)[:,1:3])]
    widths=np.full(field[0].shape[0],.065);wn=np.tile(np.sum(WAVES**2,axis=1),2)
    endpoint=(np.repeat(1/(4*np.pi**2*wn),3),budget)
    prior=np.asarray(rec['local'],dtype=object)
    worst=np.asarray(rec['worst_sites'])[max(0,sel),:,0]
    center=list(dict.fromkeys([*worst,float(ts[315]),float(ts[-1]),float(ts[164])]))
    # Include the actual large local material peaks before selecting additional
    # times. The original admitted full field persists outside moving intervals.
    for i in np.argsort([-float(x[2][0]) for x in prior]):
        t=float(prior[i][0])
        if len(center)>=22:break
        if min(abs(t-z) for z in center)>min(.025,.001+t*.10):center.append(t)
    center=np.unique(np.asarray([v for v in center if 0<v<=1]))
    nodes=np.unique(np.r_[0.,1.,center,ts[::11],np.linspace(0,1,39)])
    bank=np.zeros((2,len(nodes),2*len(WAVES),3),np.int64)
    S=dict(initial_reference=rec['target'],baseline_world=saved.WORLD,prior_selection=sel,
           frequencies=WAVES.tolist(),physical_coordinates=len(widths),selected=-1,working=[],finished=False)
    gains=[0.,1.,.5,.25,.125]
    def keep():
        fit.report(out,OUT,S)
        np.savez_compressed(out/PAR,clock=nodes,fields=bank,denominator=DEN,wave_numbers=WAVES,
            gains=gains,selected=S['selected'],source=saved.WORLD)
    keep()
    for j,t in enumerate(center):
        i=int(np.searchsorted(nodes,t));x=old(t);st=movie.state(t)
        T=L@movie.jets(t,q,st,1)+bp[0]@x
        F=movie.jets(t,qg,st,2)+bp[1]@x
        H=movie.jets(t,qh,st,1)+bp[2]@x
        v=np.linalg.eigvalsh(T@T.swapaxes(1,2));p=max(1-v[:,0].min(),v[:,1].max()-1)
        cap=endpoint if t==1 else None
        for k in range(2):
            threshold=.985*p if k==1 and 1e-5<p<.999 else None
            arr=cone.register_at_time(T,field[0],F,field[1],H,field[2],shape,H0,r,g['fun'],widths,cap,threshold,k==1)
            best=np.zeros(len(widths));score=[p,float(fit.distances(saved.Periods(H.reshape(*shape,2,3)).H[None],H0)[0])]
            for ai in sorted(set([0,len(arr)//2,len(arr)-1]),reverse=True) if len(arr) else []:
                for a in (1.,.5,.25):
                    w=np.rint(DEN*a*arr[ai,:-2]).astype(np.int64);h=w/DEN
                    J=cone.trial(T,field[0],h);val=np.linalg.eigvalsh(J@J.swapaxes(-1,-2))
                    e=max(1-val[:,0].min(),val[:,1].max()-1)
                    if e>p+1e-11:continue
                    chk=saved.shape_rows(cone.trial(F,field[1],h),r,g['fun'])
                    if chk.max()>=1.:continue
                    hh=saved.Periods(cone.trial(H,field[2],h).reshape(*shape,2,3)).H
                    hd=float(fit.distances(hh[None],H0)[0])
                    if e+.08*hd<score[0]+.08*score[1]-1e-10:best=w;score=[float(e),hd]
            bank[k,i]=best.reshape(-1,3);S['working'].append([float(t),k,p,score])
        keep()
    fine=fit.unique_rows(np.vstack((qheld,q,fit.points((53,57),.427))))
    geo=fit.unique_rows(np.vstack((qg,g['BG'].x,fit.points((47,53),.517),fit.points((61,67),.749))))
    gh=(37,41);hq=fit.points(gh)
    original=[mix.fields.basis(fine)[:,1:3],mix.fields.basis(geo),mix.fields.basis(hq)[:,1:3]]
    direction=[basis(fine)[:,1:3],basis(geo),basis(hq)[:,1:3]]
    T0=movie.jets(0.,fine,init,1);LL=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(-1,-2)))
    Lo=np.linalg.inv(np.linalg.cholesky(ref.at(fine)))
    PH=saved.Periods(movie.jets(0.,hq,init,1).reshape(*gh,2,3)).H
    tg=set(np.r_[nodes,gt,(nodes[1:]+nodes[:-1])/2])
    th=set(np.r_[nodes,ts[::7],(nodes[1:]+nodes[:-1])/2])
    times=np.unique(np.r_[list(tg),list(th),held,(np.arange(103)+.387)/103])
    choices=[(0,0.)]+[(k,a) for k in range(2) for a in gains[1:]]
    safe=[endprice(bank[k,-1],ep,marks,image,arb(int(a*8))/8) for k,a in choices]
    scores=np.zeros((len(choices),8));hot=np.zeros((len(choices),2,3))
    for j,t in enumerate(times):
        st=movie.state(t);w=old(t);U=movie.jets(t,fine,st,1)+original[0]@w
        V=[mix.interpolate(nodes,b,t)/DEN for b in bank]
        Dt=[direction[0]@v for v in V]
        if t in tg:
            F=movie.jets(t,geo,st,2)+original[1]@w;Dg=[direction[1]@v for v in V]
        if t in th:
            P=movie.jets(t,hq,st,1)+original[2]@w;Dh=[direction[2]@v for v in V]
        for z,(k,a) in enumerate(choices):
            Y=U+a*Dt[k];v,ids=saved.spectral(Y,LL)
            for i in range(2):
                if v[i]>scores[z,i]:hot[z,i]=[t,*fine[ids[i]]]
            scores[z,:2]=np.maximum(scores[z,:2],v);scores[z,2:4]=np.maximum(scores[z,2:4],saved.spectral(Y,Lo)[0])
            if t in tg:scores[z,4:7]=np.maximum(scores[z,4:7],saved.shape_rows(F+a*Dg[k],r,g['fun']))
            if t in th:
                H=saved.Periods((P+a*Dh[k]).reshape(*gh,2,3)).H
                scores[z,7]=max(scores[z,7],float(fit.distances(H[None],PH)[0]))
        if (j+1)%45==0:S.update(compared=j+1,scores=scores.tolist(),peaks=hot.tolist());keep()
    eligible=[i for i in range(1,len(choices)) if scores[i,:2].max()<scores[0,:2].max()-1e-8
              and scores[i,4:7].max()<1. and safe[i]['valid']]
    both=[i for i in eligible if scores[i,7]<scores[0,7]-1e-8]
    ordering=both or eligible
    S.update(finished=True,grids=[len(times),len(fine),len(tg),len(geo),len(th)],scores=scores.tolist(),
        peaks=hot.tolist(),strong_end_bounds=safe,choices=choices,simultaneous=both,
        selected=int(min(ordering,key=lambda z:(scores[z,:2].max(),scores[z,7])) if ordering else -1))
    keep();print('complete high-dimensional physical field against the original fixed induced metric',
        {k:S[k] for k in ('grids','choices','scores','selected','simultaneous')},flush=True)


if __name__=='__main__':main()

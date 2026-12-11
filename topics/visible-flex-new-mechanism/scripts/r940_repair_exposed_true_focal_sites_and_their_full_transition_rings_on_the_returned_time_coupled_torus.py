"""Change the measured tensor peaks and focal sites of the retained harmonic-density world."""
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
import coupled_jackson_clock_on_the_actual_second_torus as old
import compact_material_two_jet_patches_of_the_second_torus as patch
from retained_actual_jackson_torus_before_local_focal_repair import ID,ZIP

op=old.op
OUT='true_focal_patch_repairs_and_full_tensor_on_the_returned_time_coupled_torus.json'
PAR='one_charged_compact_focal_world_and_its_exact_source_clock_on_the_second_torus.npz'


def reopen(p):
    source,sha=old.ID,old.ZIP
    try:
        old.ID,old.ZIP=ID,ZIP
        W,movie,labels,_,fields,clock,_,_=old.reopen()
    finally:old.ID,old.ZIP=source,sha
    rec=json.loads((p/old.OUT).read_text())
    if not rec['finished'] or rec['source']!=source or rec['reference']!=W.raw[4].sha:raise ArithmeticError('changed time-coupled movie')
    with np.load(p/old.PAR,allow_pickle=False) as z:
        if int(z['source'])!=source or int(z['weight_denominator'])!=old.DEN or not np.array_equal(z['clock'],clock):raise ArithmeticError('wrong weight clock')
        accepted=z['weights'].copy()
    seen=p/'every_priced_joint_time_path_of_saved_cartesian_world_fields.npz'
    if seen.is_file():
        with np.load(seen,allow_pickle=False) as z:
            if int(z['source'])!=source or int(z['denominator'])!=old.DEN or not np.array_equal(z['times'],clock):raise ArithmeticError('different priced gain bank')
            allpaths=z['paths'].copy()
    else:allpaths=accepted[None]
    current=0 if rec['selected'] is None else rec['selected']
    if len(allpaths)!=len(rec['trials']) or not np.array_equal(allpaths[current],accepted):raise ArithmeticError('physical field is different from the price')
    return W,movie,labels,fields,clock,allpaths,current,rec


def ring(cfg,radii,angles,shift):
    a=2*np.pi*(np.arange(angles)+shift)/angles
    u=np.column_stack((np.cos(a),np.sin(a)))
    return (np.vstack([row[1:3]+row[3]*h*u for row in cfg for h in radii]))%1.


def mixture_table(cuts,nf,trust,h,allow):
    n=nf;rows=[];rhs=[]
    for A,y,k in cuts:
        D=np.zeros((len(y),2*n+4));D[:,:n]=A
        if k is None:D[:,2*n+3]=-1;target=-np.asarray(y)-.00025
        else:D[:,2*n+k]=-1;target=-np.asarray(y)
        rows.append(D);rhs.extend(target)
    for sign in [-1,1]:
        D=np.zeros((n,2*n+4));D[:,:n]=sign*np.eye(n);D[:,n:2*n]=-np.eye(n);rows.append(D);rhs.extend(np.zeros(n))
    sol=linprog(np.r_[np.zeros(n),.009*h*h,[1.,.025,.03,45.]],A_ub=csr_matrix(np.vstack(rows)),b_ub=rhs,
       bounds=[(-trust,trust)]*n+[(0,None)]*n+[(0,None)]*3+[(0,.025 if allow else 0)],method='highs')
    info=dict(status=int(sol.status),message=sol.message,trust=trust,restoration=allow,rows=len(rhs))
    if not sol.success:return None,info
    info['predicted']=sol.x[2*n:].tolist()
    return np.rint(patch.MOTION_DEN*sol.x[:n]).astype(np.int64),info


def main():
    ctx.prec=180;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    W,original,labels,F,clock,paths,current,rec=reopen(p)
    fit=old.parent.aff.mob.sw.fit
    ts=W.raw[1];g=W.raw[2];ref=W.raw[4];qheld=W.raw[6];ht=W.raw[7];gt=W.raw[8];spots=W.raw[9]
    earlier=json.loads((p/old.parent.OUT).read_text());inherited=np.array(earlier['inherited_focal_peaks'])
    def data(q):return (q,op.basis(q,labels),op.basis(q,[]))
    def world(t,pack,path):
        q,g0,g1=pack;d=old.at(clock,path,t)/old.DEN;f=old.at(clock,F.swapaxes(0,1),t)/old.parent.DEN
        c=np.einsum('k,kij->ij',d,f)
        B=g0 if t in (0.,1.) else g1+(t**6+(1-t)**6)*(g0-g1)
        return original(float(t),q)+B@c
    proof=lambda k:rec['trials'][k]['endpoint']
    S=dict(finished=False,selected=None,parent=ID,old_selected=current,reference=ref.sha,branches=[])
    save=lambda:fit.report(o,OUT,S)
    v=np.asarray(rec['scores']);branches=[current]
    eligible=[k for k in range(len(paths)) if k!=current and max(v[k,2:5])<1.025 and max(v[k,:2])<max(v[current,:2])-1.e-10]
    if eligible and max(v[current,2:5])>=1:
        branches=[min(eligible,key=lambda k:max(v[k,:2]))]
    best=max(v[current,:2]);geometric_fallback=None;sf=(39,43)
    target=op.Distribution(old.parent.aff.mob.af.fake(ref,fit.points(sf),sf))
    J=old.JacksonChart(7,64);moment=J.moments(target)
    oldt=np.unique(np.r_[clock,gt[::2],(ts[:-1]+ts[1:])[::3]/2,(ts[:-1]+ts[1:])[::4]/2,(np.arange(127)+.819)/127])
    q0=fit.unique_rows(np.vstack((g['BG'].x,spots[:,1:3],inherited[:,2:],fit.points((29,33),.67),fit.points((37,41),.612),fit.points((41,45),.881),fit.points((43,47),.887))))
    first=data(q0)
    for ix in branches:
        oldm=proof(ix);r=np.nextafter(float((arb(oldm['D'])/10).upper()),np.inf)
        path=paths[ix];records=[];spectral=[]
        qs=fit.unique_rows(np.vstack((qheld[::4],spots[:,1:3],fit.points((43,47),.519))))
        spack=data(qs);WW0=np.linalg.inv(np.linalg.cholesky(ref.at(qs)))
        for t in np.unique(np.r_[clock,ts,ht[::6],(np.arange(103)+.581)/103]):
            f=world(t,spack,path);value,i,v0,n0=patch.spectral_contact(f,WW0)
            spectral.append((value,float(t),qs[i].copy(),v0,n0))
        for t in np.unique(np.r_[oldt,inherited[:,1],(np.arange(59)+.311)/59]):
            X=world(t,first,path);val,i,vec,n=patch.contact(X,r);records.append((val,float(t),q0[i].copy(),vec,n))
        config=np.vstack((patch.select(records,9),patch.select(spectral,12,True)))
        if not len(config):raise ArithmeticError('no focal sites')
        branch=dict(path=ix,original=oldm,centers=config.tolist(),strongest=max(z[0] for z in records),programs=[],candidates=[])
        S['branches'].append(branch);save()
        q=fit.unique_rows(np.vstack((qheld[::8],spots[:,1:3],fit.points((35,39),.311),ring(config,[0,.39,.74],8,.127))))
        qg=fit.unique_rows(np.vstack((q0[::4],inherited[:,2:],config[:,1:3],ring(config,[.18,.4,.65,.88],12,.23))))
        qt,qgb=data(q),data(qg);P,PG=patch.basis(q,config),patch.basis(qg,config)
        L=np.linalg.inv(np.linalg.cholesky(ref.at(q)));sh=(25,29);qh=fit.points(sh)
        hdata=data(qh);PH=patch.basis(qh,config)
        refd=op.Distribution(old.parent.aff.mob.af.fake(ref,qh,sh))
        train=np.unique(np.r_[clock,ts[::12],config[:,0],np.clip(config[:,0,None]+config[:,4,None]*np.array([-.51,.51]),0,1).ravel(),inherited[:,1],ts[-1]])
        rows=[]
        for j,t in enumerate(train):
            z=patch.factors(t,config)
            X=world(t,qt,path);fg=world(t,qgb,path)
            gr,_=op.tensor_rows(X,P,L,12);geo,_=op.geometry_rows(fg,PG,r,g['fun'],16)
            for a,y,k in (*gr,*geo):rows.append((patch.collapse(a,z),y,k))
            if j%3==0 or t in (0.,1.):
                U=world(t,hdata,path)[:,1:3].reshape(*sh,2,3)
                hh,_,_=op.laws(U,PH,refd,'tail')
                for a,y,k in hh:
                    if k==1:rows.append((patch.collapse(a,z),y,k))
                dist=op.Distribution(U);b=op.gather(dist.world_gradient([-1.],[.5]),PH)[None]
                for sg in (-1,1):rows.append((sg*patch.collapse(b,z),np.array([sg*(dist.affinity-refd.affinity)]),2))
        impulses=[np.zeros(len(config),np.int64)];bounds=[oldm];seen={impulses[0].tobytes()};branch['candidates'].append(dict(original=True,endpoint=oldm))
        for tr in (.3,1.,3.,8.):
            for allow in (False,True):
                field,meta=mixture_table(rows,len(config),tr,config[:,3],allow);branch['programs'].append(meta)
                if field is not None:break
            if field is None:continue
            for gain in (1.,.5,.25):
                c=np.rint(field*gain).astype(np.int64)
                if c.tobytes() in seen:continue
                seen.add(c.tobytes());m=patch.endpoint(oldm,config,c)
                if not m['valid']:continue
                impulses.append(c);bounds.append(m);branch['candidates'].append(dict(program=len(branch['programs'])-1,gain=gain,endpoint=m))
        np.savez_compressed(o/('priced_focal_impulses_for_path_%d.npz'%ix),config=config,fields=np.stack(impulses),denominator=patch.MOTION_DEN,base_weights=path)
        save()
        qf=fit.unique_rows(np.vstack((q,qheld[::2],fit.points((45,49),.273),fit.points((31,37),.719),fit.points((33,37),.327))))
        gf=fit.unique_rows(np.vstack((q0,qg,ring(config,[.11,.31,.49,.71,.94],15,.531),fit.points((49,57),.379))))
        V,G,H=data(qf),data(gf),data(fit.points(sf));Ps,Pg,Ph=[patch.basis(p0[0],config) for p0 in (V,G,H)]
        WW=np.linalg.inv(np.linalg.cholesky(ref.at(qf)))
        st=np.unique(np.r_[clock,ts,ht[::3],(clock[:-1]+clock[1:])/2,(np.arange(117)+.268)/117,(np.arange(67)+.251)/67])
        gg=np.unique(np.r_[oldt,train,(np.arange(127)+.293)/127])
        ht2=np.unique(np.r_[clock,ts[::7],np.linspace(0,1,45),(np.arange(43)+.827)/43,(np.arange(29)+.422)/29])
        groups=[set(x) for x in (st,gg,ht2)];cost=np.zeros((len(impulses),9));inc=np.zeros(9)
        radii=[np.nextafter(float((arb(b['D'])/10).upper()),np.inf) for b in bounds]
        branch['grid']=[len(st),len(qf),len(gg),len(gf),len(ht2),len(H[0])]
        for j,t in enumerate(np.unique(np.r_[st,gg,ht2])):
            coeff=patch.factors(t,config)
            if ix!=current:
                if t in groups[0]:
                    tt=WW@world(t,V,paths[current])[:,1:3];ee=np.linalg.eigvalsh(tt@tt.swapaxes(1,2))
                    inc[:2]=np.maximum(inc[:2],[1-ee[:,0].min(),ee[:,1].max()-1])
                if t in groups[1]:
                    ff=world(t,G,paths[current]);radius=np.nextafter(float((arb(proof(current)['D'])/10).upper()),np.inf)
                    inc[2:5]=np.maximum(inc[2:5],op.geometry_rows(ff,Pg,radius,g['fun'],0)[1])
                if t in groups[2]:
                    dd=op.Distribution(world(t,H,paths[current])[:,1:3].reshape(*sf,2,3))
                    z0,z1,_,_=J.residual(dd,moment);dx=max(abs(old.parent.aff.op.coords(dd.p.H)-old.parent.aff.op.coords(target.p.H)))
                    inc[5:]=np.maximum(inc[5:],[dx,abs(dd.affinity-target.affinity),z0,z1])
            if t in groups[0]:sT=world(t,V,path)[:,1:3]
            if t in groups[1]:F0=world(t,G,path)
            if t in groups[2]:H0=world(t,H,path)[:,1:3]
            for k,a in enumerate(impulses):
                c=coeff*(a/patch.MOTION_DEN)[:,None]
                if t in groups[0]:
                    T=WW@(sT+Ps[:,1:3]@c);e=np.linalg.eigvalsh(T@T.swapaxes(1,2))
                    cost[k,:2]=np.maximum(cost[k,:2],[1-e[:,0].min(),e[:,1].max()-1])
                if t in groups[1]:
                    Fnew=F0+Pg@c
                    cost[k,2:5]=np.maximum(cost[k,2:5],op.geometry_rows(Fnew,Pg,radii[k],g['fun'],0)[1])
                if t in groups[2]:
                    d=op.Distribution((H0+Ph[:,1:3]@c).reshape(*sf,2,3));b,u,_,_=J.residual(d,moment)
                    h=max(abs(old.parent.aff.op.coords(d.p.H)-old.parent.aff.op.coords(target.p.H)))
                    cost[k,5:]=np.maximum(cost[k,5:],[h,abs(d.affinity-target.affinity),b,u])
            if (j+1)%80==0:branch.update(progress=j+1,scores=cost.tolist());save()
        branch['scores']=cost.tolist()
        # Retain every feasible physical shape and also the least remaining debt
        # in its archive. Select by the same tensor on the same expanded grid.
        valid=[k for k in range(len(impulses)) if max(cost[k,2:5])<1]
        branch['valid']=valid
        if ix==current:inc=cost[0].copy()
        branch['retained_on_this_grid']=inc.tolist();best=max(inc[:2])
        for k in valid:
            if k==0 and ix==current:continue
            metric=max(cost[k,:2]);choice=(metric,ix,k)
            if max(inc[2:5])>=1 and (geometric_fallback is None or metric<geometric_fallback[0]):
                geometric_fallback=choice
                np.savez_compressed(o/'repaired_geometry_candidate_before_metric_ranking.npz',config=config,coeff=impulses[k],base_weights=path,
                    clock=clock,source=ID,denominator=patch.MOTION_DEN,ref=ref.sha)
            if metric>=best-1.e-9:continue
            best=metric;S['selected']=[ix,k]
            np.savez_compressed(o/PAR,config=config,coeff=impulses[k],base_weights=path,clock=clock,source=ID,source_zip=ZIP,denominator=patch.MOTION_DEN,ref=ref.sha)
        save()
    S['geometric_fallback']=geometric_fallback;S['finished']=True;save()
    print('actual compact metric and contact jets on the accepted Jackson torus',[(b['path'],b['grid'],b['scores'][0],b['valid']) for b in S['branches']],S['selected'],S['geometric_fallback'],flush=True)


if __name__=='__main__':main()

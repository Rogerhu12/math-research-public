"""Search one continuous mixture of genuine saved three-coordinate world repairs against a fixed tensor and a centered harmonic chart."""
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
import move_the_actual_returned_torus_in_terminal_anchored_cartesian_fields as parent
from anchored_harmonic_half_density import JacksonChart
from local_periodic_fields_before_the_coupled_clock import ID,ZIP

op=parent.op;DEN=2**23
OUT='one_coupled_physical_clock_for_the_three_saved_spatial_torus_fields.json'
PAR='the_actual_dyadic_time_weights_of_three_full_cartesian_torus_fields.npz'


def reopen():
    p=Path('previous')
    read=lambda n:json.loads((p/n).read_text())
    rec=read(parent.OUT);bound=read('bound_complete_physical_parent.json')
    if not rec['finished'] or rec['source']!=parent.ID or bound['run']!=ID or bound['sha256']!=ZIP:raise ArithmeticError('wrong saved physical basis')
    pid,pzip=parent.ID,parent.ZIP
    try:
        parent.ID,parent.ZIP=ID,ZIP
        W,movie,labels,ep,_,_=parent.read()
    finally:parent.ID,parent.ZIP=pid,pzip
    with np.load(p/parent.PAR) as z:
        if int(z['source'])!=pid or int(z['selected'])!=rec['selected'] or not np.array_equal(z['labels'],labels):raise ArithmeticError('different spatial repair field')
        fields=z['fields'].copy();clock=z['clock'].copy();den=int(z['denominator'])
    if not np.all(np.isfinite(fields)) or den!=parent.DEN:raise ArithmeticError('invalid stored controls')
    S=rec['selected'];m0,h0=rec['choices'][S if S>=0 else 0];weights=np.zeros(3);weights[m0]=h0
    return W,movie,labels,ep,fields,clock,weights,rec


def mixture_program(data,nodes,old,weight,widen,restore):
    nr=3*len(nodes);r=[];col=[];v=[];b=[]
    def add(t,line,cap,slot):
        ix=len(b)
        for j,w in interpolation(nodes,t):
            r.extend([ix]*3);col.extend(3*j+np.arange(3));v.extend(w*line)
        if slot is not None:r.append(ix);col.append(nr+slot);v.append(-1.)
        b.append(cap)
    for t,rr in data:
        for A,y,slot in rr:
            for line,price in zip(A,y):add(t,line,-price,3 if slot is None and restore else slot)
    for j,t in enumerate(nodes):add(t,np.ones(3),widen-np.sum(old),None)
    bounds=[]
    for j in range(len(nodes)):
        bounds.extend((0,0) if j==0 else (-old[k],widen-old[k]) for k in range(3))
    bounds.extend([(0,None)]*3+([(0,.02)] if restore else []))
    c=np.r_[np.zeros(nr),1.,weight[0],weight[1],([60.] if restore else [])]
    sol=linprog(c,A_ub=coo_matrix((v,(r,col)),shape=(len(b),len(c))).tocsr(),b_ub=b,bounds=bounds,method='highs')
    info=dict(status=int(sol.status),message=sol.message,rows=len(b),weights=weight,cap=widen,restore=restore)
    if not sol.success:return None,info
    info['predicted']=sol.x[nr:].tolist()
    return np.rint(DEN*(old+sol.x[:nr].reshape(-1,3))).astype(np.int64),info


def interpolation(n,t):
    i=int(np.clip(np.searchsorted(n,t,side='right')-1,0,len(n)-2));s=(t-n[i])/(n[i+1]-n[i])
    return ((i,1-s),(i+1,s))


def at(n,arr,t):return sum(w*arr[j] for j,w in interpolation(n,t))


def main():
    ctx.prec=183;W,movie,labels,ep,fields,clock,old,previous=reopen()
    fit=parent.aff.mob.sw.fit;o=Path('world');o.mkdir(exist_ok=True)
    ts=W.raw[1];g=W.raw[2];ref=W.raw[4];qheld=W.raw[6];held=W.raw[7];geo=W.raw[8];spots=W.raw[9]
    def prep(q):return op.basis(q,labels),op.basis(q,[])
    def base(pair,t):
        if t in (0.,1.):return pair[0]
        return pair[1]+(t**6+(1-t)**6)*(pair[0]-pair[1])
    def modes(t):return sum(w*fields[:,j] for j,w in interpolation(clock,t))/parent.DEN
    def endpoint(a):
        # The modal world vectors vanish exactly at the true material labels at both ends.
        ampl=[]
        for j,k in [(0,0),(-1,-1)]:
            Z=sum(int(ai)*fields[m,j].astype(object) for m,ai in enumerate(a[k]))
            ampl.append((arb(max(sum(int(x)**2 for x in q) for q in Z)).sqrt()/(DEN*parent.DEN)).upper())
        D=(arb(ep['D'])+2*ampl[0]).upper()
        signs=[(arb(v)*arb(ep['D'])/D).lower() for v in ep['signed']]
        img=(arb(ep['image'])-sum(ampl)).lower()
        return dict(valid=bool(min(signs)>arb(3)/10 and img>0),D=str(D),signed=list(map(str,signs)),image=str(img))
    oldset=np.tile(np.rint(DEN*old).astype(np.int64),(len(clock),1));proof=endpoint(oldset)
    if not proof['valid']:raise ArithmeticError('lost real field endpoints')
    rad=np.nextafter(float((arb(proof['D'])/10).upper()),np.inf)
    worst=previous['inherited_focal_peaks'];hot=np.array([z[2:] for z in worst])
    q=fit.unique_rows(np.vstack((qheld[::9],spots[:,1:3],fit.points((33,37),.327))))
    qp=fit.unique_rows(np.vstack((g['BG'].x[::3],spots[:,1:3],fit.points((37,41),.612),hot)))
    sh=(29,33);qh=fit.points(sh);refd=op.Distribution(parent.aff.mob.af.fake(ref,qh,sh))
    J=JacksonChart(5,48);target=J.moments(refd);L=np.linalg.inv(np.linalg.cholesky(ref.at(q)))
    S=dict(finished=False,selected=None,source=ID,parent_choice=previous['selected'],reference=ref.sha,nodes=clock.tolist(),
           parent_weights=old.tolist(),parent_endpoint=proof,derivatives=[],programs=[],trials=[])
    bq,bg,bh=map(prep,(q,qp,qh));data=[]
    save=lambda:fit.report(o,OUT,S)
    work=np.unique(np.r_[clock,(clock[:-1]+clock[1:])/2,ts[::9],ts[-1],np.array(worst)[:,1]])
    for j,t in enumerate(work):
        Fm=modes(t);directions=Fm.reshape(3,-1)
        B,G,I=[base(pair,t) for pair in (bq,bg,bh)]
        c=np.einsum('k,kij->ij',old,Fm)
        Ft=movie(t,q)+B@c;Fg=movie(t,qp)+G@c
        H=(movie(t,qh)[:,1:3]+I[:,1:3]@c).reshape(*sh,2,3)
        sr,_=op.tensor_rows(Ft,B,L,25);gr,_=op.geometry_rows(Fg,G,rad,g['fun'],20)
        hr,_,_=op.laws(H,I,refd,'tail')
        d=op.Distribution(H);v,up,z,sign=J.residual(d,target)
        resp=J.test(d,z,sign)-J.test(refd,z,sign)
        if abs(resp-v)>1.e-8*(1+v):raise ArithmeticError(('wrong anchored Jackson peak',v,resp))
        world=J.test(d,z,sign,True);line=op.gather(world,I)
        rr=[(A@directions.T,y,k) for A,y,k in (*sr,*gr,*(h for h in hr if h[2]==1))]
        rr.append(((line@directions.T)[None],np.array([v]),2))
        if j in (1,len(work)//2,len(work)-1):
            # An independent smooth Cartesian direction remains nonzero at times where all saved fields happen to vanish.
            vtest=np.sin(.418+np.arange(directions.shape[1])*.53).reshape(Fm.shape[1:])*.006
            delta=(I[:,1:3]@vtest).reshape(*sh,2,3);pred=line@vtest.ravel();checks=[]
            for step in (2.**-14,2.**-16,2.**-18,2.**-20):
                vals=[J.test(op.Distribution(H+h*delta),z,sign) for h in (-step,step)]
                checks.append((vals[1]-vals[0])/(2*step))
                if len(checks)>1 and max(abs(x-pred) for x in checks[-2:])<2.e-7*(1+abs(pred)):break
            if len(checks)<2 or max(abs(x-pred) for x in checks[-2:])>=2.e-7*(1+abs(pred)):raise ArithmeticError(('point-load derivative of the true anchored chart',t,pred,checks))
            S['derivatives'].append([float(t),v,up,float(pred),checks]);save()
        data.append((t,rr))
    candidates=[oldset];S['trials'].append(dict(parent=True,endpoint=proof))
    for widen,weight in ((1.,[.22,.09]),(1.,[.5,.35]),(1.75,[.4,.2]),(2.5,[.32,.18])):
        for restore in (False,True):
            field,meta=mixture_program(data,clock,old,weight,widen,restore);S['programs'].append(meta);save()
            if field is not None:break
        if field is None:continue
        for div in (1,2,4):
            a=oldset+np.rint((field-oldset)/div).astype(np.int64)
            if any(np.array_equal(a,z) for z in candidates):continue
            prof=endpoint(a)
            if not prof['valid']:continue
            candidates.append(a);S['trials'].append(dict(program=len(S['programs'])-1,divisor=div,endpoint=prof))
        np.savez_compressed(o/'every_priced_joint_time_path_of_saved_cartesian_world_fields.npz',paths=np.stack(candidates),times=clock,denominator=DEN,source=ID)
        save()
    qf=fit.unique_rows(np.vstack((q,qheld[::2],fit.points((45,49),.273),fit.points((31,37),.719))))
    gf=fit.unique_rows(np.vstack((qp,g['BG'].x,fit.points((41,45),.881),fit.points((43,47),.887))))
    sf=(39,43);hq=fit.points(sf);targetd=op.Distribution(parent.aff.mob.af.fake(ref,hq,sf))
    JJ=JacksonChart(7,64);refmom=JJ.moments(targetd);targeth=parent.aff.op.coords(targetd.p.H)
    l=np.linalg.inv(np.linalg.cholesky(ref.at(qf)));bq,bg,bh=map(prep,(qf,gf,hq))
    tspec=np.unique(np.r_[clock,ts,held[::3],(clock[:-1]+clock[1:])/2,(np.arange(117)+.268)/117])
    tgeo=np.unique(np.r_[clock,geo[::2],(ts[:-1]+ts[1:])[::3]/2,(ts[:-1]+ts[1:])[::4]/2,(np.arange(127)+.819)/127])
    tharm=np.unique(np.r_[clock,ts[::7],np.linspace(0,1,45),(np.arange(43)+.827)/43])
    spec,geo,har=map(set,(tspec,tgeo,tharm));n=len(candidates);scores=np.zeros((n,9))
    S['grid']=[len(tspec),len(qf),len(tgeo),len(gf),len(tharm),len(hq)]
    for j,t in enumerate(np.unique(np.r_[tspec,tgeo,tharm])):
        fm=modes(t)
        if t in spec:Bt=base(bq,t)[:,1:3];T=movie(t,qf)[:,1:3]
        if t in geo:Bg=base(bg,t);F=movie(t,gf)
        if t in har:Bh=base(bh,t)[:,1:3];H=movie(t,hq)[:,1:3]
        for k,a in enumerate(candidates):
            cf=np.einsum('k,kij->ij',at(clock,a,t)/DEN,fm)
            if t in spec:
                U=l@(T+Bt@cf);ev=np.linalg.eigvalsh(U@U.swapaxes(1,2))
                scores[k,:2]=np.maximum(scores[k,:2],[1-ev[:,0].min(),ev[:,1].max()-1])
            if t in geo:
                C=F+Bg@cf
                # Each candidate retains the actual initial coefficients and the same strictly charged diameter.
                scores[k,2:5]=np.maximum(scores[k,2:5],op.geometry_rows(C,Bg,rad,g['fun'],0)[1])
            if t in har:
                d=op.Distribution((H+Bh@cf).reshape(*sf,2,3))
                h=max(abs(parent.aff.op.coords(d.p.H)-targeth));v,u,_,_=JJ.residual(d,refmom)
                scores[k,5:]=np.maximum(scores[k,5:],[h,abs(d.affinity-targetd.affinity),v,u])
        if (j+1)%40==0:S.update(priced=j+1,scores=scores.tolist());save()
    valid=[k for k in range(1,n) if max(scores[k,2:5])<1 and max(scores[k,:2])<max(scores[0,:2])-1e-9]
    jointly=[k for k in valid if np.all(scores[k,[5,6,7]]<=scores[0,[5,6,7]]+1e-9)]
    sel=min(jointly or valid,key=lambda k:max(scores[k,:2])) if valid else None
    S.update(finished=True,selected=sel,scores=scores.tolist());save()
    k=0 if sel is None else sel
    np.savez_compressed(o/PAR,source=ID,source_zip=ZIP,clock=clock,weight_denominator=DEN,weights=candidates[k],selected=-1 if sel is None else sel,parent_choice=previous['selected'])
    print('one actual time-coupled physical field with anchored harmonic density',S['grid'],scores[0].tolist(),sel,scores[k].tolist(),S['trials'][k]['endpoint'],flush=True)


if __name__=='__main__':main()

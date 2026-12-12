"""Move the saved anchored torus using low-strain normal loads for the two marked periods and the total area."""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json,os
import numpy as np
from scipy import sparse
from scipy.ndimage import gaussian_filter, maximum_filter
from scipy.optimize import linprog
from flint import ctx
import actual_anchored_density_world as anchor
from marked_period_rank_on_a_real_torus import check,check_model
from selected_anchor_torus import ANCHOR_RUN,ANCHOR_ZIP
from selected_harmonic_and_unfinished_matrix_runs import HARM_RUN,HARM_ZIP
from harm_world import Periods
from prior_conformal_metric_rays import exact_site
from actual_conformal_crossover import REPORT as CROSSREPORT,PARAMETERS as CROSSPARAMETERS,RUN as CROSSRUN,HASH as CROSSZIP
from attained_conformal_window import PARTIAL,PARENT,ARCHIVE
from corrected_crossover_window import AUDIT
law=anchor.law;movie=anchor.previous.movie
OUT='period_and_area_responses_away_from_active_strain_and_the_actual_complete_changed_torus.json'
PAR='accepted_physical_torus_after_off_peak_marked_period_area_and_active_strain_corrections.npz'
EARLY=np.array([[(3+a)/97,(70+b)/101] for a,b in ((.74993896484375,.45989990234375),(.843231201171875,.48040771484375),(.651397705078125,.24993896484375),(.6800537109375,.2445068359375))])
def pull(B,v):
    return (B.b[1].T@v[:,0]+B.b[2].T@v[:,1]).reshape(*law.SH,3)
def quantities(T,shape,B=None):
    ph=Periods(T.reshape(*shape,2,3));H=ph.H;det=np.sqrt(np.linalg.det(H));area=ph.density.mean()
    val=np.array([np.log(H[0,0]/det),H[0,1]/det,np.log(area)])
    if B is None:return val
    a=np.diag([1/H[0,0],0.])-.5*np.linalg.inv(H)
    b=np.array([[0.,.5],[.5,0.]])/det-.5*val[1]*np.linalg.inv(H)
    weights=[]
    for m in (a,b):
        z=ph.D@m@ph.D.swapaxes(-1,-2)
        weights.append(.5*np.einsum('...ij,...ij->...',z,ph.C)[...,None,None]*ph.inverse-ph.density[...,None,None]*(ph.inverse@z@ph.inverse))
    weights.append(.5*(ph.density/area)[...,None,None]*ph.inverse)
    jac=[pull(B,(2*q@ph.T/np.prod(shape)).reshape(-1,2,3)) for q in weights]
    return val,np.array(jac),float(max(ph.stats))
def modes(net,B,W,full,WF,shape):
    X=full.jets(net)[:,1:3];N=np.cross(X[:,0],X[:,1]);N=(N/np.linalg.norm(N,axis=1)[:,None]).reshape(*law.SH,3)
    F=WF@X;ev,V=np.linalg.eigh(F@F.swapaxes(1,2))
    err=np.maximum(1-ev[:,0],ev[:,1]-1).reshape(law.SH)
    guard=maximum_filter(err,size=9,mode='wrap')
    # This practical cutoff is repriced on independent sites after constructing the true world.
    mask=np.clip((.305-guard)/.042,0,1);mask=mask*mask*(3-2*mask)
    film=[];T=B.jets(net)[:,1:3];val,J,res=quantities(T,shape,B)
    def norm(z):return z/max(1.e-16,np.max(np.linalg.norm(z,axis=-1)))
    for j in range(3):
        s=(J[j]*N).sum(axis=2)
        v=mask*gaussian_filter(s,2.,mode='wrap')
        film.append(norm(v[:,:,None]*N))
    for j,sg in ((0,-1),(1,1)):
        e=sg*(ev[:,j]-1);w=np.exp((e-e.max())/.018);w/=w.sum()
        u=np.einsum('bi,bij->bj',V[:,:,j],WF);v=np.einsum('bi,bij->bj',u,X)
        G=pull(full,2*sg*w[:,None,None]*u[:,:,None]*v[:,None,:]);G=gaussian_filter(G,(2.1,2.1,0.),mode='wrap')
        film.append(norm(G-G.mean((0,1))))
    modes=np.array(film)
    response=np.einsum('aijk,bijk->ab',J,modes)
    return modes,val,response,res,int(np.count_nonzero(mask))
def observed(K,den,q,W):
    B=law.Basis(q,*law.SH,1);T=[W@B.jets(k/den)[:,1:3] for k in K]
    rows=[]
    for k,z in enumerate(T):
        for u,frame in [(0.,z)]+([(.5,(z+T[k+1])*.5)] if k<435 else []):
            ev=np.linalg.eigvalsh(frame@frame.swapaxes(-1,-2))
            for j,sg in ((0,-1),(1,1)):
                e=sg*(ev[:,j]-1);i=int(e.argmax());rows.append((float(e[i]),k,u,i))
    return T,rows
def source_meta(p):
    r=json.loads((p/anchor.OUT).read_text());old=json.loads((p/anchor.parent.OUT).read_text());c=json.loads((p/CROSSREPORT).read_text());prf=json.loads((p/PARTIAL).read_text());aud=json.loads((p/AUDIT).read_text())
    j=c['selected']
    if (prf['source'],prf['zip'],prf['selected'])!=(CROSSRUN,CROSSZIP,j) or (aud['source'],aud['archive'],aud['choice'])!=(PARENT,ARCHIVE,j) or not aud['finished'] or aud['remaining'] or aud['total_positive']!=271127410:raise ValueError('different held fixed metric')
    if not r['finished'] or r['selected']!=1 or (r['parent'],r['parent_zip'])!=(HARM_RUN,HARM_ZIP) or not old['finished'] or old['selected']!=1:raise ValueError('different physical candidate')
    row=r['trials'][1];tube=row['tube']
    if not row['endpoint']['valid'] or set(tube['certified_slabs'])!=set(range(435)) or tube['remaining_box_counts']!=[0,0] or tube['inherited']:raise ValueError('the actual whole new tube is required')
    with np.load(p/anchor.PAR,allow_pickle=False) as w,np.load(p/anchor.parent.PAR,allow_pickle=False) as old,np.load(p/CROSSPARAMETERS,allow_pickle=False) as cif:
        K=w['controls'];sha=hashlib.sha256(K.tobytes(order='C')).hexdigest();ref=cif['controls']
        if sha!=str(w['world_sha256'].item()) or int(w['choice'])!=1 or str(old['world_sha256'].item())!=r['hash'] or np.array_equal(K,old['controls']) or int(cif['choice'])!=j or hashlib.sha256(ref.tobytes(order='C')).hexdigest()!=str(cif['world_sha256'].item()):raise ValueError('physical array identity failed')
        meta={k:w[k] for k in ('spatial_denominator','reference_controls','reference_spatial_denominator','log_metric','log_metric_denominator','initial_product','clock')}
        if K.shape!=(436,97,101,3) or any(not np.array_equal(v,cif[k]) for k,v in meta.items() if k!='spatial_denominator') or any(not np.array_equal(v,old[k]) for k,v in meta.items()):raise ValueError('different frozen tensor or clock')
    return K,ref,meta,sha,row
def main(field_builder=modes,prepare=None,report_name=OUT,parameter_name=PAR,description="off_peak_period_area"):
    ctx.prec=196;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);K,cross,meta,sha,row=source_meta(p);d=int(meta['spatial_denominator']);rd=int(meta['reference_spatial_denominator']);ref=meta['reference_controls'];f=meta['log_metric'];fd=int(meta['log_metric_denominator']);pr=meta['initial_product'];w=F(int(pr[0]),8);c=F(int(pr[1]),int(pr[2]))
    info=dict(finished=False,source=ANCHOR_RUN,archive=ANCHOR_ZIP,control=sha,physical_basis=description,trials=[],selected=None)
    def save():(out/report_name).write_text(json.dumps(info))
    save()
    if prepare is None:
        info.update(model=check_model(),rank={})
        for name,Y in (('new_anchored_torus',K),('complete_conformal_crossover',cross)):
            windows,left=check(Y);full=sum(sum(F(b-a,den) for a,b,den,_,_ in v)==1 for v in windows)
            info['rank'][name]=dict(complete_slabs=full,windows=windows,unresolved=left)
            print('all-times isothermic closure defect on the actual physical torus',name,full,len(left),flush=True);save()
    else:
        info['auxiliary_chart']=prepare(meta,sha,row);save()
    del cross
    def white(q):return anchor.previous.target(q,ref,rd,float(w),float(c),f,fd)
    cert=law.parent.certified;cover=law.parent.cover;law.DEN=d;cert.DEN=d;cover.DEN=d;cert.prepare()
    raw=json.loads((p/law.parent.OUT).read_text());cap=F(*row['endpoint']['D_rational'])
    q=np.vstack([EARLY,law.grid((41,43),.19),law.grid((37,39),.59)])
    Wq=white(q);T,records=observed(K,d,q,Wq)
    knots={0,1,2,12,283,284,430,434,435}
    for e,k,u,i in sorted(records,reverse=True):
        if len(knots)>=21:break
        knots.update((k,min(435,k+1)))
    knots=sorted(knots);pos={k:i for i,k in enumerate(knots)};n=5*len(knots)
    sh=(47,53);grid=law.grid(sh,.293);B=law.Basis(grid,*law.SH,1);W=white(grid)
    fullq=law.grid(law.SH,0.);full=law.Basis(fullq,*law.SH,1);WF=white(fullq)
    flat=np.linalg.inv(W);target=quantities(np.concatenate([flat,np.zeros((len(grid),2,1))],axis=2),sh)
    fields=[];jac=[];value=[];report=[]
    for k in knots:
        v,z,j,res,mask=field_builder(K[k]/d,B,W,full,WF,sh);fields.append(v);jac.append(j);value.append(z)
        report.append(dict(knot=k,shape_response=j.tolist(),period_area=z.tolist(),response_singular=np.linalg.svd(j[:,:3],compute_uv=False).tolist(),poisson_residual=res,free_controls=mask))
    fields=np.array(fields);BQ=law.Basis(q,*law.SH,1);der={k:np.stack([Wq@BQ.jets(z)[:,1:3] for z in fields[pos[k]]],axis=1) for k in knots}
    info.update(knots=knots,loads=report,target=target.tolist());save()
    A=[];rhs=[];frozen=0
    for k in range(435):
        time=[0.,.5]+([.9998779296875] if k==0 else [])+([1.] if k==434 else [])
        for u in time:
            dt=[(i,v) for i,v in ((k,1-u),(k+1,u)) if v]
            Z=(1-u)*T[k]+u*T[k+1];ev,V=np.linalg.eigh(Z@Z.swapaxes(-1,-2))
            if not any(i in pos for i,v in dt):
                frozen=max(frozen,float(max(1-ev[:,0].min(),ev[:,1].max()-1)));continue
            for side,sg in ((0,-1),(1,1)):
                err=sg*(ev[:,side]-1);ix=np.argsort(-err)[:20];v=V[ix,:,side];a=np.einsum('bi,bij->bj',v,Z[ix])
                line=np.zeros((len(ix),n+2));line[:,-2]=-1
                for i,co in dt:
                    if i in pos:line[:,5*pos[i]:5*pos[i]+5]+=2*co*sg*np.einsum('bi,bsij,bj->bs',v,der[i][ix],a)
                A.append(sparse.csr_matrix(line));rhs.extend(-err[ix])
    line=np.zeros(n+2);line[-2]=-1;A.append(sparse.csr_matrix(line));rhs.append(-frozen)
    for i in range(len(knots)):
        for a in range(3):
            for sg in (-1,1):
                line=np.zeros(n+2);line[5*i:5*i+5]=sg*jac[i][a];line[-1]=-1;A.append(sparse.csr_matrix(line));rhs.append(-sg*(value[i][a]-target[a]))
    A=sparse.vstack(A,format='csr');base=np.vstack([q,law.grid((71,73),.219),law.grid((53,59),.719),law.grid((49,51),.561)])
    bf=law.Basis(base,*law.SH,1);wf=white(base);baseline=law.prices(K,bf,wf)
    def price_early(Y):
        t=.9998779296875;Z=white(EARLY)@law.Basis(EARLY,*law.SH,1).jets(((1-t)*Y[0]+t*Y[1])/d)[:,1:3]
        ev,V=np.linalg.eigh(Z@Z.swapaxes(-1,-2));rows=[]
        for i,pt in enumerate(EARLY):
            qp=np.rint(pt*2**28)/2**28
            for side,sg in ((0,-1),(1,1)):
                vec=V[i,:,side]@white(EARLY)[i];iv=np.rint(vec/max(abs(vec))*2**22).astype(int)
                va,s=exact_site(Y,d,ref,rd,w,c,f,fd,0,t,qp,iv);rows.append([float((sg*(va-1)).lower()),float((sg*(va-1)).upper()),s])
        return rows
    oldr=price_early(K);oldscore=max(baseline['peak'],max(r[0] for r in oldr));info.update(baseline=baseline,parent_early=oldr);save()
    def build(z):
        Y=K.astype(np.int64,copy=True)
        for k,coef,m in zip(knots,z,fields):Y[k]+=np.rint(d*np.einsum('s,sijk->ijk',coef,m)).astype(np.int64)
        return Y
    def measure(Y):
        return [quantities(B.jets(Y[k]/d)[:,1:3],sh).tolist() for k in knots]
    pending=[];seen=set()
    for trust,weight in ((.0004,.01),(.0012,.06),(.003,.1),(.005,0.)):
        opt=linprog(np.r_[np.zeros(n),1.,weight],A_ub=A,b_ub=rhs,bounds=[(-trust,trust)]*n+[(0,1),(0,2)],method='highs')
        if not opt.success:continue
        for gain in (1.,.5,.25):
            coef=np.rint(gain*opt.x[:n].reshape(-1,5)*2**26)/2**26
            if coef.tobytes() in seen or not np.any(coef):continue
            seen.add(coef.tobytes());Y=build(coef);hi=cert.diameter(Y[0]);ep=law.endpoints(Y,raw,hi)
            val=law.prices(Y,bf,wf);rays=price_early(Y);rank_values=measure(Y)
            score=max(val['peak'],max(z[1] for z in rays));j=len(info['trials']);rec=dict(coefficients=coef.tolist(),trust=trust,penalty=weight,gain=gain,endpoint=ep,spectrum=val,early_rays=rays,periods_and_logarea=rank_values,comparison=score);info['trials'].append(rec);save()
            print(description,'true shape peak',j,score,hi,ep['signed'],flush=True)
            if ep['valid'] and score<oldscore-1.e-9:pending.append((score,j,hi,coef))
    stop=int(os.environ['BOUR_SCIENCE_START'])+308*60
    for _,j,hi,z in sorted(pending,key=lambda v:v[0]):
        Y=build(z);s={k for k in knots if not np.array_equal(Y[k],K[k])};inh={k:0 for k in range(435) if hi<=cap and k not in s and k+1 not in s};rec=info['trials'][j];tube=dict(inherited=inh);rec['tube']=tube;save()
        if not movie.geometry(cover,Y,rec['endpoint'],inh,[min(434,int(z[0])) for z in rec['spectrum']['arg']],stop,tube,save,description+'-'+str(j)):continue
        info['selected']=j
        np.savez_compressed(out/parameter_name,controls=Y,choice=j,coefficients=z,nodes=np.array(knots),world_sha256=hashlib.sha256(Y.tobytes(order='C')).hexdigest(),**meta);save();break
    info['finished']=True;save();print('selected actual torus',description,info['selected'],flush=True)
if __name__=='__main__':main()

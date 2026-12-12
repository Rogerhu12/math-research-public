"""Change the true Cartesian controls of the 435-slab torus by periodic material translations, preserving a quantitative initial diameter bound."""
from fractions import Fraction as F
from math import comb,isqrt
from pathlib import Path
import hashlib,json,os
import numpy as np
from scipy.optimize import linprog
from scipy import sparse
from flint import ctx
import physical_product_coframe_update as law
import physical_bottleneck as movie
from returned_marked_physical_shears import target
from prior_conformal_metric_rays import exact_site
from actual_conformal_crossover import RUN,HASH,REPORT,PARAMETERS
from attained_conformal_window import PARTIAL,PARENT,ARCHIVE
from corrected_crossover_window import AUDIT,AUDIT_RUN,AUDIT_ZIP
OUT='integral_cartesian_shift_updates_at_the_true_peak_times_of_the_certified_conformal_torus.json'
PAR='selected_cartesian_torus_with_a_strict_initial_variance_diameter_reduction_and_its_physical_knot_controls.npz'
SHIFTS=np.array([(1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1),(3,0),(-3,0),(0,3),(0,-3)],dtype=int)
UNIT=4096
EARLY=np.array([[(3+x)/97,(70+y)/101] for x,y in [(.843231201171875,.48040771484375),(.74993896484375,.45989990234375),(.651397705078125,.24993896484375)]])
def shifted(X,s):return np.roll(X,tuple(-int(z) for z in s),axis=(0,1))
def spline_coefficients():
    return np.array([[sum((-1)**j*comb(6,j)*(3-a-j)**(5-u)*(4-a-j)**u for j in range(3-a+1)) for a in range(-2,4)] for u in range(6)],dtype=np.int64)
def separated_chord(K,s,d):
    delta=shifted(K,s)-K
    W=spline_coefficients()
    if np.min(W)<0 or not np.all(W.sum(axis=1)==120):raise ArithmeticError('wrong cardinal to Bezier conversion')
    # The directions only select rational support planes. Every subsequent projection is integral.
    mid=delta.astype(float);scale=np.maximum(np.max(abs(mid),axis=2),1.)
    v=np.rint((mid/scale[:,:,None])*2048).astype(np.int64)
    peak=int(np.max(abs(delta)))
    if peak*2048*3*14400>=2**62:raise OverflowError('spatial projection needs larger integers')
    floor=None
    for a in range(-2,4):
        for b in range(-2,4):
            p=np.sum(shifted(delta,(a,b))*v,axis=2)
            floor=p if floor is None else np.minimum(floor,p)
    target=floor*14400
    for i,j in np.argwhere(floor<=0):
        q=np.array([[int(delta[(i+a)%K.shape[0],(j+b)%K.shape[1]]@v[i,j]) for b in range(-2,4)] for a in range(-2,4)],dtype=np.int64)
        target[i,j]=int(np.min(W@q@W.T))
    m=int(np.min(target));vn=int(np.max(np.sum(v*v,axis=2)))
    if m<=0 or vn==0:return F(0)
    return F(m*m,vn*(14400*d)**2)
def initial_cap(cap,z,sep):
    assert min(z)>=0 and 0<sum(map(int,z))<UNIT
    w=F(UNIT-sum(map(int,z)),UNIT)
    variance=w*sum(F(int(v),UNIT)*q for v,q in zip(z,sep))
    bound=cap*cap-2*variance
    if bound<=0:raise ArithmeticError('impossible squared diameter')
    u=10**12;n=isqrt((bound.numerator*u*u)//bound.denominator)
    if F(n*n,u*u)<bound:n+=1
    return min(cap,F(n,u)),variance
def new_array(K,nodes,fields):
    out=K.astype(np.int64)*UNIT
    for node,row in zip(nodes,fields):
        old=K[node].astype(np.int64)
        for s,w in zip(SHIFTS,row):
            if w:out[node]+=int(w)*(shifted(old,s)-old)
    if int(np.max(abs(out)))>=2**52:raise ArithmeticError('high denominator control cannot be represented in binary64')
    return out
def white_tangents(K,d,q,W):
    B=law.Basis(q,*law.SH,1)
    return [W@B.jets(net/d)[:,1:3] for net in K]
def costs(T):
    old=None;records=[]
    for k,new in enumerate(T):
        for t,z in ((float(k),new),) if old is None else ((float(k),new),(k-.5,(old+new)*.5)):
            ev=np.linalg.eigvalsh(z@z.swapaxes(1,2))
            for side,sign in ((0,-1),(1,1)):
                err=sign*(ev[:,side]-1);i=int(np.argmax(err));records.append((float(err[i]),t,i,side))
        old=new
    return records
def active_nodes(records,old):
    ranked=sorted(records,reverse=True)
    chosen={0,1,2,434,435}
    for _,rec in old:
        k=rec['k'];chosen.update((k,min(k+1,435)))
    for error,t,i,side in ranked:
        if error<ranked[0][0]-.019 or len(chosen)>=68:break
        k=int(t);chosen.update([max(0,k-1),k,min(435,k+1)])
    return sorted(chosen)
def make_rows(K,d,q,W,nodes,times):
    movie=white_tangents(K,d,q,W);loc={k:i for i,k in enumerate(nodes)};nd=len(SHIFTS);total=nd*len(nodes)
    shifted_basis=[law.Basis((q+s/np.asarray(law.SH))%1.,*law.SH,1) for s in SHIFTS]
    changes={k:np.stack([W@b.jets(K[k]/d)[:,1:3]-movie[k] for b in shifted_basis],axis=1) for k in nodes}
    A=[];rhs=[]
    fixed=-np.inf
    for t in times:
        k=min(int(t),434);z=t-k
        ends=[(j,h) for j,h in ((k,1-z),(k+1,z)) if h]
        T=(1-z)*movie[k]+z*movie[k+1]
        ev,V=np.linalg.eigh(T@T.swapaxes(1,2))
        if not any(j in loc for j,h in ends):
            fixed=max(fixed,1-ev[:,0].min(),ev[:,1].max()-1);continue
        for sign,side in ((-1,0),(1,1)):
            err=sign*(ev[:,side]-1);ix=np.argsort(-err)[:14];v=V[ix,:,side];a=np.einsum('ni,nic->nc',v,T[ix])
            rows=np.zeros((len(ix),total+1));rows[:,-1]=-1
            for j,h in ends:
                if j in loc:rows[:,loc[j]*nd:(loc[j]+1)*nd]+=2*sign*h*np.einsum('ni,nsic,nc->ns',v,changes[j][ix],a)
            A.append(sparse.csr_matrix(rows));rhs.extend(-err[ix])
    if np.isfinite(fixed):
        a=np.zeros(total+1);a[-1]=-1;A.append(sparse.csr_matrix(a));rhs.append(-fixed)
    # The true first movie frame is a pointwise probability average with positive identity weight.
    a=np.zeros(total+1);a[:nd]=1;A.append(sparse.csr_matrix(a));rhs.append(.72)
    return sparse.vstack(A,format='csr'),np.array(rhs)
def main():
    ctx.prec=196;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    orig=json.loads((p/REPORT).read_text());prf=json.loads((p/PARTIAL).read_text());done=json.loads((p/AUDIT).read_text())
    j=orig['selected'];row=orig['trials'][j];old=prf['changed_directed_points']
    if not orig['finished'] or not row['ep']['valid'] or set(row['tube']['certified_slabs'])!=set(range(435)) or row['tube']['remaining_box_counts']!=[0,0]:raise ValueError('the original physical tube is incomplete')
    if (prf['source'],prf['zip'],prf['selected'])!=(RUN,HASH,j) or (done['source'],done['archive'],done['choice'])!=(PARENT,ARCHIVE,j) or done['remaining']!=0 or not done['finished'] or done['tolerance']!=[345,1024] or done['total_positive']!=271127410:raise ValueError('the corrected full frozen-metric cover is required')
    with np.load(p/PARAMETERS,allow_pickle=False) as z:
        K=z['controls'];meta={s:z[s] for s in ('clock','reference_controls','spatial_denominator','reference_spatial_denominator','log_metric','log_metric_denominator','initial_product')};sha=hashlib.sha256(K.tobytes(order='C')).hexdigest()
        if K.shape!=(436,97,101,3) or int(z['choice'])!=j or sha!=str(z['world_sha256'].item()):raise ValueError('different old physical world')
    with np.load(p/law.parent.PAR,allow_pickle=False) as root:
        if not np.array_equal(root['controls'][[0,-1]],meta['reference_controls']) or not np.array_equal(root['clock'],meta['clock']):raise ValueError('different held references')
    ref=meta['reference_controls'];d=int(meta['spatial_denominator']);rd=int(meta['reference_spatial_denominator']);ff=meta['log_metric'];fd=int(meta['log_metric_denominator']);prod=meta['initial_product'];w=F(int(prod[0]),8);c=F(int(prod[1]),int(prod[2]))
    cap=F(*row['ep']['D_rational']);raw=json.loads((p/law.parent.OUT).read_text());cert=law.parent.certified;cover=law.parent.cover
    def W(q):return target(q,ref,rd,float(w),float(c),ff,fd)
    known=np.array([z[1]['q'] for z in old]);more=np.vstack([EARLY,known]);dense=np.vstack([law.grid((71,73),.219),law.grid((53,59),.719),law.grid((37,41),.433)])
    near=np.vstack([((q+[a,b])%1) for q in more for a in [-.002,0,.002] for b in [-.002,0,.002]])
    scan=np.vstack([law.grid((37,41),.57),law.grid((31,33),.81),near])
    T=white_tangents(K,d,scan,W(scan));scores=costs(T);del T
    nodes=active_nodes(scores,old);hots=[]
    for _,t,i,side in sorted(scores,reverse=True):
        if i not in hots:hots.append(i)
        if len(hots)>=32:break
    hot=scan[hots];neighbors=np.vstack([(hot+a)%1 for a in [[.0015,0],[-.0015,0],[0,.0015],[0,-.0015],[.003,.003],[-.003,-.003]]])
    train=np.unique(np.vstack([scan,neighbors]),axis=0)
    times=np.unique(np.r_[np.arange(0,435.01,.5),[.9998779296875],[(z[1]['k']+z[1]['u']) for z in old]])
    A,b=make_rows(K,d,train,W(train),nodes,times)
    sep=[separated_chord(K[0].astype(np.int64),s,d) for s in SHIFTS]
    q=np.vstack([dense,near,hot,law.grid((47,43),.529),law.grid((49,51),.561)]);B=law.Basis(q,*law.SH,1);wf=W(q)
    def seam_points(net,den):
        pts=np.rint(EARLY*2**28)/2**28;time=.9998779296875;wt=W(pts);basis=law.Basis(pts,*law.SH,1)
        t=wt@basis.jets(((1-time)*net[0]+time*net[1])/den)[:,1:3]
        ev,vec=np.linalg.eigh(t@t.swapaxes(1,2));out=[]
        for i,q0 in enumerate(pts):
            for side,sg in ((0,-1),(1,1)):
                v=vec[i,:,side]@wt[i];iv=np.rint((v/np.max(abs(v)))*2**22).astype(int)
                value,rec=exact_site(net,den,ref,rd,w,c,ff,fd,0,time,q0,iv);err=sg*(value-1)
                out.append([float(err.lower()),float(err.upper()),rec])
        return out
    law.DEN=d;baseline=law.prices(K,B,wf);seam=seam_points(K,d)
    baseline_value=max(baseline['peak'],max(z[0] for z in old),max(z[0] for z in seam))
    report=dict(finished=False,source=RUN,archive=HASH,held_audit=AUDIT_RUN,held_audit_zip=AUDIT_ZIP,choice=j,base_sha=sha,old_true_rays=old,early_seam=seam,baseline=baseline,active_nodes=nodes,shifts=SHIFTS.tolist(),chord_square_lower=[str(a) for a in sep],trials=[],selected=None)
    def save():(o/OUT).write_text(json.dumps(report))
    save();print('actual material shifts and minimum initial squared chords',nodes,list(map(float,sep)),baseline,flush=True)
    pending=[];seen=set();nd=len(SHIFTS);nvar=nd*len(nodes)
    def points(Y,den):
        ans=[]
        for side,prior in enumerate(old):
            v=prior[1];value,_=exact_site(Y,den,ref,rd,w,c,ff,fd,v['k'],v['u'],v['q'],v['v'])
            ans.append(float(((2*side-1)*(value-1)).upper()))
        return ans
    for trust in [.14,.31,.58]:
        bounds=[((0,trust) if k==0 else (-trust,trust)) for k in nodes for s in SHIFTS]+[(0.,1.)]
        res=linprog(np.r_[np.zeros(nvar),1.],A_ub=A,b_ub=b,bounds=bounds,method='highs')
        if not res.success:continue
        for gain in (1.,.5,.25,.125):
            field=np.rint(res.x[:-1].reshape(len(nodes),nd)*gain*UNIT).astype(np.int64)
            if not np.any(field[0]):field[0,0]=1
            if field.tobytes() in seen:continue
            seen.add(field.tobytes());Y=new_array(K,nodes,field);hi,var=initial_cap(cap,field[0],sep)
            den=d*UNIT;law.DEN=den;cert.DEN=den;cover.DEN=den
            ep=law.endpoints(Y,raw,hi);sp=law.prices(Y,B,wf);pts=points(Y,den)
            edge=seam_points(Y,den);cost=max(sp['peak'],max(pts),max(z[1] for z in edge));idx=len(report['trials'])
            tr=dict(trust=trust,gain=gain,coefficients=field.tolist(),initial_variance_lower=str(var),diameter_upper=str(hi),endpoint=ep,spectrum=sp,old_site_signed_upper=pts,early_directed=edge,combined_cost=cost)
            report['trials'].append(tr);save();print('new integer Cartesian torus, strict diameter and frozen three-Gram peak',idx,str(hi),ep['signed'],cost,flush=True)
            if ep['valid'] and cost<baseline_value-1.e-9:pending.append((cost,idx,field,hi))
    law.DEN=d*UNIT;cert.DEN=law.DEN;cover.DEN=law.DEN;cert.prepare()
    stop=int(os.environ['BOUR_SCIENCE_START'])+308*60
    for _,idx,field,hi in sorted(pending,key=lambda a:a[0]):
        tr=report['trials'][idx];Y=new_array(K,nodes,field);changed={k for k in nodes if not np.array_equal(Y[k],K[k].astype(np.int64)*UNIT)}
        inherited={k:0 for k in range(435) if k not in changed and k+1 not in changed and hi<=cap}
        hot=[min(434,int(v[0])) for v in tr['spectrum']['arg']]
        tube=dict(inherited=inherited);tr['tube']=tube;save()
        if not movie.geometry(cover,Y,tr['endpoint'],inherited,hot,stop,tube,save,'sparse-integral-physical-shifts-'+str(idx)):continue
        tr['changed_nodes']=sorted(changed);report['selected']=idx;meta['spatial_denominator']=d*UNIT
        np.savez_compressed(o/PAR,controls=Y,choice=idx,coefficients=field,nodes=nodes,shifts=SHIFTS,unit=UNIT,world_sha256=hashlib.sha256(Y.tobytes(order='C')).hexdigest(),**meta)
        save();break
    report['finished']=True;save();print('selected physically averaged rolling movie',report['selected'],flush=True)
if __name__=='__main__':main()

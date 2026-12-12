"""Change the physical ellipsoids and their initial scale on one previously priced, fixed full symmetric tensor."""
from pathlib import Path
from fractions import Fraction as F
import json
import numpy as np
from scipy.optimize import linprog
from flint import ctx
import joint_spatial_and_material_tensor as fit
import actual_free_terminal_driver as terminal
from completed_free_terminal_matrix import PARENT,ARCHIVE,PRICE,MATRIX
from completed_three_component_metrics import STATIC_RUN,STATIC_HASH,STATIC_REPORT
from actual_peak_world_identity import RUN,HASH,REPORT,PARAMETERS
law=fit.law
affine=fit.affine
U=affine.U
I6=affine.entries(np.eye(3))
POS=fit.UNIT
OUT='true_signed_spatial_matrix_changes_of_the_two_sided_rolling_torus_on_a_frozen_symmetric_material_tensor.json'
PAR='retained_true_spatial_matrix_change_and_the_frozen_complete_static_tensor_of_the_rolling_torus.npz'

def interpolate(net,kn,t):
    i,u=affine.material(t,kn)
    return (1-u)*net[i]+u*net[i+1]

def add(rows,kn,t,a,beta,error,rhs):
    i,u=affine.material(t,kn);m=6*len(kn)
    cols=[*range(6*i,6*i+12),m,m+1];vals=np.r_[(1-u)*a,u*a,beta,error]
    rows.add(cols,vals,rhs)

def violations(kn,Q,beta,delta,rows,always=False):
    old=affine.matrix(Q/U);times=np.arange(len(Q))
    shift=np.stack([np.interp(times,kn,delta[:,j]) for j in range(6)],axis=-1)
    ev,V=np.linalg.eigh(old+affine.matrix(shift));lo=ev[:,0];hi=ev[:,2]
    gap=2*lo-hi-beta/U
    # Every exchange row is a necessary directional test. Exact integer projection below pays all unit directions.
    ids=np.unique(np.r_[np.arange(0,len(Q),13),np.asarray(kn,dtype=int),len(Q)-1]) if always else np.flatnonzero(gap < -2.e-8)
    if not always and len(ids)>300:ids=ids[np.argsort(gap[ids])[:300]]
    for k in ids:
        a=affine.coeff(V[k,:,-1])-2*affine.coeff(V[k,:,0])
        add(rows,kn,k,a,0.,0.,-beta/U-np.dot(a,Q[k]/U))
    return len(ids),float(gap.min())

def active_rows(kn,K,ref,Q,beta,h,units,w,c,q,frames,ports):
    B,b,_,g=fit.coframe(q,ref,w,c,1);W=np.linalg.inv(np.linalg.cholesky(fit.metric(g,b,h,units)))
    m=6*len(kn);rows=affine.Rows(m+2)
    for t in frames:
        X=W@affine.frames(K,t,B);P=fit.at(Q,t);ev,V=np.linalg.eigh(X@P@X.swapaxes(1,2))
        for side,sg in ((0,-1.),(1,1.)):
            ids=np.argsort(sg*ev[:,side])[-38:]
            z=(V[ids,:,side,None].swapaxes(1,2)@X[ids])[:,0];aa=affine.coeff(z)
            for idx,a in zip(ids,aa):add(rows,kn,t,sg*a,sg*np.dot(a,I6),-1.,sg*(1-ev[idx,side]))
    scale=beta/U;T=affine.matrix(Q[-1]/U)
    def pay(d,p):return terminal.centered_signs(ports,(T+affine.matrix(d+p*I6))/(scale+p))
    baseline=pay(np.zeros(6),0.);fd=2.e-5
    jac=np.array([(pay(fd*u,0.)-pay(-fd*u,0.))/(2*fd) for u in np.eye(6)]).T
    js=(pay(np.zeros(6),fd)-pay(np.zeros(6),-fd))/(2*fd)
    for v,a,b,tgt in zip(baseline,jac,js,(.30015,.30015,.00005)):
        add(rows,kn,kn[-1],-a,-b,0.,v-tgt)
    violations(kn,Q,beta,np.zeros((len(kn),6)),rows,True)
    return rows

def solve(kn,rows,Q,beta,trust):
    m=6*len(kn);bounds=[(0.,0.)]*6+[(-trust,trust)]*(m-6)+[(-min(.14,2*trust),min(.14,2*trust)),(0.,1.)]
    cost=np.r_[np.zeros(m+1),1.];best=None
    for j in range(12):
        r=linprog(cost,A_ub=rows.sparse(),b_ub=np.asarray(rows.rhs),bounds=bounds,method='highs')
        if not r.success:break
        d=r.x[:m].reshape(-1,6);b=r.x[m];n,worst=violations(kn,Q,beta,d,rows);best=(d,b,r.fun,worst,j+1)
        if not n:break
    return best

def realized(kn,Q,beta,d,b,gain):
    bi=beta+int(np.rint(U*b*gain));raw=Q+np.rint(U*gain*np.asarray([interpolate(d,kn,t) for t in range(len(Q))])).astype(np.int64)
    raw+=(bi-beta)*I6.astype(np.int64);raw[0]=bi*I6
    if bi<=0:raise ArithmeticError('invalid actual initial scale')
    arr=[];proof=[];largest=0
    for i,v in enumerate(raw):
        M=affine.matrix(v)
        if i==0:lo,hi=bi,bi
        else:lo,hi=affine.lohi_int(M)
        fix=max(0,hi+bi-2*lo,1-lo);M=M+fix*np.eye(3,dtype=np.int64);lo+=fix;hi+=fix
        if not(lo>0 and hi<=2*lo-bi):raise ArithmeticError('continuous physical reach cone failed')
        largest=max(largest,fix);arr.append(affine.entries(M));proof.append([lo,hi,1])
    return np.array(arr),bi,np.array(proof),float(largest/U)

def main():
    ctx.prec=190;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    d=json.loads((p/STATIC_REPORT).read_text());base=json.loads((p/PRICE).read_text());j=base['selected'];geo=json.loads((p/REPORT).read_text());gj=geo['selected'];gc=geo['trials'][gj]
    if not(d['finished'] and d['original_terminal_run']==PARENT and d['original_terminal_zip']==ARCHIVE and d['selected'] is None and len(d['trials'])==6 and not any(z['physical_change'] for z in d['trials'])):raise ValueError('missing unchanged six-metric comparison')
    if j is None or not base['finished'] or base['source']!=RUN or base['source_sha256']!=HASH or not base['candidates'][j]['endpoint']['valid'] or gc['tube']['remaining_box_counts']!=[0,0] or set(gc['tube']['certified_slabs'])!=set(range(435)):raise ValueError('incorrect physical predecessor')
    target=d['trials'][1];h=np.array(target['tensor_integer'],dtype=np.int64);units=np.array(d['units'])
    if h.shape!=(1+3*fit.C,) or np.any(units!=[8.,2.]) or not .34671<target['parent_on_new_metric']['peak']<.34673:raise ValueError('unknown frozen tensor')
    with np.load(p/law.parent.PAR,allow_pickle=False) as z:ref=z['controls'][[0,-1]];clock=z['clock']
    with np.load(p/PARAMETERS,allow_pickle=False) as z:
        K=z['controls'];prod=tuple(int(z[s]) for s in ('weight_eighths','scalar_numerator','scalar_denominator'))
        if int(z['choice'])!=gj or int(z['spatial_denominator'])!=law.DEN or not np.array_equal(z['clock'],clock) or not np.array_equal(z['reference_controls'],ref):raise ValueError('different physical quintics')
    with np.load(p/MATRIX,allow_pickle=False) as z:
        Q=z['matrices'];beta=int(z['initial_scalar_numerator']);proof=z['rational_rolling_bounds']
        if int(z['source'])!=RUN or int(z['choice'])!=j or int(z['matrix_denominator'])!=U or not np.array_equal(clock,z['clock']) or Q.shape!=(1741,6) or proof.shape!=(1741,3) or any(l<=0 or v>2*l-beta or a!=1 for l,v,a in proof):raise ValueError('incorrect physical matrix law')
    w=prod[0]/8;c=prod[1]/prod[2];world=json.loads((p/law.parent.OUT).read_text());ports=terminal.data(K,world,gc['endpoint'])
    rec=target['parent_on_new_metric'];hot=[];peaks=[]
    for v in d['trials']:
        for k,u,pt in v['parent_on_new_metric']['worst']:
            peaks.append(4*(k+u))
            for a in (-.003,0.,.003):
                for b in (-.003,0.,.003):hot.append(np.mod(np.array(pt)+[a,b],1.))
    fine=np.vstack([law.grid((71,73),.219),law.grid((53,59),.719),law.grid((37,41),.433)]);hq=law.grid((39,43),.421)
    q=np.unique(np.vstack([law.grid((51,53),.349),law.grid((37,41),.617),hot]),axis=0)
    kn=np.unique(np.r_[0.,np.arange(0,1741,83),1740.,peaks]);ts=np.unique(np.r_[kn,np.arange(0,1741,19),.5*(kn[:-1]+kn[1:])])
    rows=active_rows(kn,K,ref,Q,beta,h/POS,units,w,c,q,ts,ports)
    out=dict(finished=False,original_terminal_run=PARENT,original_terminal_zip=ARCHIVE,static_source=STATIC_RUN,static_archive=STATIC_HASH,static_trial=1,initial_scalar=beta,units=units.tolist(),original_independent=rec,trials=[],selected=None)
    def save():(o/OUT).write_text(json.dumps(out))
    save()
    for trust in (.035,.09,.17):
        model=solve(kn,rows,Q,beta,trust)
        if model is None:continue
        delta,db,obj,gap,rounds=model
        for gain in (1.,.5,.25):
            Qn,bi,pr,maxfix=realized(kn,Q,beta,delta,db,gain)
            ep=terminal.endpoints(Qn[-1],bi,ports);idx=len(out['trials']);distinct=not np.array_equal(Q,Qn)
            anis=float(np.max(abs((Qn-Q)-(Qn-Q)[:,:1]*I6))/U)
            row=dict(trust=trust,gain=gain,physical_change=distinct,anisotropy=anis,objective=obj,exchange_rounds=rounds,last_preprojection_gap=gap,max_integer_repair=maxfix,endpoint=ep,initial_scalar=bi,tensor_integer=h.tolist())
            out['trials'].append(row);save()
            if not ep['valid'] or not distinct:continue
            old,new=fit.prices(K,ref,w,c,Q,Qn,h/POS,units,fine,hq)
            if abs(old['peak']-rec['peak'])>2.e-10 or abs(old['period']-rec['period'])>2.e-10:raise ArithmeticError('different fixed material tensor at repricing')
            row.update(parent_on_new_metric=old,changed_on_new_metric=new);save()
            print('full six physical components on the same retained static tensor',idx,old,new,anis,ep,flush=True)
            pick=out['selected']
            if new['peak']<old['peak']-1.e-8 and (pick is None or new['peak']<out['trials'][pick]['changed_on_new_metric']['peak']):
                out['selected']=idx
                np.savez_compressed(o/PAR,metric_integer=h,metric_denominator=POS,coordinate_units=units,static_grid=fit.SH,initial_product=prod,matrices=Qn,matrix_denominator=U,original_matrices=Q,clock=clock,choice=idx,initial_scalar=bi,source=PARENT,rational_rolling_bounds=pr)
                save()
    out['finished']=True;save();print('selected actual freely signed spatial field',out['selected'],flush=True)
if __name__=='__main__':main()

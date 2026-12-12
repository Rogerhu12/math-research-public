"""Change the fully certified physical stress half-step using a scalar initial map and a free terminal spatial form."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,json
import numpy as np
from flint import arb,ctx
import rolling_spatial_ellipsoid as model
from actual_peak_world_identity import RUN,HASH,REPORT,PARAMETERS
from fixed_metric_rayleigh_witnesses import witnesses
from exact_product_metric_window import complete_window
law=model.law
OUT='free_terminal_spatial_form_on_the_changed_and_certified_third_stress_half_step.json'
PAR='free_terminal_positive_spatial_forms_and_frozen_two_actual_original_torus_sections.npz'

def aa(x):return arb(x.numerator)/x.denominator
def data(K,world,parent):
    cert=law.parent.certified;marks=[]
    for group in world['weighted_marks']:
        rows=[]
        for p in group['points']:
            rows.append([[aa(x) for x in cert.exact_point(K[i],p)] for i in (0,-1)])
        marks.append((rows,group['weights']))
    ends=[[aa(x) for x in cert.exact_point(K[-1],p)] for p in parent['terminal_pair']]
    return marks,ends,F(*parent['D_rational'])
def centered_signs(data,P):
    marks,ends,D=data;L=np.linalg.cholesky(P);out=[]
    for sign,(row,weights) in zip((1,-1),marks):
        x=np.array(row,dtype=float);w=np.asarray(weights,dtype=float);w=w/w.sum()
        a=x[:,0];b=x[:,1]@L;a=a-w@a;b=b-w@b
        H=a.T@(w[:,None]*b);U,s,V=np.linalg.svd(H)
        cross=s[0]+s[1]+np.sign(np.linalg.det(U@V))*sign*s[2]
        out.append(np.sqrt(max(0.,np.sum(w[:,None]*(a*a+b*b))-2*cross))/float(D))
    z=np.array(ends,dtype=float);out.append((np.linalg.norm((z[1]-z[0])@L)/float(D)-1)/2)
    return np.array(out)
def endpoints(Q,beta,ports):
    marks,ends,cap=ports;M=[[arb(int(x))/model.U for x in v] for v in model.matrix(Q)]
    B=[[arb(0) for _ in range(3)] for _ in range(3)]
    for i in range(3):
        for j in range(i+1):
            s=M[i][j]-sum((B[i][k]*B[j][k] for k in range(j)),arb(0))
            B[i][j]=s.sqrt() if i==j else s/B[j][j]
    def changed(x):return [sum((x[k]*B[k][j] for k in range(3)),arb(0)) for j in range(3)]
    scale=(arb(beta)/model.U).sqrt();D=scale*aa(cap);signs=[]
    for sign,(row,w) in zip((1,-1),marks):
        a=[[v*scale for v in x[0]] for x in row];b=[changed(x[1]) for x in row]
        u,v,c=law.parent.certified.quadratic(a,b,dict(labels=list(range(len(a))),weights=w,sign=sign))
        gap=u+v-2*c;signs.append((gap.sqrt()/D).lower() if gap>0 else arb(0))
    e=[changed(x) for x in ends];image=((sum(((x-y)**2 for x,y in zip(*e)),arb(0)).sqrt()-D)/2).lower()
    return dict(valid=bool(min(signs)>arb(3)/10 and image>0),D=str(D.upper()),radius=str((D/10).lower()),signed=list(map(str,signs)),image=str(image))

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);ctx.prec=195
    world=json.loads((p/law.parent.OUT).read_text());product=json.loads((p/law.OUT).read_text());receipt=json.loads((p/REPORT).read_text());ix=receipt['selected']
    if ix!=3 or receipt['trials'][ix]['bank']!=3 or receipt['trials'][ix]['gain']!=.5 or not receipt['finished']:raise ValueError('changed stress half-step not identified')
    trial=receipt['trials'][ix];geo=trial['tube']
    if geo['remaining_box_counts']!=[0,0] or set(geo['certified_slabs'])!=set(range(435)) or not trial['endpoint']['valid']:raise ValueError('own full geometry required')
    with np.load(p/law.parent.PAR,allow_pickle=False) as z:ref=z['controls'][[0,-1]].copy();clock=z['clock'].copy()
    with np.load(p/PARAMETERS,allow_pickle=False) as z:
        K=z['controls'].copy();w=F(int(z['weight_eighths']),8);c=F(int(z['scalar_numerator']),int(z['scalar_denominator']))
        if int(z['choice'])!=ix or int(z['spatial_denominator'])!=law.DEN or not np.array_equal(z['clock'],clock) or not np.array_equal(z['reference_controls'],ref):raise ValueError('control net or reference identity changed')
        if hashlib.sha256(K.tobytes(order='C')).hexdigest()!=str(z['net_sha256'].item()):raise ValueError('physical Cartesian controls mismatched')
    if w!=F(product['weight_eighths'],8) or c!=F(product['scalar_numerator'],product['scalar_denominator']):raise ValueError('different frozen product metric')
    wf,cf=float(w),float(c);den=law.DEN;hd=np.ones(4*(len(K)-1)+1,dtype=np.int64)
    def basis(q):
        b=law.Basis(q,*law.SH,1);g,_=law.metric(b.jets(ref[0]/den),b.jets(ref[1]/den),wf)
        return b,cf*g
    def intrinsic(sh,off):
        b,g=basis(law.grid(sh,off));T=np.zeros((len(g),2,3));T[:,:,:2]=np.linalg.cholesky(g)
        h=model.Periods(T.reshape(*sh,2,3)).H;return b,np.linalg.inv(np.linalg.cholesky(h/np.sqrt(np.linalg.det(h))))
    dense=np.vstack([law.grid((71,73),.219),law.grid((53,59),.719),law.grid((37,41),.433)])
    hot=[];kn=set(range(0,len(hd)-1,70))|{len(hd)-1}
    for pr in (trial['actual'],product['independent_parent']):
        for i,u,j in pr['arg']:
            for dt in (-7.,0.,7.):kn.add(max(0,min(len(hd)-1,int(round(4*(i+u)+dt)))))
            for d in ((0.,0.),(.002,0.),(-.002,0.),(0.,.002),(0.,-.002)):hot.append((dense[j]+np.array(d))%1.)
    kn=np.array(sorted(kn));q=np.vstack([law.grid((39,43),.337),law.grid((31,37),.691),hot]);B,g=basis(q);W=np.linalg.inv(np.linalg.cholesky(g))
    ts=np.unique(np.r_[kn,np.arange(0,len(hd)-1,19),.5*(kn[1:]+kn[:-1])])
    samples=[(float(t),1.,W@model.frames(K,t,B)) for t in ts]
    sh=(37,41);bh,h0=intrinsic(sh,.339);hrows=[]
    for t in kn:
        h,der=model.logp(model.frames(K,t,bh).reshape(*sh,2,3),h0);hrows.append((t,h,der))
    ports=data(K,world,trial['endpoint']);eye=np.eye(3);ids=model.entries(eye);baseline=centered_signs(ports,eye);fd=2.e-5
    jac=np.array([(centered_signs(ports,eye+fd*model.matrix(v))-centered_signs(ports,eye-fd*model.matrix(v)))/(2*fd) for v in np.eye(6)]).T
    if any(abs(float(arb(v))-a)>2.e-6 for a,v in zip(baseline[:2],trial['endpoint']['signed'])):raise ArithmeticError('signed objective disagrees with genuine endpoints')
    terminal=list(zip(baseline,jac,[.3003,.3003,.0001]))
    laws=[np.tile(ids.astype(np.int64)*model.U,(len(hd),1))];details=[None];valid=[0]
    for trust,weight in ((.055,0.),(.105,.22),(.15,.8)):
        sol=model.fit(kn,hd,1,samples,hrows,trust,weight,terminal=terminal)
        if sol is None:continue
        s,b,hist=sol
        for gain in (1.,.5,.25):
            Q,bi,pf=model.realized(kn,ids+gain*(s-ids),1+gain*(b-1),hd,free_end=True)
            if any(np.array_equal(Q,a) for a in laws):continue
            ep=endpoints(Q[-1],bi,ports);laws.append(Q);details.append(dict(endpoint=ep,beta=bi,rolling=pf,trust=trust,weight=weight,gain=gain,history=hist))
            if ep['valid']:valid.append(len(laws)-1)
    _,iref=intrinsic((43,47),.423);rows=model.independent(K,hd,1,laws,dense,iref,wf,cf,reference=ref)
    feasible=[j for j in valid if j and rows[j]['peak']<rows[0]['peak']-1.e-8];pick=min(feasible,key=lambda j:rows[j]['peak'],default=None)
    ret=dict(finished=pick is None,source=RUN,source_sha256=HASH,selected=pick,rows=rows,candidates=[None if d is None else {k:v for k,v in d.items() if k!='rolling'} for d in details])
    def save():(o/OUT).write_text(json.dumps(ret))
    save();print('free terminal spatial metric after the full stress half-step',pick,[(r['peak'],r['marked_period']) for r in rows],flush=True)
    if pick is None:return
    sel=details[pick];Q=laws[pick];np.savez_compressed(o/PAR,matrices=Q,matrix_denominator=model.U,clock=clock,initial_scalar_numerator=sel['beta'],rational_rolling_bounds=np.array(sel['rolling']),source=RUN,choice=pick)
    point=witnesses(K,ref,w,c);old=max(a[0] for a in point);new=rows[pick]['peak']
    epsilon=F((old.numerator*256-1)//old.denominator,256) if new+1/512<float(old) else F(int(np.ceil(128*(new+.012))),128)
    ret.update(exact_parent=[v[1] for v in point],proposed=[epsilon.numerator,epsilon.denominator]);save()
    v,l,left=complete_window(K,ref,w,c,epsilon,reciprocal=hd,affine=Q/model.U)
    ret.update(finished=True,complete=left==0,visits=v,leaf_count=l,unresolved=left,strict_global_improvement=bool(left==0 and epsilon<old));save()
    print('continuous free terminal tensor on the attained stress half-step',v,l,left,epsilon,ret['strict_global_improvement'],flush=True)
if __name__=='__main__':main()

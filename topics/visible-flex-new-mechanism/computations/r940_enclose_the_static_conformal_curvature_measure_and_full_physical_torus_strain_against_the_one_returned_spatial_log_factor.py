"""Enclose the actual static log-conformal material metric, its Gauss curvature and the changed physical movie."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,json,math
import numpy as np
from scipy.optimize import minimize
from flint import arb,ctx
import physical_product_coframe_update as law
import true_product_reference_curvature as curvature
import physical_bottleneck as pair
from exact_product_metric_window import complete_window
from actual_conformal_crossover import RUN,HASH,REPORT,PARAMETERS
OUT='curvature_mass_and_complete_material_strain_of_the_physical_crossover_with_its_frozen_conformal_metric.json'
def af(q):return arb(q.numerator)/q.denominator
def exact_site(K,den,ref,rd,w,c,h,hd,k,u,q,iv):
    C=law.parent.certified;u=F(float(u));v=list(map(F,map(int,iv)))
    def tangent(net):
        a=C.exact_point(net,q,1,0);b=C.exact_point(net,q,0,1)
        return [x*v[0]+y*v[1] for x,y in zip(a,b)]
    left=tangent(K[k]);right=tangent(K[min(k+1,len(K)-1)]);t=[(1-u)*x+u*y for x,y in zip(left,right)]
    g=c*((1-w)*sum(z*z for z in tangent(ref[0]))+w*sum(z*z for z in tangent(ref[1])))
    ray=F(rd,den)**2*sum(z*z for z in t)/g
    C.marks.N,C.marks.M=h.shape
    fq=C.marks.exact_at(np.repeat(h[:,:,None],3,axis=2),[F(float(x)) for x in q])[0]/hd
    value=af(ray)*(-af(fq)).exp()
    return value,dict(k=int(k),u=float(u),q=list(map(float,q)),v=list(map(int,iv)),rational_before_log=[str(ray.numerator),str(ray.denominator)],logfactor=[str(fq.numerator),str(fq.denominator)],value=str(value))
def choose(K,den,ref,rd,w,c,h,hd,m):
    dense=np.vstack([law.grid((71,73),.219),law.grid((53,59),.719),law.grid((37,41),.433)])
    out=[]
    for side,(k,u,j) in enumerate(m['arg']):
        sign=1 if side else -1
        def value(q):
            b=law.Basis((q%1).reshape(1,2),*law.SH,1);bf=law.Basis((q%1).reshape(1,2),*h.shape,0);g,_=law.metric(b.jets(ref[0]/rd),b.jets(ref[1]/rd),float(w));W=np.linalg.inv(np.linalg.cholesky(float(c)*g[0]))
            T=((1-u)*b.jets(K[k]/den)+u*b.jets(K[min(k+1,len(K)-1)]/den))[0,1:3];M=W@T
            z,V=np.linalg.eigh(M@M.T);f=bf.jets(h/hd).item();return z[side]*np.exp(-f),V[:,side]@W
        p=dense[j];res=minimize(lambda x:-sign*value(x)[0],p,method='Nelder-Mead',options=dict(maxiter=85,xatol=2e-10,fatol=2e-12,initial_simplex=np.array([p,p+[.002,0],p+[0,.002]])))
        q=(np.rint((res.x%1)*(1<<26))/(1<<26))%1.;v=value(q)[1];iv=np.rint(v/np.max(abs(v))*(1<<22)).astype(int)
        ray,rec=exact_site(K,den,ref,rd,w,c,h,hd,k,u,q,iv);err=sign*(ray-1)
        out.append([math.nextafter(float(err.lower()),-math.inf),rec])
    return out
def main():
    ctx.prec=200;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    proof=json.loads((p/REPORT).read_text());j=proof['selected']
    if j is None:raise ValueError('the conformal crossover did not select a physical world')
    row=proof['trials'][j]
    if not proof['finished'] or j is None or not row['ep']['valid'] or row['tube']['remaining_box_counts']!=[0,0] or set(row['tube']['certified_slabs'])!=set(range(435)):raise ValueError('whole new physical path required')
    with np.load(p/law.parent.PAR,allow_pickle=False) as z:ref=z['controls'][[0,-1]];clock=z['clock']
    with np.load(p/PARAMETERS,allow_pickle=False) as z:
        Y=z['controls'];h=z['log_metric'];hd=int(z['log_metric_denominator']);den=int(z['spatial_denominator']);rd=int(z['reference_spatial_denominator']);prod=tuple(map(int,z['initial_product']))
        if hashlib.sha256(Y.tobytes(order='C')).hexdigest()!=str(z['world_sha256'].item()) or not np.array_equal(h.ravel(),np.asarray(row['f'],dtype=np.int64)):raise ValueError('stored physical or pure log controls differ from the selected record')
        if int(z['choice'])!=j or not np.array_equal(clock,z['clock']) or not np.array_equal(ref,z['reference_controls']) or h.shape!=(9,11) or rd!=law.DEN or np.max(abs(h))>=2*hd or hd&(hd-1):raise ValueError('frozen physical or spatial controls changed')
    worlds,_=pair.recover(p,ref,clock,prod);w=F(prod[0],8);c=F(prod[1],prod[2]);qs=[choose(X,rd,ref,rd,w,c,h,hd,u) for X,u in zip(worlds,row['donors_at_same_metric'])];new=choose(Y,den,ref,rd,w,c,h,hd,row['independent'])
    olds=[max(x[0] for x in y) for y in qs];old=F(float(min(olds)));fresh=max(row['independent']['peak'],max(x[0] for x in new));threshold=F((old.numerator*1024-1)//old.denominator,1024) if fresh+.003<float(old) else F(int(np.ceil(128*(fresh+.018))),128)
    Path('static-log-factor.meta').write_text(f'{h.shape[0]} {h.shape[1]} {hd}\n'+' '.join(str(int(x)) for x in h.ravel())+'\n')
    curvature.OUT='scratch_basis_curvature_driver.json';curvature.main()
    pp=o/curvature.OUT;cr=json.loads(pp.read_text());pp.unlink()
    ret=dict(finished=False,source=RUN,zip=HASH,selected=j,positive_curvature_mass=cr['signed_integral_interval'],positive_mass_above_four_pi=cr['positive_mass_exceeds_four_pi'],curvature_visits=cr['pointwise_visits'],curvature_positive=cr['passed'],curvature_remaining=cr['remaining'],normalized_curvature_bound=cr['normalized_max_on_certified_pieces'],old_directed_points=qs,changed_directed_points=new,relative_tolerance=[threshold.numerator,threshold.denominator],endpoints=row['ep'])
    def save():(o/OUT).write_text(json.dumps(ret))
    save();print('true conformal metric curvature and old/new directed rays',ret['positive_curvature_mass'],ret['curvature_remaining'],ret['normalized_curvature_bound'],olds,fresh,threshold,flush=True)
    header=Path('frozen_product_tile.hpp');hold=header.read_text();cpp=Path('joined_metric.cpp');before=cpp.read_text()
    oldline='I lo=(I(1)-I(tolerance))*I(factor),hi=(I(1)+I(tolerance))*I(factor);';point='    rest.open("world/continuous-joined-material-boxes-remaining.txt");'
    if hold.count(oldline)!=1 or before.count(point)!=1:raise ValueError('unknown material tensor kernel')
    header.write_text('#include "static_log_factor.hpp"\n'+hold.replace(oldline,'I hq=exp_logjet(logjet(i,j,I(t.x0,t.x1),I(t.y0,t.y1),0,0));I lo=(I(1)-I(tolerance))*I(factor)*hq,hi=(I(1)+I(tolerance))*I(factor)*hq;'))
    cpp.write_text(before.replace(point,point+'\n    read_logfactor();'))
    try:v,n,left=complete_window(Y,ref,w,c,threshold,net_den=den,reference_den=rd)
    finally:header.write_text(hold);cpp.write_text(before)
    ret.update(finished=True,complete=left==0,visits=v,leaves=n,remaining=left,strict_below_both=left==0 and threshold<old);save()
    print('full same-frozen conformal tensor and true physical crossover',v,n,left,threshold,ret['strict_below_both'],flush=True)
if __name__=='__main__':main()

"""Compare two distinct fully rolling three-dimensional torus movies on their unchanged intrinsic conformal tensor."""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json,math
import numpy as np
from scipy.optimize import minimize
from flint import ctx
from spatial_patch_blend import law,target
from prior_conformal_metric_rays import exact_site
from actual_two_new_physical_tori import NEWREPORT,NEWPAR,NEWRUN,NEWZIP,REPORT,PARAMETERS,RUN,ZIP
from mixed_material_comparison import comparison
OUT='whole_signed_spectral_decrease_from_the_actual_knot_gain_torus_to_the_spatially_variable_blend_on_one_fixed_metric.json'
def directed(K,d,ref,rd,w,c,f,fd,k,q,side,sc):
    def ray(p):
        p=(p%1.).reshape(1,2);B=law.Basis(p,*law.SH,1);W=target(p,ref,rd,float(w),float(c),f,fd)[0]
        Z=float(sc)*W@B.jets(K[k]/d)[0,1:3];e,U=np.linalg.eigh(Z@Z.T)
        return e[side],U[:,side]@W
    sign=2*side-1
    fit=minimize(lambda p:-sign*ray(p)[0],q,method='Nelder-Mead',options=dict(maxiter=120,xatol=1e-10,fatol=1e-12,initial_simplex=np.array([q,q+[.001,0],q+[0,.001]])))
    p=(np.rint((fit.x%1.)*2**26)/2**26)%1
    v=ray(p)[1];v=np.rint(v/max(abs(v))*2**22).astype(int)
    z,data=exact_site(K,d,ref,rd,w,c,f,fd,k,0.,p,v)
    e=sign*(z*sc.numerator**2/sc.denominator**2-1.)
    return [math.nextafter(float(e.lower()),-math.inf),data]
def main():
    ctx.prec=210;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    states=[json.loads((p/n).read_text()) for n in (REPORT,NEWREPORT)]
    tr=[v['trials'][v['selected']] for v in states]
    if any(v['selected']!=0 or not v['finished'] for v in states):raise ValueError('different selected worlds')
    for j,r in enumerate(tr):
        if not r['endpoint']['valid'] or set(r['tube']['certified_slabs'])!=set(range(435)) or r['tube']['remaining_box_counts']!=[0,0]:raise ValueError('missing actual full physical tube')
    if len(tr[0]['tube']['inherited']) or len(tr[1]['tube']['inherited'])!=355:raise ValueError('unique actual tube ledgers changed')
    with np.load(p/PARAMETERS,allow_pickle=False) as a,np.load(p/NEWPAR,allow_pickle=False) as b:
        for n in ('clock','reference_controls','spatial_denominator','reference_spatial_denominator','log_metric','log_metric_denominator','initial_product'):
            if not np.array_equal(a[n],b[n]):raise ValueError('different reference or physical clock')
        Y=a['controls'];X=b['controls'];ref=a['reference_controls'];d=int(a['spatial_denominator']);rd=int(a['reference_spatial_denominator']);f=a['log_metric'];fd=int(a['log_metric_denominator']);prod=tuple(map(int,a['initial_product']))
        for z,K in ((a,Y),(b,X)):
            if int(z['choice'])!=0 or hashlib.sha256(K.tobytes(order='C')).hexdigest()!=str(z['world_sha256'].item()):raise ValueError('world control hash mismatch')
    w=F(prod[0],8);c=F(prod[1],prod[2])
    data=[F(*q['endpoint']['D_rational']) for q in tr];sc=F(262137,262144)
    if data!=[F(51738631,20000000),F(258686377,100000000)] or sc*data[0]>data[1]:raise ArithmeticError('scaled radius budget changed')
    if tr[0]['independent']['arg']!=[[0,0.,11093],[12,0.,4962]] or tr[1]['independent']['arg']!=[[284,0.,9847],[12,0.,4962]]:raise ValueError('different donor peak locations')
    base=np.vstack([law.grid((71,73),.219),law.grid((53,59),.719),law.grid((37,41),.433)])
    pts=[(0,law.grid((47,43),.529)[11093-(len(base)+36+54)]),(284,(base[4006]+np.array([-.002,.002]))%1),(12,base[4962])]
    anchors=[pts[1:], [pts[0],pts[2]]];rays=[]
    for z,m,seed in ((X,F(1),anchors[0]),(Y,sc,anchors[1])):
        rays.append([directed(z,d,ref,rd,w,c,f,fd,k,q,i,m) for i,(k,q) in enumerate(seed)])
    low=max(F(q[0]) for q in rays[0]);L=F(int(low*2**19),2**19);second=max(F(q[0]) for q in rays[1])
    eta=F(1,4096) if L-second>F(1,4096) else F(1,16384)
    rr=dict(finished=False,physical_source=RUN,archive=ZIP,comparison_source=NEWRUN,comparison_archive=NEWZIP,physical_scale=[sc.numerator,sc.denominator],endpoint=[v['endpoint'] for v in tr],directed_points=rays,old_certified_lower_bound=[L.numerator,L.denominator],proposed_gain=[eta.numerator,eta.denominator])
    save=lambda:(o/OUT).write_text(json.dumps(rr));save();print('own physically distinct donors and exact directed point windows',[[v[0] for v in r] for r in rays],L,eta,flush=True)
    result=comparison(Y,X,d,d,ref,rd,w,c,f,fd,L,eta,'signed_metric_barrier.hpp',sc)
    rr.update(finished=True,cover=result);save();print('whole common-metric signed comparison of the two closed torus motions',result,flush=True)
if __name__=='__main__':main()

"""Enclose exactly the chosen full static tensor and the physical matrix field; compare the predecessor on the same tensor."""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
import json,subprocess
import numpy as np
from scipy.optimize import minimize
import physical_product_coframe_update as law
import joint_spatial_and_material_tensor as fit
import true_full_tensor_curvature as curvature
from full_static_tensor_window import complete_window
from actual_peak_world_identity import RUN,HASH,REPORT,PARAMETERS
from completed_full_material_tensor_fit import PARENT,ARCHIVE,PRICE,TENSOR
OUT='whole_domain_curvature_positive_mass_and_relative_strain_of_the_joint_static_tensor_and_rolling_physical_ellipsoids.json'
def mat_at(P,k,u):
    t=4*(k+u);i=min(len(P)-2,int(t));v=t-i
    return [(F(int(a))*(1-v)+F(int(b))*v)/fit.U for a,b in zip(P[i],P[i+1])]
def exact(K,ref,P,h,hd,units,w,c,k,u,site,vec):
    C=law.parent.certified;v=list(map(F,map(int,vec)));t=F(float(u));q=list(map(lambda x:F(float(x)),site))
    def row(X):
        a=C.exact_point(X,site,1,0);b=C.exact_point(X,site,0,1)
        return [v[0]*x+v[1]*y for x,y in zip(a,b)]
    a=row(K[k]);b=row(K[min(k+1,len(K)-1)]);z=[(1-t)*x+t*y for x,y in zip(a,b)];p=mat_at(P,k,t)
    num=sum(p[i]*z[i]*z[i] for i in range(3))+2*(p[3]*z[0]*z[1]+p[4]*z[0]*z[2]+p[5]*z[1]*z[2])
    base=c*((1-w)*sum(x*x for x in row(ref[0]))+w*sum(x*x for x in row(ref[1])))
    C.marks.N,C.marks.M=fit.SH
    terms=C.marks.exact_at(h[1:].reshape(3,*fit.SH).transpose(1,2,0),q);vv=[v[i]*F(float(units[i])) for i in range(2)]
    den=(1+F(int(h[0]),hd))*base+(terms[0]*vv[0]**2+2*terms[1]*vv[0]*vv[1]+terms[2]*vv[1]**2)/hd
    if den<=0 or num<=0:raise ArithmeticError('positive actual point ratio required')
    return num/den
def search(K,ref,P,h,hd,units,w,c,record):
    out=[]
    for side,(k,u,point) in enumerate(record['worst']):
        sign=-1 if side==0 else 1
        def evaluate(q):
            B,b,_,g=fit.coframe((q%1).reshape(1,2),ref,float(w),float(c),1)
            g=fit.metric(g,b,h/hd,units);W=np.linalg.inv(np.linalg.cholesky(g[0]))
            T=W@((1-u)*B.jets(K[k]/law.DEN)+u*B.jets(K[min(k+1,len(K)-1)]/law.DEN))[0,1:3]
            val,V=np.linalg.eigh(T@fit.at(P,4*(k+u))@T.T);return val[side],V[:,side]@W
        q=np.asarray(point);opt=minimize(lambda x:-sign*evaluate(x)[0],q,method='Nelder-Mead',options=dict(maxiter=95,xatol=2.e-10,fatol=1.e-12,initial_simplex=np.array([q,q+[.002,0],q+[0,.002]])))
        q=(np.rint((opt.x%1)*(2**26))/(2**26))%1;vec=evaluate(q)[1];v=np.rint(vec/np.max(abs(vec))*(1<<22)).astype(int);val=exact(K,ref,P,h,hd,units,w,c,k,u,q,v)
        out.append(dict(k=k,s=u,q=q.tolist(),v=v.tolist(),ratio=[str(val.numerator),str(val.denominator)]))
    return out
def error(points):
    a,b=[F(*map(int,r['ratio'])) for r in points];return max(1-a,b-1)
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);hist=json.loads((p/PRICE).read_text());j=hist['selected']
    if not hist['finished'] or j is None:raise ValueError('no actual tensor-and-ellipsoid chosen')
    par=json.loads((p/REPORT).read_text());pj=par['selected'];cap=F(*par['trials'][pj]['endpoint']['D_rational'])
    r=hist['trials'][j]
    if not r['physical_change'] or not r['endpoint']['valid']:raise ValueError('actual endpoint and three-dimensional changes required')
    with np.load(p/law.parent.PAR,allow_pickle=False) as z:ref=z['controls'][[0,-1]];clock=z['clock']
    with np.load(p/PARAMETERS,allow_pickle=False) as z:
        K=z['controls'];w=F(int(z['weight_eighths']),8);c=F(int(z['scalar_numerator']),int(z['scalar_denominator']))
        if int(z['choice'])!=pj or not np.array_equal(z['reference_controls'],ref) or not np.array_equal(z['clock'],clock):raise ValueError('underlying physical net or metric changed')
    with np.load(p/TENSOR,allow_pickle=False) as z:
        P=z['matrices'];P0=z['original_matrices'];h=z['metric_integer'];hd=int(z['metric_denominator']);unit=int(z['matrix_denominator']);beta=int(z['initial_scalar']);u=z['coordinate_units']
        if int(z['choice'])!=j or int(z['source'])!=hist['original_terminal_run'] or not np.array_equal(clock,z['clock']) or not np.array_equal(h,r['tensor_integer']) or P.shape!=(1741,6) or np.array_equal(P,P0) or unit!=fit.U or hd!=fit.UNIT or h.shape!=(1+3*fit.C,) or not np.allclose(np.log2(u),np.rint(np.log2(u)),rtol=0,atol=0):raise ValueError('changed static or physical parameters')
    old=search(K,ref,P0,h,hd,u,w,c,r['parent_on_new_metric']);new=search(K,ref,P,h,hd,u,w,c,r['changed_on_new_metric'])
    prev=error(old);peak=max(float(error(new)),r['changed_on_new_metric']['peak'])
    eps=F((prev.numerator*1024-1)//prev.denominator,1024) if peak+.002<float(prev) else F(int(np.ceil(256*(peak+.014))),256)
    # Exact radius increase relative to the known previous two complete sections.
    radius2=F(beta,unit)*(cap/10)**2;N=2**35;a=isqrt(radius2.numerator*N*N//radius2.denominator)+1;R=F(a,N)
    if R*R<radius2:raise ArithmeticError('outward radius rounding')
    Path('upper-selected-required-radius.txt').write_text(f'{R.numerator} {R.denominator}')
    coef=h[1:].reshape(3,*fit.SH).transpose(1,2,0).ravel()
    Path('full-static-metric.meta').write_text(' '.join(map(str,[*fit.SH,hd,int(h[0]),*np.rint(np.log2(u)).astype(int)]))+'\n'+' '.join(str(int(x)) for x in coef)+'\n')
    q=law.grid(law.SH,.5);_,b,z,g=fit.coframe(q,ref,float(w),float(c),2);k,ar,_=fit.intrinsic(z,g,b,h/hd,u)
    (k>0).astype(np.int8).tofile('new-static-positive-region.i8');Path('new-static-area-heuristic.txt').write_text(str(float(np.mean(ar*np.maximum(k,0)))))
    curvature.OUT='registered-static-tensor-curvature-part.json';curvature.main();raw=o/curvature.OUT;cr=json.loads(raw.read_text());raw.unlink()
    ret=dict(finished=False,source=PARENT,archive=ARCHIVE,choice=j,curvature=cr,old_points=old,new_points=new,endpoint=r['endpoint'],frozen_tolerance=[eps.numerator,eps.denominator],upper_required_radius=[R.numerator,R.denominator])
    def save():(o/OUT).write_text(json.dumps(ret))
    save();print('full fixed tensor intrinsic curvature and positive mass',cr['remaining'],cr['normalized_max_on_certified_pieces'],cr['signed_integral_interval'],float(prev),peak,eps,flush=True)
    visits,passed,left=complete_window(K,ref,w,c,eps,reciprocal=np.ones(len(P)),affine=P/unit)
    ret.update(finished=True,visits=visits,leaves=passed,remaining=left,complete=left==0,strict_below_parent_on_same_new_tensor=left==0 and eps<prev);save();print('full static three-component tensor versus continuous physical ellipsoids',visits,passed,left,eps,flush=True)
if __name__=='__main__':main()

"""Give the original and changed physical worlds directed Rayleigh witnesses and certify the changed whole movie on the same fixed metric."""
from fractions import Fraction as F
from pathlib import Path
import json
import numpy as np
from scipy.optimize import minimize
from flint import ctx
import physical_product_coframe_update as law
from exact_product_metric_window import complete_window
from actual_peak_world_identity import RUN,HASH,REPORT,PARAMETERS

OUT='directed_point_comparison_and_complete_relative_metric_of_the_genuine_product_reference_physical_update.json'
def exact(K,ref,k,p,W,C,integer_direction,netden,refden):
    v=[F(int(i)) for i in integer_direction]
    def norm(net):
        a=law.parent.certified.exact_point(net,p,1,0);b=law.parent.certified.exact_point(net,p,0,1)
        return sum((v[0]*x+v[1]*y)**2 for x,y in zip(a,b))
    return F(refden,netden)**2*norm(K[k])/(C*((1-W)*norm(ref[0])+W*norm(ref[1])))

def witnesses(K,ref,W,C,netden,refden):
    q=law.grid((79,83),.311);B=law.Basis(q,*law.SH,1);w=float(W);c=float(C);den=law.DEN
    a=B.jets(ref[0]/refden)[:,1:3];b=B.jets(ref[1]/refden)[:,1:3]
    wh=np.linalg.inv(np.linalg.cholesky(c*((1-w)*law.gram(a)+w*law.gram(b))))
    seeds=[[],[]]
    for k,net in enumerate(K):
        lo,hi=law.eig(B.jets(net.astype(float)/netden)[:,1:3],wh)
        for n,vals in enumerate((1-lo,hi-1)):
            i=int(vals.argmax());seeds[n].append((float(vals[i]),k,q[i]))
    def value(x,k,which):
        B=law.Basis((x%1).reshape(1,2),*law.SH,2)
        a,b,z=[B.jets(net/d)[0] for net,d in ((ref[0],refden),(ref[1],refden),(K[k],netden))]
        def gh(A):
            T=A[1:3];d=np.array([A[[3,4]],A[[4,5]]]);p=d@T.T
            return T@T.T,p+p.swapaxes(1,2)
        g0,d0=gh(a);g1,d1=gh(b);G,D=gh(z);h=c*((1-w)*g0+w*g1);dh=c*((1-w)*d0+w*d1)
        Q=np.linalg.inv(np.linalg.cholesky(h));e,V=np.linalg.eigh(Q@G@Q.T);lam=e[which];v=V[:,which]@Q
        derivative=np.einsum('i,aij,j->a',v,D-lam*dh,v)
        return float(lam),derivative,v
    result=[]
    for which in (0,1):
        sign=-1 if which==0 else 1
        # Select distinct physical phases before optimizing the two material coordinates.
        picks=[]
        for score,k,q in sorted(seeds[which],key=lambda z:-z[0]):
            if all(abs(k-j)>3 for _,j,_ in picks):picks.append((score,k,q))
            if len(picks)>=12:break
        best=None
        for _,k,p in picks:
            def cost(x):
                v,g,_=value(x,k,which);return -sign*v,-sign*g
            sol=minimize(cost,p,jac=True,method='L-BFGS-B',bounds=[(v-.042,v+.042) for v in p],options=dict(maxiter=45,gtol=2e-10,ftol=2e-15))
            x=(np.rint((sol.x%1)*(1<<25))/(1<<25))%1
            val,_,v=value(x,k,which);iv=np.rint(v/np.max(abs(v))*(1<<22)).astype(np.int64)
            ray=exact(K,ref,k,x,W,C,iv,netden,refden);error=sign*(ray-1)
            if best is None or error>best[0]:best=(error,dict(index=int(k),dyadic_site=x.tolist(),direction=iv.tolist(),rayleigh=[str(ray.numerator),str(ray.denominator)],approximate=float(ray)))
        result.append(best)
    return result

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);ctx.prec=180
    donor=json.loads((p/law.OUT).read_text());real=json.loads((p/REPORT).read_text());j=real['selected']
    if not real['finished'] or j is None:raise ValueError('new accepted physical object required')
    trial=real['trials'][j];geo=trial.get('tube',trial.get('cover',{}))
    if geo.get('remaining_box_counts')!=[0,0] or set(geo['certified_slabs'])!=set(range(435)) or not trial['endpoint']['valid']:raise ValueError('new world lacks a complete contact proof')
    with np.load(p/law.parent.PAR,allow_pickle=False) as z:K=z['controls'].copy();clock=z['clock'].copy()
    with np.load(p/PARAMETERS,allow_pickle=False) as z:
        Y=z['controls'].copy();ref=z['reference_controls'].copy();w=F(int(z['weight_eighths']),8);c=F(int(z['scalar_numerator']),int(z['scalar_denominator']))
        yd=int(z['spatial_denominator']);rd=int(z['reference_spatial_denominator']) if 'reference_spatial_denominator' in z else law.DEN
        if min(yd,rd)<=0 or yd&(yd-1) or rd!=law.DEN or int(z['choice'])!=j or not np.array_equal(z['clock'],clock) or not np.array_equal(ref,K[[0,-1]]):raise ArithmeticError('different physical scale, reference or clock')
    if w!=F(donor['weight_eighths'],8) or c!=F(donor['scalar_numerator'],donor['scalar_denominator']):raise ArithmeticError('changed frozen tensor')
    a=witnesses(K,ref,w,c,law.DEN,rd);b=witnesses(Y,ref,w,c,yd,rd);oldlower=max(z[0] for z in a);newlower=max(z[0] for z in b)
    low=F(*map(int,a[0][1]['rayleigh']));high=F(*map(int,a[1][1]['rayleigh']));sim=(high-low)/(high+low)
    goals=[p for p in (sim,oldlower) if newlower+F(1,1024)<p]
    if goals:
        ceiling=min(goals);eps=F((ceiling.numerator*1024-1)//ceiling.denominator,1024)
    else:eps=F(int(np.ceil(128*(float(newlower)+.012))),128)
    if not 0<eps<1:raise ValueError('no useful positive window')
    D=dict(finished=False,source=RUN,zip=HASH,choice=j,world_denominator=yd,fixed_reference_denominator=rd,old_points=[z[1] for z in a],new_points=[z[1] for z in b],
           actual_endpoint=trial['endpoint'],all_constant_scale_lower=[str(sim.numerator),str(sim.denominator)],proposed=[eps.numerator,eps.denominator],proposed_below_old=bool(eps<oldlower))
    def save():(o/OUT).write_text(json.dumps(D))
    save();print('exact global lower witnesses, actual old and new material-time points',float(oldlower),float(newlower),eps,trial['endpoint'],flush=True)
    visits,leaves,left=complete_window(Y,ref,w,c,eps,net_den=yd,reference_den=rd);D.update(finished=True,complete=left==0,visits=visits,leaves=leaves,left=left,
           below_all_positive_similarities=bool(left==0 and eps<sim),proven_strict_global_decrease=bool(left==0 and eps<oldlower));save()
    print('new complete fixed tensor comparison against the exact old peak witness',eps,left,visits,leaves,D['proven_strict_global_decrease'],flush=True)
if __name__=='__main__':main()

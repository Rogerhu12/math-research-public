"""Enclose principal curvature on the original raw first-slab coordinates of each saved odd support."""
from fractions import Fraction
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
from scipy.optimize import minimize
from actual_integrated_conormal_change import Parent,support
from actual_focal_samples import approx
from endpoint_conformal_proof import at,fr,DEN as RAW_DEN
from interval_material_anchors import exact_parameter
from joint_first_and_later_torus_odd_supports import DEN,curve,report
from material_area_jet import fraction

RUN=48532695219
ZIP='606f2fb442a8e88dfe4db5540ae2be9c0d0500c8f2a55261d7db7d120976e658'
FOOT='focused_true_initial_area_curvature_and_diameter_payments_of_the_full_torus_step.json'
BINS='exact_reduced_full_step_residual_rectangles_and_area_jet_bins.npz'
SELECTION='preserved_diameter_and_the_measured_physical_curvatures_of_the_saved_two_endpoint_odd_support_worlds.json'
BANK='selected_regular_odd_world_from_the_saved_two_endpoint_quarter_family.npz'
ORDERS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def F(value):
    return Fraction(float(value))


def smooth(value):
    return value*value*(3-2*value)


def coefficients(t,z):
    c=z['clock'];k=int(np.clip(np.searchsorted(c,t,side='right')-1,0,len(c)-2))
    h=smooth((F(t)-F(c[k]))/(F(c[k+1])-F(c[k])))
    return [fr(((1-h)*int(a)+h*int(b))/DEN) for a,b in zip(z['ticks'][k],z['ticks'][k+1])]


def twojet(w,b):
    x=w[0];v=w[1:3];ss=b@b;d=1-2*(b@x)+ss*(x@x)
    y=(x-(x@x)*b)/d
    si=[2*(x@a) for a in v]
    di=[-2*(b@a)+ss*s for a,s in zip(v,si)]
    a=np.array([(v[i]-si[i]*b-di[i]*y)/d for i in range(2)])
    acc=[]
    for e,(i,j) in zip(w[3:],((0,0),(0,1),(1,1))):
        sij=2*(v[i]@v[j])+2*(x@e)
        dij=-2*(b@e)+ss*sij
        acc.append((e-sij*b-dij*y-di[i]*a[j]-di[j]*a[i])/d)
    return a,np.asarray(acc)


def frame(v,w,root):
    c=np.array([v[0,(j+1)%3]*v[1,(j+2)%3]-v[0,(j+2)%3]*v[1,(j+1)%3] for j in range(3)])
    n=c/root(c@c)
    B=(w@n)[[0,1,1,2]].reshape(2,2)
    g=v@v.T
    return n,-(B@np.array([[g[1,1],-g[0,1]],[-g[1,0],g[0,0]]])@v)/det(g)


def det(g):
    return g[0,0]*g[1,1]-g[0,1]*g[1,0]


def upper_curvature(T,N,root):
    # Eigenvalues of G^-1 III are squared absolute principal curvatures.
    g=T@T.T;c=N@N.T
    b=(g[0,0]*c[1,1]+g[1,1]*c[0,0]-2*g[0,1]*c[0,1])/(2*det(g))
    return root(b+root(b*b-det(c)/det(g)))


def base_jets(K,q,h,b,directed):
    if directed:
        w=[]
        for order in ORDERS:
            x=at(K[0],q,RAW_DEN,order);y=at(K[1],q,RAW_DEN,order)
            w.append(np.array([(1-h)*a+h*bv for a,bv in zip(x,y)],dtype=object))
        root=lambda x:x.sqrt()
    else:
        p=np.atleast_2d(q)
        w=((1-h)*approx(K[0],p)+h*approx(K[1],p))[0]
        root=np.sqrt
    T,W=twojet(w,b);n,N=frame(T,W,root)
    return T,n,N


def support_derivative(n,N,modes,coeff):
    result=N*0
    for row,w in zip(modes,coeff):
        d=int(row[0]);a=np.array([arb(int(x)) for x in row[1:]],dtype=object)
        a=a/(a@a).sqrt();z=n@a;c=a-z*n
        result+=w*(np.outer(N@a,c)*z**(d-2)-N*(z**d/d))
    return result


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);ctx.prec=204
    A=Parent(p,expected=RUN)
    rec=json.loads((p/SELECTION).read_text());z=np.load(p/BANK)
    if A.B.bound['sha256']!=ZIP or A.h>=0 or rec['base_raw']!=A.rec['source_world'] or int(z['denominator'])!=DEN:
        raise ArithmeticError('wrong accepted regular physical input')
    K=A.B.K;ts=A.ts;maps=A.B.g['maps']
    old=json.loads((p/FOOT).read_text());point=old['point'];q0=np.array(point['coordinates'])
    radius=arb(old['true_initial_raw_diameter_lower']).lower().union(arb(old['upper']).upper())/10
    s0=arb(A.B.proof['physical_s0'][0]).union(arb(A.B.proof['physical_s0'][1]))
    area=arb(A.B.proof['raw_area'][0][0]).union(arb(A.B.proof['raw_area'][0][1]))
    axes=z['modes'];gains=rec['gains']
    bins=np.load(p/BINS)['entries'];ref=[Fraction(int(x),int(maps['denominator'])) for x in maps['centers'][0]]
    lim=max(Fraction(int(v[1])+1,2**int(v[0])) for v in bins)
    low=[min(r,Fraction(int(k),2**45)) for r,k in zip(ref,bins[:,3:6].min(0))]
    high=[max(r,Fraction(int(k),2**45)) for r,k in zip(ref,bins[:,6:9].max(0))]
    deriv=[arb(s) for s in old['area_jet']];logs=[]
    for t in (0.,float(point['time'])/2,float(point['time'])):
        h=smooth(F(t)/F(ts[1]));par=exact_parameter(maps,t)
        if not 0<=h<=lim or not all(a<=x<=b for x,a,b in zip(par,low,high)):
            raise ArithmeticError('point lies outside the complete four-parameter area estimate')
        hi=fr(h);b=np.array([fr(v) for v in par],object)
        ratio=fraction(deriv,list(map(fr,ref)),hi,b,area) if h else arb(1)
        coeff=coefficients(t,z)
        T,n,N=base_jets(K,q0,hi,b,True);raw_v=np.array([fr(F(v)) for v in point['direction']],object)
        ray=raw_v@T;Nr=raw_v@N
        calibrated=radius*abs(Nr@ray)/(ray@ray)*ratio.sqrt()
        if t==float(point['time']) and not calibrated.upper()>=arb(point['directed_lower']).lower():
            raise ArithmeticError(('original oriented point did not reproduce',str(calibrated),point))
        df=support_derivative(n,N,axes,coeff)
        rows=[]
        for gain in gains:
            u=T/ratio.sqrt()+(fr(F(gain))/s0)*df
            rows.append(str(radius*upper_curvature(u,N,lambda x:x.sqrt())))
        log=dict(time=t,area_ratio=str(ratio),previous_ray=str(calibrated),raw_q=q0.tolist(),ratios=rows,optimized=[])
        # Numerical search chooses new raw points; every reported curvature enclosure is evaluated with Arb.
        bf=np.array(list(map(float,par)));hnum=float(h);sn=float(s0.mid());rn=float(ratio.sqrt().mid())
        cf=curve(z['ticks'],t,z['clock'])
        for j,gain in enumerate(gains):
            if gain==0 or gain>rec['selected_gain']:
                continue
            def obj(q):
                T,n,N=base_jets(K,np.asarray(q),hnum,bf,False)
                _,dv=support(n[None],N[None],axes)
                U=T/rn+float(gain)*(dv[0]@cf)/sn
                return -upper_curvature(U,N,np.sqrt)
            fit=minimize(obj,q0,method='L-BFGS-B',bounds=[(v-.006,v+.006) for v in q0],
                         options={'maxiter':45,'ftol':1e-14})
            q=np.asarray(fit.x)
            T,n,N=base_jets(K,q,hi,b,True)
            U=T/ratio.sqrt()+fr(F(gain))*support_derivative(n,N,axes,coeff)/s0
            bound=radius*upper_curvature(U,N,lambda x:x.sqrt())
            log['optimized'].append(dict(gain=gain,q=q.tolist(),enclosure=str(bound)))
        print('raw first-slab odd curvature physical point',log,flush=True)
        logs.append(log)
    report(o,'directed_raw_first_slab_curvatures_of_the_actual_joint_odd_support_torus_at_the_old_critical_foot.json',
           dict(parent=A.B.bound,mother=rec['base_raw'],gains=gains,original_point=point,raw_radius=str(radius),
                physical_initial_scale=str(s0),times=logs,scope='directed principal curvature at actual raw points; an upper bound here is local to that point'))


if __name__=='__main__':main()

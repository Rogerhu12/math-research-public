"""Place two actual closed moving tori in the conformal material representation with a quantitative tube and endpoint proof."""
from fractions import Fraction as F
from math import comb,factorial,isqrt,lcm
from pathlib import Path
import hashlib,json
import numpy as np
import physical_product_coframe_update as law
from actual_conformal_crossover import RUN,HASH,REPORT,PARAMETERS
from accepted_cartesian_patch_world import NEWRUN,NEWZIP,NEWREPORT,NEWPAR
from exact_analytic_collar_inputs import NULLPROOF,POSPROOF
OUT='two_genuine_thick_conformal_tori_in_a_finite_polynomial_normalized_metric_representation.json'
def sqrt_lower(x,N=2**30):return F(isqrt(x.numerator*N*N//x.denominator),N)
def bernstein_matrix():
    # Rational power coefficients of the same six centered cardinal basis functions as the actual world.
    P=law.parent.cover.POLY
    A=[[sum(P[0,j][h]*F(comb(i,h),comb(5,h)) for h in range(i+1)) for j in range(6)] for i in range(6)]
    u=lcm(*(v.denominator for row in A for v in row));M=np.array([[int(x*u) for x in row] for row in A],dtype=np.int64)
    if np.min(M)<0 or not np.all(M.sum(axis=1)==u):raise ValueError('unexpected cardinal-to-Bernstein conversion')
    return M,u
def split(p,axis):
    x=np.moveaxis(np.asarray(p,dtype=object),axis,0)
    def left(y):return np.array([sum(comb(i,j)*y[j] for j in range(i+1))*(2**(5-i)) for i in range(6)],dtype=object)
    return np.moveaxis(left(x),0,axis),np.moveaxis(left(x[::-1])[::-1],0,axis)
def cross_lower(P,den,nx,ny,ax,ay):
    X=np.diff(P,axis=0)*int(5*nx*2**ax);Y=np.diff(P,axis=1)*int(5*ny*2**ay)
    xx=[(int(X[...,k].min()),int(X[...,k].max())) for k in range(3)]
    yy=[(int(Y[...,k].min()),int(Y[...,k].max())) for k in range(3)]
    def prod(a,b):
        u=[i*j for i in a for j in b];return min(u),max(u)
    cross=[]
    for k in range(3):
        i=(k+1)%3;j=(k+2)%3;a=prod(xx[i],yy[j]);b=prod(xx[j],yy[i])
        cross.append(max(0,a[0]-b[1],b[0]-a[1]))
    # sigma_min >= |T1 cross T2|/||T||_F; the sum of component bounds is an upper bound for the latter.
    norm=sum(max(abs(i),abs(j)) for i,j in xx+yy)
    return F(max(cross),den*norm) if norm else F(0)
def static_lower(K,den):
    M,u=bernstein_matrix();nx,ny=K.shape[:2];count=0;got=[];K=K.astype(np.int64)
    if int(np.abs(K).max())*u*u*5*max(nx,ny)*2>=2**62:raise ValueError('initial unsigned coefficient budget exceeded')
    def test(P,d,a,b):
        nonlocal count;count+=1
        m=cross_lower(P,d,nx,ny,a,b)
        if (m>=F(3,2) or (a+b>=4 and m>0)):return m
        if a+b>=14:raise ArithmeticError('static reference tangent still unresolved')
        axis=a>b;pa,pb=split(P,int(axis));aa=a+int(not axis);bb=b+int(axis)
        return min(test(pa,d*32,aa,bb),test(pb,d*32,aa,bb))
    for i in range(nx):
        for j in range(ny):
            raw=K[((i-2+np.arange(6))%nx)[:,None],((j-2+np.arange(6))%ny)[None,:]]
            P=np.stack([M@raw[:,:,k]@M.T for k in range(3)],axis=2)
            got.append(test(P,int(den)*u*u,0,0))
    return min(got),count
def derivatives(C,den,vector,spatial):
    nx,ny=C.shape[spatial[0]],C.shape[spatial[1]]
    a=np.roll(C,-1,axis=spatial[0])-C;b=np.roll(C,-1,axis=spatial[1])-C
    fac=2 if vector else 1
    mx=lambda a:int(np.max(np.abs(a)))
    v=F(fac*mx(C),den)
    d=F(fac*(nx*mx(a)+ny*mx(b)),den)
    h=F(fac*(nx*nx*mx(np.roll(a,-1,axis=spatial[0])-a)+2*nx*ny*mx(np.roll(a,-1,axis=spatial[1])-a)+ny*ny*mx(np.roll(b,-1,axis=spatial[1])-b)),den)
    return v,d,h
def ratio(v):return [str(v.numerator),str(v.denominator)]
def make(K,den,f,fd,cap,sigma,endpoint,parent_error,max_repair):
    F0,F1,F2=derivatives(f.astype(np.int64),fd,False,(0,1))
    if F0>2 or sigma<=0:raise ValueError('positive minimum singular value and log range required')
    # A vector in the convex hull is at most twice the control-vector norm from its material barycentre.
    X,D,H=derivatives(K.astype(np.int64),den,True,(1,2));X*=2
    r=cap/10;U=F((cap*cap*2**50).__floor__(),2**50);eta=(cap**2-U)/(20*cap)
    if not 4<cap*cap<8 or eta<=0:raise ValueError('the genuine directed squared-diameter margin was lost')
    for m in range(3,99,2):
        g0=F(8,factorial(m+1));g1=F(2,factorial(m));g2=F(m+1,factorial(m))
        v0=g0*X;v1=g0*D+g1*X*F1;v2=g0*H+2*g1*D*F1+X*(g2*F1**2+g1*F2)
        a=v1/sigma;b=(v2+v1*H/sigma)/(sigma*sigma)
        if a>=F(1,4):continue
        reach=min(r-v0,(1-2*a)**2/(1/r+4*(b+a/r)))
        change=(2*a+a*a)*(1+parent_error)
        if reach>r-eta/2 and change<F(1,10**20):break
    else:raise ArithmeticError('insufficient polynomial degree for the true input')
    # Each signed material distance and the unmarked Hausdorff distance are 1-Lipschitz in each endpoint.
    dest=r-eta/2
    return dict(degree=m,reference_tangent_lower=ratio(sigma),material_C2_bounds=[ratio(t) for t in (X,D,H,F0,F1,F2)],initial_cap=ratio(cap),reach_lower=ratio(dest),original_strict_margin=ratio(eta),normalized_macro_loss=ratio(2*v0/cap),old_endpoint=endpoint,absolute_metric_error_increase=ratio(change),parent_error_upper=ratio(parent_error),input_derivative_change_upper=ratio(max_repair),displacement_C2=[ratio(z) for z in (v0,a,b)])
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);pr=json.loads((p/POSPROOF).read_text());thin=json.loads((p/NULLPROOF).read_text())
    original=json.loads((p/REPORT).read_text());new=json.loads((p/NEWREPORT).read_text());j=original['selected'];k=new['selected'];rows=[original['trials'][j],new['trials'][k]]
    if not pr['finished'] or not pr['strict_vs_both'] or pr['remaining'] or pr['total_positive']!=271120266 or not thin['all_positive_levels_null'] or thin['nonconstant']!=99 or not thin['actual_initial_matches_stress_half_step'] or new['source']!=RUN or new['archive']!=HASH:raise ValueError('different curvature, positive level or full fixed-metric evidence')
    if not original['finished'] or not new['finished'] or k!=2 or any(set(r['tube']['certified_slabs'])!=set(range(435)) or r['tube']['remaining_box_counts']!=[0,0] for r in rows):raise ValueError('the two true rolling worlds are required')
    with np.load(p/PARAMETERS,allow_pickle=False) as a,np.load(p/NEWPAR,allow_pickle=False) as b:
        for n in ('clock','reference_controls','spatial_denominator','reference_spatial_denominator','log_metric','log_metric_denominator','initial_product'):
            if not np.array_equal(a[n],b[n]):raise ValueError(('incompatible frozen data',n))
        K=a['controls'];Y=b['controls'];ref=a['reference_controls'][0];f=a['log_metric'];fd=int(a['log_metric_denominator']);d=int(a['spatial_denominator']);rd=int(a['reference_spatial_denominator']);w,c0,c1=map(int,a['initial_product'])
        for z,C,key in ((a,K,j),(b,Y,k)):
            if int(z['choice'])!=key or hashlib.sha256(C.tobytes(order='C')).hexdigest()!=str(z['world_sha256'].item()):raise ValueError('incorrect Cartesian world')
    m0,vis=static_lower(ref,rd);e=F(345,1024);f0=F(int(np.abs(f).max()),fd)
    low=max(F(1,8),1-f0)
    sigma=m0*sqrt_lower((1-e)*F(c0,c1)*(1-F(w,8))*low);diff=derivatives(Y.astype(np.int64)-K.astype(np.int64),d,True,(1,2))[1]
    oldcap=F(*rows[0]['ep']['D_rational']);newcap=F(*rows[1]['endpoint']['D_rational'])
    rr=dict(source=RUN,archive=HASH,patch_source=NEWRUN,patch_archive=NEWZIP,initial_reference_lower=ratio(m0),static_material_boxes=vis,minimum_source_stretch=ratio(sigma),full_perturbation_bound=ratio(diff),worlds=[])
    (o/OUT).write_text(json.dumps(rr));print('true material lower bounds for the two conformal representations',vis,float(m0),float(sigma),float(diff),flush=True)
    for Z,cap,ep,m,err,dr in ((K,oldcap,rows[0]['ep'],sigma,e,F(0)),(Y,newcap,rows[1]['endpoint'],sigma-diff,(1+e)*(1+diff/sigma)**2-1,diff)):
        if m<=0:
            rr['rational_lower_pending']=True;continue
        z=make(Z,d,f,fd,cap,m,ep,err,dr);rr['worlds'].append(z)
        print('Cartesian movie in exact polynomial conformal coframes',z['degree'],float(F(*map(int,z['reach_lower']))),float(F(*map(int,z['normalized_macro_loss']))),float(F(*map(int,z['absolute_metric_error_increase']))),flush=True)
    rr['finished']=True;(o/OUT).write_text(json.dumps(rr))
if __name__=='__main__':main()

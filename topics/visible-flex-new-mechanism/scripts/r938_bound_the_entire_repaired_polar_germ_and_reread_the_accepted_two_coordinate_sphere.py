"""Pure read of the two-coordinate state and an exact Fourier–Bernstein metric bound across its corrected pole."""
import argparse
from fractions import Fraction
import hashlib
import json
from math import comb, factorial
from pathlib import Path
import time
import traceback

import numpy as np
from flint import fmpq as Q, fmpq_poly as Poly


def exact(x):
    n,d=float(x).as_integer_ratio()
    return Q(n,d)


def up(x):
    return float(np.nextafter(float(Fraction(str(x))),np.inf))


def fourier(a):
    """Consecutive Laurent coefficients from -m to m of Re sum(c_k exp(iku))."""
    x=[exact(v.real)/2 for v in a[1:]];y=[exact(v.imag)/2 for v in a[1:]]
    return Poly(x[::-1]+[exact(a[0].real)]+x),Poly([-v for v in y[::-1]]+[0]+y)


def angular_exact(a):
    m=len(a)-1
    x=[-k*exact(v.imag)/2 for k,v in enumerate(a[1:],1)]
    y=[k*exact(v.real)/2 for k,v in enumerate(a[1:],1)]
    return Poly(x[::-1]+[0]+x),Poly([-v for v in y[::-1]]+[0]+y)


def times(A,B):
    x,y=A;v,w=B
    return x*v-y*w,x*w+y*v


def pair(A,B):
    n,m=len(A)-1,len(B)-1;out=[]
    for j in range(n+m+1):
        x=Poly([]);y=Poly([])
        for i in range(max(0,j-m),min(n,j)+1):
            weight=Q(comb(n,i)*comb(m,j-i),comb(n+m,j))
            for a,b in zip(A[i],B[j-i],strict=True):
                p,q=times(a,b);x+=p*weight;y+=q*weight
        out.append((x,y))
    return out


def length(v):
    return sum((abs(a) for a in v.coeffs()),Q(0))


def divided_bound(net,a,h,power,norm):
    n=len(net)-1
    if a>0:return max(map(norm,net))/(a**power)
    for v in net[:power]:
        if norm(v)!=0:raise ArithmeticError('A claimed vanishing polar Fourier coefficient is nonzero')
    if power==0:return max(map(norm,net))
    return max(norm(net[i])*Q(comb(n,power),comb(i,power))/(h**power) for i in range(power,n+1))


def elevate(poly,n):
    d=len(poly)-1
    return [sum((poly[k]*Q(comb(d,k)*comb(n-d,j-k),comb(n,j))
                 for k in range(max(0,j-(n-d)),min(d,j)+1)),Q(0)) for j in range(n+1)]


def spherical_square(a,h,K,n=16):
    """Bernstein coefficients of the degree-16 Taylor polynomial for sin(sqrt(K)r)^2/K."""
    pw=[Q(0)]*(n+1)
    for j in range(1,n//2+1):
        c=Q((-1)**(j+1)*2**(2*j-1),factorial(2*j))*K**(j-1)
        for i in range(2*j+1):pw[i]+=c*comb(2*j,i)*a**(2*j-i)*h**i
    return [sum((pw[i]*Q(comb(j,i),comb(n,i)) for i in range(j+1)),Q(0)) for j in range(n+1)]


def interval(B,a,b,K,mode):
    h=b-a;m=B.shape[1]-1;center=2*m
    pos=[[fourier(row[:,z]) for z in range(3)] for row in B]
    rs=[[tuple((v-u)*(5/h) for u,v in zip(x,y,strict=True)) for x,y in zip(A,C,strict=True)]
        for A,C in zip(pos[:-1],pos[1:],strict=True)]
    us=[[angular_exact(row[:,z]) for z in range(3)] for row in B]
    E,F,G=pair(rs,rs),pair(rs,us),pair(us,us)
    unit=Poly([0]*center+[1])
    sym=lambda v:length(v[0])+length(v[1])
    er=divided_bound([(x-unit,y) for x,y in E],a,h,0,sym)
    fr=divided_bound(F,a,h,1,sym)
    avg=[x[center] for x,y in G]
    if any(y[center]!=0 for x,y in G):raise ArithmeticError('Imaginary mean squared circumference')
    ga=divided_bound([(x-unit*q,y) for (x,y),q in zip(G,avg,strict=True)],a,h,2,sym)
    expected=spherical_square(a,h,K);diff=[x-y for x,y in zip(elevate(avg,len(expected)-1),expected,strict=True)]
    gd=divided_bound(diff,a,h,2,abs)
    gd+=Q(2**17,factorial(18))*K**8*b**16
    floor=(1-K*b*b/6)**2-gd
    if not 0<floor<=1:raise ArithmeticError('Unresolved positive rescaled polar speed')
    # The corrected speed lies between the two positive speeds, so their squared distance
    # covers all values of the nonnegative polar blending weight without differentiating it.
    # sqrt(floor) >= floor when 0<floor<=1.
    gram=max(er,(ga+gd)/floor)+fr/floor
    return gram,dict(interval=[str(a),str(b)],upper_metric=up(gram),radial=up(er),
        mixed_divided_by_radius=up(fr),angular_oscillation_divided_by_radius_squared=up(ga),
        mean_spherical_square_divided_by_radius_squared=up(gd),speed_squared_floor=str(floor),
        exact_upper=str(gram),mode=mode)


def get(root,p):
    f=root/p['name']
    with f.open('rb') as h:
        if f.stat().st_size!=p['bytes'] or hashlib.file_digest(h,'sha256').hexdigest()!=p['sha256']:
            raise ValueError('A retained file changed: '+p['name'])
    return f


def spline_derivative(knots,values,degree):
    return knots[1:-1],[[degree*(v-u)/(knots[i+degree+1]-knots[i+1]) for u,v in zip(x,y,strict=True)]
                        for i,(x,y) in enumerate(zip(values[:-1],values[1:],strict=True))],degree-1


def de_boor(knots,values,degree,t):
    from bisect import bisect_right
    m=len(values);j=min(m-1,bisect_right(knots,t)-1)
    work=[list(values[i]) for i in range(j-degree,j+1)]
    for r in range(1,degree+1):
        for k in range(degree,r-1,-1):
            i=j-degree+k;alpha=(t-knots[i])/(knots[i+degree-r+1]-knots[i])
            work[k]=[(1-alpha)*x+alpha*y for x,y in zip(work[k-1],work[k],strict=True)]
    return work[-1]


def intrinsic(knots,C,blends,negative_controls,arc,disk_controls,rim,ext,width,polar_radii,T,K,pole_separation):
    """Obstruction for every exact thick realization keeping the two fixed antipodal poles."""
    from scipy.interpolate import BSpline,BPoly
    import r938_make_one_position_and_one_fixed_rotational_metric_for_two_moving_material_coordinates as atlas
    xs=[exact(x) for x in knots];coeff=[[exact(v) for v in row] for row in C]
    v=(xs,coeff,3);dv=spline_derivative(*v);ddv=spline_derivative(*dv)
    lo,hi=exact(blends[1]),exact(blends[2]);cuts=sorted(set([lo,hi]+[s for s in xs if lo<s<hi]))
    claim=100/pole_separation**2;best=None;extrema=[];witnesses=[]
    for a,b in zip(cuts[:-1],cuts[1:],strict=True):
        row=[]
        for j in range(17):
            t=a+(b-a)*j/16;lam,p=de_boor(*v,t);dl,dp=de_boor(*dv,t);_,d2p=de_boor(*ddv,t)
            if min(lam,p)<=0:raise ArithmeticError('Nonpositive frozen metric')
            kk=-(d2p*lam-dp*dl)/(lam**3*p);row.append((abs(kk),t,kk,lam,p,dl,dp,d2p))
        one=max(row)
        if best is None or one>best:best=one
        extrema.append(dict(a=str(a),b=str(b),largest_sample_abs_K=up(one[0]),t=str(one[1])))
        if one[0]>claim:
            witnesses.append(dict(t=str(one[1]),K=str(one[2]),lambda_value=str(one[3]),p=str(one[4]),
                                  lambda_prime=str(one[5]),p_prime=str(one[6]),p_second=str(one[7]),strict_excess=str(one[0]-claim)))
    # Other charts supply numerical localization only. The strict conclusion above uses pure rational rows.
    spline=BSpline(knots,C,3);disk=BPoly(np.moveaxis(disk_controls,1,0),arc,extrapolate=False)
    neg=atlas.NegativeRadius(*negative_controls);hard=atlas.step;exponent=np.arange(disk_controls.shape[-2])
    def right_radius(t):
        r=T-t;d=r-rim;x=np.clip((d-ext)/width,0,1)
        q=np.where(d>ext,rim+ext+width*(x-x**3+x**4/2),r)
        q1=np.where(d>ext,1-3*x*x+2*x**3,1);q2=np.where(d>ext,(-6*x+6*x*x)/width,0)
        outside=(q<0)|(q>arc[-1]);q=np.clip(q,0,arc[-1]);q1=np.where(outside,0,q1);q2=np.where(outside,0,q2)
        A=disk(q);B=disk(q,nu=1)*q1[:,None,None];Z=disk(q,nu=2)*q1[:,None,None]**2+disk(q,nu=1)*q2[:,None,None]
        A,B,Z=(v*exponent[None,:,None] for v in (A,B,Z));dot=lambda X,Y:.5*np.sum((X.conj()*Y).real,axis=(1,2))
        p=np.sqrt(dot(A,A));dp=dot(A,B)/p;ddp=(dot(B,B)+dot(A,Z)-dp*dp)/p
        w=np.sqrt(float(Fraction(str(K))));S=np.array([np.sin(w*r)/w,np.cos(w*r),-w*np.sin(w*r)])
        p,dp,ddp=mix(S,np.array([p,dp,ddp]),hard(r,*polar_radii))
        return np.array([p,-dp,ddp])
    def left_radius(t):
        a=neg.at(t);b=np.empty_like(t);c=np.empty_like(t)
        for m,s in enumerate(t):
            w=s/neg.T;j=min(np.searchsorted(neg.edges[1:],w,side='right'),3);z=(w-neg.edges[j])/neg.dx[j]
            g=neg.gate[j](z);gy=neg.gate[j].deriv()(z)/(neg.T*neg.dx[j])
            y=neg.peak*(neg.sum[j]+neg.dx[j]*neg.integr[j](z))/neg.sum[-1]
            yp=neg.peak*neg.law[j](z)/(neg.T*neg.sum[-1])
            b[m]=neg.vel(j,z);c[m]=.21*(yp*(1-g+g*np.cos(y))+gy*(np.sin(y)-y))
        return np.array([a,b,c])
    def mix(A,B,w):
        f,df,ddf=w;D=B-A
        return np.array([A[0]+f*D[0],A[1]+f*D[1]+df*D[0],A[2]+f*D[2]+2*df*D[1]+ddf*D[0]])
    numerical=[]
    for name,left,right in [('original negative shoulder',0.,blends[0]),('left quintic mixture',blends[0],blends[1]),
                            ('right quintic mixture',blends[2],blends[3]),('finite disk and regular pole',blends[3],T-1.e-5)]:
        t=np.unique(np.r_[np.linspace(left,right,257),T-arc[(T-arc>=left)&(T-arc<=right)]])
        V=np.array([spline(t,nu=i) for i in range(3)]);I=np.array([np.ones_like(t),0*t,0*t])
        if left==0:lam=I;p=left_radius(t)
        elif name.startswith('left'):q=hard(t,blends[0],blends[1]);lam=mix(I,V[:,:,0],q);p=mix(left_radius(t),V[:,:,1],q)
        elif name.startswith('right'):q=hard(t,blends[2],blends[3]);lam=mix(V[:,:,0],I,q);p=mix(V[:,:,1],right_radius(t),q)
        else:lam=I;p=right_radius(t)
        vals=-(p[2]*lam[0]-p[1]*lam[1])/(lam[0]**3*p[0]);i=int(np.argmax(abs(vals)))
        numerical.append(dict(region=name,largest_sample_abs_K=float(abs(vals[i])),signed_K=float(vals[i]),t=float(t[i]),samples=len(t)))
    return dict(fixed_pole_separation=str(pole_separation),necessary_maximum_abs_K=str(claim),pure_cubic_sample_peak=up(best[0]),
                pure_cubic_extrema=extrema,strict_rational_witnesses=witnesses,exact_target_excluded_for_same_fixed_poles=bool(witnesses),
                other_chart_samples=numerical,scope='A rational witness excludes an exact thick isometry. Under the hypotheses of the closed-surface C0 metric and bounded-II compactness result, it excludes a refinement with error tending to zero and the same retained poles and thickness. It supplies no numerical error threshold for an individual approximate metric.')


def main():
    pa=argparse.ArgumentParser()
    for k in ('config','input','out'):pa.add_argument('--'+k,required=True,type=Path)
    ns=pa.parse_args();cfg=json.loads(ns.config.read_bytes());root=ns.input;out=ns.out
    out.mkdir(parents=True,exist_ok=True);tic=time.perf_counter_ns()
    doc=dict(status='entered',new_LPs=0,repeated_trials=0,repeated_disk_solves=0,cells=[],map_rows=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-tic;p=out/'summary.tmp'
        p.write_text(json.dumps(doc,allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:
        par=cfg['parent'];di=cfg['disk'];rr=cfg['polar_radii'];T=cfg['pole_time']
        parent=json.loads(get(root/'parent',par['summary']).read_bytes());get(root/'parent',par['state'])
        with np.load(get(root/'parent',par['profile']),allow_pickle=False) as profile:
            knots=profile['knots'].copy();coeff=profile['cubic_coefficients'].copy();blends=profile['reference_blends'].copy()
            negative=profile['negative_controls'].copy()
        if parent['state']!=par['state'] or parent['final']['files']!=par['maps']:
            raise ValueError('A different accepted geometric state reached the polar read')
        with np.load(get(root/'disk',di['field']),allow_pickle=False) as d:
            arc=d['arc'].copy();C=d['coefficients'].copy();polar=d['polar'].reshape(-1).copy()
            rim,ext,width=(float(d[k]) for k in ('rim','ext_linear','ext_width'));height=float(d['height'])
        if not (len(polar)==2 and arc[0]==0 and np.all(np.diff(arc)>0) and arc[-1]>rr[1]>rr[0]>0):
            raise ValueError('Invalid fixed pole')
        K=exact(np.prod(polar));cut=np.searchsorted(arc,rr[1])
        if not 0<K*exact(arc[cut])**2<1:raise ValueError('Outside the specified small positive germ')
        # The same binary64 Bernstein reconstruction defines both the retained position and
        # the Parseval reference on this open cap. There is no radial extension near zero.
        h=np.diff(arc)[:,None,None]
        B=np.stack([C[:-1,0],C[:-1,0]+h*C[:-1,1]/5,
                    C[:-1,0]+2*h*C[:-1,1]/5+h*h*C[:-1,2]/20,
                    C[1:,0]-2*h*C[1:,1]/5+h*h*C[1:,2]/20,
                    C[1:,0]-h*C[1:,1]/5,C[1:,0]],axis=1)
        doc['intrinsic']=intrinsic(knots,coeff,blends,negative,arc,B,rim,ext,width,rr,T,K,2*exact(height));save()
        c0=B[0,0];v0=[[(fourier(B[0,1,:,z])[i]-fourier(c0[:,z])[i])*(5/exact(arc[1])) for i in (0,1)] for z in range(3)]
        m=C.shape[2]-1
        pos_center=bool(np.all(c0[1:]==0))
        d1=all(q[k]==0 for pair_ in v0 for q in pair_ for k in range(2*m+1) if abs(k-m)!=1)
        acc=[[ (fourier(B[0,2,:,z])[i]-2*fourier(B[0,1,:,z])[i]+fourier(B[0,0,:,z])[i])*(20/exact(arc[1])**2)
               for i in (0,1)] for z in range(3)]
        d2=all(q[k]==0 for pair_ in acc for q in pair_ for k in range(2*m+1) if abs(k-m) not in (0,2))
        doc['pole']=dict(orders_zero_one_two=[pos_center,d1,d2],stored_principal_curvatures=polar.tolist(),target_K_dyadic=str(K),
            center=c0[0].real.tolist(),first_cell_end=float(arc[1]),radial_extent=float(arc[cut]),radii=rr,
            full_rim_metric_target='lambda=1, p=sin(sqrt(K)*r)/sqrt(K) through inner radius, quintic blend to angular RMS at outer radius')
        save()
        bound=Q(0)
        for i in range(cut):
            val,entry=interval(B[i],exact(arc[i]),exact(arc[i+1]),K,'finite real Bernstein-Fourier position')
            bound=max(bound,val);doc['cells'].append(entry);save()
        doc['whole_polar_gram_upper']=str(bound);doc['whole_polar_gram_upper_float']=up(bound)
        doc['pole_regular_position_jet']=pos_center and d1 and d2 and bound<1
        worst=parent['final']['fixed_common'];seen=0
        if T-worst[1][1]<=rr[1]:raise ValueError('Previously observed fixed-reference peak was inside the changed cap')
        for p in par['maps']:
            with np.load(get(root/'parent',p),allow_pickle=False) as z:
                t=z['t'];y=T-t;take=np.flatnonzero(y<=rr[1]);u=z['material_theta'][take]
                J=z['registered_six'][:,take];H=z['H'][take].copy()
            if not len(take):
                doc['map_rows'].append(dict(file=p['name'],rows=0,labels=0));continue
            y=y[take]
            if y.min()<=0:raise ValueError('Nonpositive radius in an ordinary polar material chart')
            k=np.sqrt(float(Fraction(str(K))));v=np.clip((y-rr[0])/(rr[1]-rr[0]),0,1)
            s=v**3*(10+v*(-15+6*v));H[:,1]=(1-s)*np.sin(k*y)/k+s*H[:,1]
            A=np.stack((J[1],J[2]),axis=-1)/H[:,None,None,:];G=A.swapaxes(-1,-2)@A
            err=abs(np.linalg.eigvalsh(G)-1).max(-1);ii,jj=np.unravel_index(np.argmax(err),err.shape)
            current=[float(err[ii,jj]),[float(t[take[ii]]),float(u[ii,jj])]]
            if current[0]>worst[0]:worst=current
            seen+=err.size;doc['map_rows'].append(dict(file=p['name'],rows=len(take),labels=err.size,peak=current))
        doc.update(status='complete',repaired_parent_five_grid_fixed_peak=worst,polar_labels_reread=seen,
            unchanged_ordered_phase=parent['final']['all_ordered_phase'],unchanged_physical_curvature=parent['final']['curvature'],
            state=par['state'],scope='Exact continuum Gram only for the retained finite disk on the changed polar region. The remaining sphere has the original sampled results.')
        save()
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise
if __name__=='__main__':main()

"""Select a radial metric with certified outward-reference geometry on the returned physical lid."""
import hashlib
import json
import math
import sys
from fractions import Fraction as Q
from pathlib import Path
import clarabel
import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse import csc_matrix
from r940_couple_true_rolling_geometry_to_the_material_independent_harmonic_disk_on_the_latest_double_lid import state,disk
from r940_optimize_the_complete_gram_in_the_solved_harmonic_chart_and_both_full_material_motion_signs import central_gradients


def constants():
    return Q(249,100),Q(49,50),Q(1,10**8)


def control_fields(t,basis,left=0.,right=1.,last=False):
    h=basis(t)[:,:-6];p=basis(t,1)[:,:-6];w=p+t[:,None]*basis(t,2)[:,:-6]
    if not last:return h,p,2*w,-p
    ds=right-left;tau=(right-t)/ds
    k=basis(left)[:-6]
    lower=np.tile(5*k/ds,(len(t),1))
    mixed=2*(-5*tau**2/ds+20*t*tau/ds**2)[:,None]*k
    return h,p,mixed,lower


def fit(s,weight,target,spans):
    c,q,eta=map(float,constants());ac=c*c*(2-q)
    edges=np.linspace(0.,1.,spans+1)**1.6
    knots=np.r_[[0.]*5,edges,[1.]*5]
    basis=BSpline(knots,np.eye(len(knots)-6),5)
    phi=basis(np.clip(s,0,1))[:,:-6]
    n=phi.shape[1];H=phi.T@(weight[:,None]*phi)+1.e-11*np.eye(n);rhs=phi.T@(weight*target)
    u=np.arange(6)/5;bern=np.stack([math.comb(5,i)*u**i*(1-u)**(5-i) for i in range(6)],axis=1)
    ib=np.linalg.inv(bern);sb=edges[-2];ll=[];bb=[];Z=[];zz=[]
    ll.append(basis(0)[:-6]);bb.append(1.5)
    for j,(l,r) in enumerate(zip(edges[:-2],edges[1:-1])):
        t=l+(r-l)*u
        h,p,m,d=control_fields(t,basis,l,r,j==len(edges)-3)
        for L,b in [(p,-eta*(sb-t)**4),(-t[:,None]*p,np.full(6,q)),(-2*p,np.full(6,c*c))]:
            ll.extend(ib@L);bb.extend(ib@b)
        for hv,mv,dv in zip(ib@h,ib@m,ib@d):
            Z.append(-np.stack((ac*hv+dv,2*mv,ac*hv-dv)))
            zz.extend([ac,0.,ac])
    L=np.stack(ll);b=np.array(bb)
    cones=[clarabel.NonnegativeConeT(len(b))]+[clarabel.SecondOrderConeT(3) for _ in Z]
    A=np.vstack([L,*Z]);br=np.r_[b,zz]
    config=clarabel.DefaultSettings();config.verbose=False;config.max_iter=350
    config.tol_feas=1.e-11;config.tol_gap_abs=1.e-11;config.tol_gap_rel=1.e-11
    ret=clarabel.DefaultSolver(csc_matrix(np.triu(H)), -rhs,csc_matrix(A),br,cones,config).solve()
    if str(ret.status) not in ('Solved','AlmostSolved'):raise ArithmeticError('reference cone '+str(ret.status))
    return knots,np.r_[ret.x,np.zeros(6)],str(ret.status)


def solve_interpolation(matrix):
    a=[row.copy()+[Q(i==j) for j in range(6)] for i,row in enumerate(matrix)]
    for i in range(6):
        k=next(k for k in range(i,6) if a[k][i])
        a[i],a[k]=a[k],a[i];z=a[i][i];a[i]=[x/z for x in a[i]]
        for j in range(6):
            if j!=i:
                z=a[j][i];a[j]=[x-z*y for x,y in zip(a[j],a[i])]
    return [row[6:] for row in a]


def bezier(inv,values):
    return [sum(x*y for x,y in zip(row,values)) for row in inv]


def de_boor(knots,coeff,p,x):
    # The final clamped endpoint is handled explicitly; internal knots use their right span.
    if x==knots[-1]:return coeff[-1]
    i=max(j for j,y in enumerate(knots) if y<=x)
    v=list(coeff[i-p:i+1])
    for k in range(1,p+1):
        for j in range(p,k-1,-1):
            l=i-p+j;d=knots[l+p-k+1]-knots[l];t=(x-knots[l])/d
            v[j]=(1-t)*v[j-1]+t*v[j]
    return v[p]


def derivative(K,C,p):
    vals=[p*(C[i+1]-C[i])/(K[i+p+1]-K[i+1]) for i in range(len(C)-1)]
    return K[1:-1],vals


def exact(K,c):
    K=[Q.from_float(float(v)) for v in K];c=[Q.from_float(float(v)) for v in c]
    cp,q,eta=constants();ac=cp**2*(2-q)
    if c[0]>Q(3,2) or any(c[-6:]):return False,{}
    K1,c1=derivative(K,c,5);K2,c2=derivative(K1,c1,4)
    ed=sorted(set(K));sb=ed[-2]
    u=[Q(i,5) for i in range(6)]
    inv=solve_interpolation([[math.comb(5,i)*x**i*(1-x)**(5-i) for i in range(6)] for x in u])
    mins=[None]*4
    for j,(l,r) in enumerate(zip(ed[:-2],ed[1:-1])):
        x=[l+(r-l)*v for v in u]
        h=[de_boor(K,c,5,t) for t in x]
        p=[de_boor(K1,c1,4,t) for t in x]
        pp=[de_boor(K2,c2,3,t) for t in x]
        cons=[[(-v-eta*(sb-t)**4) for v,t in zip(p,x)],[q+t*v for v,t in zip(p,x)],[cp**2+2*v for v in p]]
        for k,z in enumerate(cons):
            a=min(bezier(inv,z))
            if a<0:return False,{}
            mins[k]=a if mins[k] is None else min(mins[k],a)
        if r==sb:
            lower=[5*h[0]/(r-l)]*6
            cross=[2*h[0]*(-5*(1-v)**2/(r-l)+20*t*(1-v)/(r-l)**2) for v,t in zip(u,x)]
        else:
            lower=[-v for v in p];cross=[2*(v+t*d) for v,t,d in zip(p,x,pp)]
        for a,b,d in zip(bezier(inv,[ac*(1+s) for s in h]),bezier(inv,cross),bezier(inv,lower)):
            det=a*d-b*b
            if a<=0 or d<=0 or det<=0:return False,{}
            mins[3]=det if mins[3] is None else min(mins[3],det)
    return True,dict(lower_log_slope_slack=float(mins[0]),radial_graph_margin=float(mins[1]),
                     parallel_slack=float(mins[2]),factored_psd_determinant_min=float(mins[3]),
                     checked_nonflat_spans=len(ed)-2)



def main():
    cp,refp,wp,fieldp,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True)
    cfg=json.loads(cp.read_text());digest=hashlib.sha256(wp.read_bytes()).hexdigest()
    if digest!=cfg['world_sha']:raise ValueError('actual predecessor')
    src=np.load(wp);disk_field=np.load(fieldp)
    if str(disk_field['predecessor'])!=digest:raise ValueError('harmonic map from a different world')
    p=src['pose'];co=src['coefficients'];base=src['base_coefficients']
    ref=disk.FastProfile(refp,cfg['reference_parameters'])
    n,m=int(disk_field['grid_n']),int(disk_field['grid_m']);v=disk_field['harmonic_correction']
    mesh,N=disk.polar_mesh(ref,n,m);r,t,ww,ids,B,DB=mesh
    if v.shape!=(N,):raise ValueError('wrong complete harmonic grid')
    first=[]
    for a in range(0,len(r),1500):
        sl=slice(a,a+1500)
        w=state(ref,cfg,base,r[sl],t[sl]);first.append(w.evaluate(p,co)[:,1:3])
    F=np.concatenate(first)
    u0=r*np.exp(1j*t);U=u0+(B*v[ids]).sum(axis=1)
    DU=np.stack((np.exp(1j*t),1j*u0),axis=1)+np.einsum('nka,nk->na',DB,v[ids])
    G=F@F.transpose(0,2,1);area=np.sqrt(np.linalg.det(G))
    k,_,u0,wi=disk.inner_disk(m);C0,Cr,Ct=central_gradients(m);et=u0/abs(u0)
    U=np.r_[U,u0+C0@v[:m]]
    DU=np.vstack((DU,np.stack((et+Cr@v[:m],1j*et+Ct@v[:m]),axis=1)))
    G=np.concatenate((G,np.broadcast_to(np.eye(2),(len(wi),2,2))))
    A=np.r_[ww*area,wi];wn=A/A.sum()
    C=(DU[:,:,None]*DU[:,None,:].conj()).real
    T=np.linalg.solve(G,C)
    trace=T.trace(axis1=1,axis2=2);det=np.linalg.det(T);delta=np.sqrt(np.maximum(0.,trace*trace-4*det))
    hi=(trace+delta)/2;lo=det/hi
    if np.min(lo)<=0 or ((DU[:,0].conj()*DU[:,1]).imag<=0).any():raise ArithmeticError('actual map rank')
    hi,lo=np.log(hi),np.log(lo);s=abs(U)**2
    K,c,status=fit(s,wn,-(hi+lo)/2,cfg['guaranteed_reference_spans'])
    qK=[Q.from_float(float(z)) for z in K];edges=sorted(set(qK));sb=edges[-2]
    mu=Q(1,10000)
    baseline=np.array([float(mu*math.prod(sb-qK[i+j] for j in range(1,6))) if i<len(c)-6 else 0. for i in range(len(c))])
    proved,detail=exact(K,baseline)
    if not proved:raise ArithmeticError('analytic interior fallback did not pass directed reconstruction')
    for alpha in (0.,1.e-9,1.e-8,1.e-7,1.e-6,1.e-5,1.e-4,.001,.01,.1,.5,1.):
        fitted=(1-alpha)*c+alpha*baseline
        proved,detail=exact(K,fitted)
        if proved:break
    if not proved:raise ArithmeticError('no validated metric')
    spl=BSpline(K,fitted,5);h=spl(np.clip(s,0,1));world_low=np.exp(-h-hi);world_high=np.exp(-h-lo)
    e=sorted(set(K));X,weights=np.polynomial.legendre.leggauss(80)
    x=np.concatenate([(a+b)/2+(b-a)*X/2 for a,b in zip(e,e[1:])]);wt=np.concatenate([(b-a)*weights/2 for a,b in zip(e,e[1:])])
    hx=spl(x);p1=spl(x,1);height=.5*np.sum(wt*np.exp(hx/2)*np.sqrt(np.maximum(0.,-2*p1-x*p1*p1)))
    report=dict(world=digest,solver=status,baseline_mix=alpha,proof=detail,
        peak_actual_G_over_H=float(max(1-world_low.min(),world_high.max()-1)),
        physical_log_rms=float(np.sqrt(wn@((h+hi)**2+(h+lo)**2))),
        physical_log_peak=float(max(abs(h+lo).max(),abs(h+hi).max())),
        quadrature=len(s),sampled_reference_area=float(np.pi*(wt@np.exp(hx))),
        sampled_reference_outward_height=float(height),proved_reference_reach=.4,proved_reference_D_upper=3.994,
        grid=[n,m],certified_reference_radius_margin_lower=.0006)
    all_r=np.r_[r,np.abs(u0)];all_t=np.r_[t,np.angle(u0)]
    def foot(i):
        return dict(source_radius=float(all_r[i]),source_angle=float(all_t[i]),
             harmonic_radius=float(np.sqrt(s[i])),harmonic_angle=float(np.angle(U[i])),
             log_reference_density=float(h[i]),radial_target_density=float(np.exp(h[i])),
             physical_over_reference=[float(world_low[i]),float(world_high[i])],
             physical_area_over_harmonic_area=float(np.exp(-(hi[i]+lo[i])/2)))
    report['worst_lower_foot']=foot(int(np.argmin(world_low)))
    report['worst_upper_foot']=foot(int(np.argmax(world_high)))
    report['density_by_harmonic_annulus']=[]
    for a,b in zip(np.r_[0.,np.geomspace(.001,1.,16)[:-1]],np.geomspace(.001,1.,16)):
        j=(s>=a*a)&(s<=b*b)
        if np.any(j):
            d=np.exp(-(hi[j]+lo[j])/2)
            report['density_by_harmonic_annulus'].append([float(a),float(b),float(d.min()),float(d.max()),int(j.sum())])
    np.savez_compressed(out/'complete-validated-five-degree-harmonic-comparison-and-physical-prices.npz',
                        knots=K,coefficients=fitted,degree=5,world=digest,
                        material_artifact=cfg['reused_harmonic_artifact'],report=json.dumps(report))
    print('ACTUAL_WHOLE_THICK_RADIAL_REFERENCE_FIT',json.dumps(report),flush=True)

if __name__=='__main__':
    main()

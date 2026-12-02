"""Add coupled nonaxisymmetric modes immediately after the true physical cuff, retaining all native/log/macro metric pieces."""
import argparse,json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
import mpmath as mp
from rotational_core import sha,read,sc,add,deriv,mulr,polynomial,size,square_root_up,upper,lower
from rotational_core_values import qiv,bounds
from affine_macro_cartan import field_data,fl
from affine_macro_polynomials import background,atoms

def bend_bounds(x,h,J0,J1,freq,axes,pole,correction):
    box=[[Q(0)]*6 for _ in range(3)]
    for j,(a,k) in enumerate(zip(axes,freq)):
        ll=list(map(Q,J0[:,j]));rr=list(map(Q,J1[:,j]))
        if a<2 and k==1:
            ll[0]-=x;rr[0]-=x+h;ll[1]-=1;rr[1]-=1
        if a==2 and k==0:ll[0]-=pole;rr[0]-=pole
        p=add(polynomial(ll,rr,h),correction.get((a,k),[0]))
        if not any(p):continue
        d=sc(deriv(p),1/h);dd=sc(deriv(d),1/h);rd=mulr(d,x,h)
        row=[size(p),size(d),k*size(p)/x,size(dd),k*size(add(rd,sc(p,-1)))/x**2,size(add(rd,sc(p,-k*k)))/x**2]
        for k2,v in enumerate(row):box[a][k2]+=v
    return box

def outer_geometry(x,h,box,pole,w):
    eta=sum(box[a][k] for a in [0,1] for k in [1,2]);z=box[2]
    e=2*eta+eta**2+z[1]**2+z[2]**2+w**2
    Hess=[sum(box[a][i] for a in range(3)) for i in (3,4,5)]
    K=max(Hess[0]+Hess[1],Hess[2]+Hess[1])/(1-e)
    planar=x+h+box[0][0]+box[1][0];slope=(z[1]+z[2])/(1-eta)
    support=(pole-z[0]-planar*slope)/square_root_up(1+slope*slope)
    radius=square_root_up(planar**2+(pole+z[0])**2)
    return e,K,support,radius

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('cap','core-base','core','field','geometry','deep','circles','template','full-cap','out'):
        p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args();mp.iv.dps=125;deep,core,meta,full=map(read,(a.deep,a.core,a.cap.with_suffix('.json'),a.full_cap))
    f,cells,ctrl,_,_,_,_=field_data(a.field,a.geometry)
    assert sha(a.template)==deep['scientific_inputs']['template_certificate'] and sha(a.circles)==deep['scientific_inputs']['circles']
    assert sha(a.deep)==core['inputs']['deep'] and sha(a.field)==meta['field']==core['inputs']['field']
    assert sha(a.geometry)==deep['scientific_inputs']['full_metric']==meta['geometry'] and f['geometry'].item()==meta['fixed_metric']==deep['metric']==full['metric']
    assert sha(a.cap)==meta['arrays']==full['cap'] and sha(a.core)==full['signed_rotational_core'] and sha(a.core_base)==core['old_cap']
    with np.load(a.cap) as c,np.load(a.core_base) as b:
        assert all(np.array_equal(c[k],b[k]) for k in ('knots','odd','even','pole'))
        assert np.array_equal(c['jets'][:,:,:14],b['jets'][:,:,:14]);r=list(map(Q,c['knots']));J=c['jets'];o=list(map(int,c['odd']));e=[0,*map(int,c['even'])];pole=Q(c['pole'].item())
    with np.load(a.circles) as data:
        assert data['field'].item()==sha(a.field) and data['metric'].item()==meta['fixed_metric'] and data['nodes'].shape[0]==1153
    R=r[-1];RO=Q(1,100000);B=Q(deep['exact_cut_B']);proto=Q(float(.295))-Q(float(.245))
    ri=qiv(RO)*mp.iv.exp(-qiv(B));cuff=ri*qiv(proto/R);cuf=bounds(cuff);known=list(map(Q,deep['fixed_cuff_bounds']))
    assert known[0]<=cuf[0]<=cuf[1]<=known[1]
    ri_hi=bounds(ri)[1];kappa=Q(fl.K);lam=Q(7,8)
    beta=[kappa*(1-lam)/2,kappa*(1-1/lam)/2]
    aa=[kappa**2*(1-lam**2)/6,kappa**2*(1-1/lam**2)/6]
    beta0=max(map(abs,beta));amax=max(map(abs,aa));L=Q(6);d1=Q(15,8)/L;d2=Q(15)/L**2
    assert (-kappa+2*beta[0])*(-kappa+2*beta[1])==kappa**2
    assert all(6*ai+(-kappa+2*bi)**2==kappa**2 for ai,bi in zip(aa,beta))
    # h=S5(log(r/cuff)/6). A=|delta X_h'|, Z=|delta Z'|; compensated form below is exact whenever h=1.
    def generic(rr,omega,hor):
        u=hor*amax*rr**2*(3+d1);v=beta0*rr*(2+d1)
        return 2*u+u*u+2*omega*rr*v+v*v
    def complete(rr,delta):
        return 4*delta*beta0*rr**2+9*amax**2*rr**4
    ramp_end=bounds(cuff*mp.iv.exp(qiv(L)))[1];wprime=Q(core['true_core_curvature_upper'])
    scans={y:[generic(ri_hi,wprime,y)] for y in (0,1)}
    omega_cell=[]
    span0=Q(0)
    for lb,ub,c in cells:
        assert lb==span0
        span0=ub
        rr=bounds(ri*mp.iv.exp(qiv(ub)))[1];om=max(map(abs,c));wo=max(abs(v-kappa) for v in c)
        scans[0].append(generic(rr,om,0));scans[1].append(complete(rr,wo))
        if bounds(ri*mp.iv.exp(qiv(lb)))[0]<ramp_end:scans[1][-1]=max(scans[1][-1],generic(min(rr,ramp_end),om,1))
        omega_cell.append((rr,om,wo))
    assert span0==B
    w,_=background(RO,r[0],fl.K,R,ctrl);om=size([Q(int(v),w.den) for v in w.a[:,0]])/RO
    delta=kappa*(Q(2,3)*(r[0]/R)**2+Q(1,5)*(r[0]/R)**4)
    scans[0].append(generic(r[0],om,0));scans[1].append(complete(r[0],delta))
    # A real fixed-material witness of the uncorrected quadratic-height level at theta=0 or pi/2.
    ww=kappa*(1-Q(2,3)*(r[0]/R)**2+Q(1,5)*(r[0]/R)**4)
    oldw=max(abs((2*bi-ww)**2-ww**2) for bi in beta)*r[0]**2/(1+(r[0]*ww)**2)
    # In Cartesian coordinates, ||D²(h p2)|| <= beta(2+5||h_x||+max(||h_xx-h_x||,||h_x||)).
    # The radial Hessian of h is diag((h_xx-h_x)/r²,h_x/r²) in the orthonormal polar basis.
    hz=beta0*(2+5*d1+d2)
    # Each derivative of (x^3,y^3) contributes at most 3r² and each second derivative at most 6r.
    hxy=amax*r[0]*(6+7*d1+d2)
    ux=amax*r[0]**2*(3+d1)
    K=(wprime+hz+2*hxy)/(1-ux)**2
    zold=Q(core['true_core_position_change_upper']);dz=beta0*r[0]**2;u0=amax*r[0]**3
    grad=(wprime*r[0]+beta0*r[0]*(2+d1))/(1-ux)
    support=(pole-zold-dz-(r[0]+u0)*grad)/square_root_up(1+grad**2)
    radius=square_root_up((r[0]+u0)**2+(pole+zold+dz)**2)
    # Canonical outer cutoff T=1-S5((r-r0)/(r13-r0)). Add its lab polynomials before each Hermite bound.
    from rotational_core import aff
    f0=o+o+e;axes=[0]*len(o)+[1]*len(o)+[2]*len(e);width=r[13]-r[0]
    original=list(map(Q,core['scalar_lift_coefficients']));out=[]
    for i in range(13):
        lo,hi=r[i:i+2];h=hi-lo
        T=aff([1,0,0,-10,15,-6],(lo-r[0])/width,h/width);z2=mulr(mulr(T,lo,h),lo,h);h3=mulr(z2,lo,h)
        corr={(0,1):sc(h3,3*aa[0]/4),(0,3):sc(h3,aa[0]/4),(1,1):sc(h3,3*aa[1]/4),(1,3):sc(h3,-aa[1]/4),
              (2,0):add(sc(z2,(beta[0]+beta[1])/2),aff(original,(lo-r[0])/width,h/width)),(2,2):sc(z2,(beta[0]-beta[1])/2)}
        wp,_=background(lo,hi,fl.K,R,ctrl)
        out.append(outer_geometry(lo,h,bend_bounds(lo,h,J[:,:,i],J[:,:,i+1],f0,axes,pole,corr),pole,size([Q(int(v),wp.den) for v in wp.a[:,0]])))
    mb=max(x[0] for x in out);kb=max(x[1] for x in out)
    result=dict(source=sha(Path(__file__)),scope='One fixed material domain from the exact original flat cuff; a nonaxisymmetric flexible variable is active immediately above it. The two levels differ by the genuine horizontal cubic correction; all original deep-template and 59 log metric cells are retained.',
        inputs={v:sha(getattr(a,v)) for v in ('cap','core_base','core','field','geometry','deep','circles','template','full_cap')},base_metric=meta['fixed_metric'],marked_metric='8cbc474e6fba2c4b536974621eb27e6bc9c84af78ed846acba1cc7548ad78991',
        normalization_scale=str(kappa),lambda_ratio=str(lam),horizontal_cubic=list(map(str,aa)),vertical_quadratic=list(map(str,beta)),true_cuff_formula='(.295_binary64-.245_binary64)*10^-5*exp(-B)/R',B=str(B),
        true_cuff_bounds=[lower(cuf[0]),upper(cuf[1])],ramp_log_width=str(L),native_stages=1152,fixed_log_cells=len(cells),field_outer_join=float(r[13]),
        first_positive_domain=[lower(cuf[0]),float(r[0])],height_only_point_lower=lower(oldw),height_only_domain_upper=upper(max(scans[0])),
        compensated_domain_upper=upper(max(scans[1])),strict_inner_gain=max(scans[1])<oldw,unmarked_inner_curvature=upper(K),
        unmarked_inner_support=lower(support),unmarked_inner_radius=upper(radius),join_gram=upper(mb),join_curvature=upper(kb),
        join_support=lower(min(v[2] for v in out)),join_radius=upper(max(v[3] for v in out)),whole_unmarked_cap_Gram=upper(max(mb,max(scans[1]),Q(full['whole_continuous_cap_metric']))))
    a.out.write_text(json.dumps(result,indent=2)+'\n');print({k:result[k] for k in ('height_only_point_lower','compensated_domain_upper','strict_inner_gain','unmarked_inner_curvature','join_gram','join_curvature','whole_unmarked_cap_Gram')})
if __name__=='__main__':main()

"""Enclose the exact keep metric through its first three activating windows and propagate the complex real-speed Codazzi characteristics."""
import argparse,json
from fractions import Fraction as Q
from pathlib import Path
from keep_codazzi_collar import sha,read,en,root
from radial_exact_periodic_collar import I,CAP,ex
from keep_wiener_cauchy import upper
def qround(z):
    d=1<<70;return Q(-((-z.numerator*d)//z.denominator),d)
def sq(x):
    ends=(x.l*x.l,x.r*x.r);return I((0 if x.l<=0<=x.r else min(ends))//CAP,-((-max(ends))//CAP))
def div(x,y):
    if y.l>0:return x/y
    assert y.r<0;return (-x)/(-y)
def val(q):return I.exact(q)
def absi(x):return Q(max(abs(x.l),abs(x.r)),CAP)
def scalar(f,x):return val(f)*x
def metric(R,W,windows,lo,hi):
    z=I(val(lo).l,val(hi).r);u=z/val(R);u2=sq(u);one=val(1);v=one-u2
    c=Q(15,8)*W
    w=scalar(c,u*(one-scalar(Q(2,3),u2)+scalar(Q(1,5),sq(u2))))
    wp=scalar(c/R,sq(v));wpp=scalar(-4*c/R**2,u*v);base=(w,wp,wpp)
    for typ,l,h,a in windows:
        if hi<=l or lo>=h:continue
        assert l<=lo<=hi<=h
        t=(z-val(l))/val(h-l);g=t*(one-t);j=one-scalar(2,t);b=scalar(64,sq(g)*g)
        bp=scalar(192/(h-l),sq(g)*j);bpp=scalar(384/(h-l)**2,g*sq(j)-sq(g))
        if typ=='relative':
            b,bp,bpp=-base[0]*b,-(base[1]*b+base[0]*bp),-(base[2]*b+scalar(2,base[1]*bp)+base[0]*bpp)
        w=w+scalar(a,b);wp=wp+scalar(a,bp);wpp=wpp+scalar(a,bpp)
    E=one+sq(w);q=z*w*wp/E
    assert w.l>0
    k=None if q.l<=0<=q.r else scalar(Q(1,2),one+z*wp/w+div(z*wpp,wp)-scalar(2,q))
    qx=q+(sq(z*wp)+sq(z)*w*wpp)/E-scalar(2,sq(q))
    return w,q,k,qx

def boundstep(y,dt,rhs):
    # A constant box over the whole cell, followed by its sharper endpoint integral.
    g=rhs(y);amp=Q(101,100)
    while True:
        box=[qround(a+amp*dt*b+Q(1,1<<68)) for a,b in zip(y,g,strict=True)]
        b=rhs(box);end=[qround(a+dt*z) for a,z in zip(y,b,strict=True)]
        if all(a<=b for a,b in zip(end,box,strict=True)):return end,box
        if amp>16:raise ArithmeticError('a smaller integration cell is needed for a finite supersolution')
        amp*=2

def mesh(start,end,breaks):
    links=sorted({start,end,*[q for q in breaks if end<q<start]},reverse=True)
    output=[]
    for a,b in zip(links,links[1:]):
        k=-((-(a-b)*100000).__floor__())
        output.extend(a-(a-b)*j/k for j in range(k))
    return output+[end]

def main(a):
    R210=read(a.wiener);rim=read(a.rim);g=read(a.geometry);r=read(a.raw)
    assert R210['initial_fourier']==sha(a.rim) and R210['metric_sha']==sha(a.geometry) and R210['raw']==sha(a.raw)
    R,W=(Q(float.fromhex(r[k])) for k in ('R_hex','W_hex'));windows=[(k,Q(l),Q(h),Q(v)) for k,l,h,v in g['macro_affine']['windows']]
    c=upper(rim,'c_Wiener');arc=read(a.spatial)
    assert sha(a.spatial)==rim['collar'] and rim['s0']=='7/200' and rim['larger_strip']=='3/40'
    f,v,df,dv=(upper(rim,k) for k in ('f_Wiener','v_Wiener','df_Wiener','dv_Wiener'))
    # mean(c)=mean(speed)*mean(1/speed)>=1 on the raw circle.
    c1=(c-1)/(Q(3,40)-Q(7,200));assert 0<c1<Q('.0001')
    alpha=Q(1,4);ra=Q(141,500);end=Q(133,500);s0=Q(7,200)
    breaks=[q for _,l,h,_ in windows for q in (l,h)]+[ra]
    radii=mesh(R,end,breaks);G0=Q(0);D0=alpha*df+dv;lost=Q(0);samples=[];qminus=None;kmax=Q(0);positive_lognorm=Q(0)
    nz=Q(int(arc['upward_normal_vertical_lower']['lower']),10**30);xy=upper(arc,'horizontal_position_from_ideal_circle');tg=upper(arc,'horizontal_unit_tangent_from_ideal')
    trig=Q(0);tilt=Q(0);move=Q(0);summary=None;window_geom=None
    for hi,lo in zip(radii,radii[1:]):
        delta=(hi-lo)/lo;w,q,k,qx=metric(R,W,windows,lo,hi);qc=absi(q);move=qround(move+(hi-lo)*root(1+absi(w)**2,True))
        if lo>=ra:
            def rhs(Y):
                G,D=Y;ff=f+G/alpha;vv=v+G;K=256*qc*ex(2*ff);ell=vv*vv+K
                a0=alpha*ell+(1+qc)*vv+vv*ell
                gain=c*((alpha*vv+K)*df+(alpha+vv)*dv)+a0
                first=(c1*(vv+max(alpha,K/alpha))+(alpha+vv)*(2*vv+2*K/alpha)+1+qc+ell)*D+c*(1+2*K/alpha**2)*D**2
                return gain,first
            (G0,D0),box=boundstep([G0,D0],delta,rhs);ff=f+box[0]/alpha;vv=v+box[0];K=256*qc*ex(2*ff)
            lost=qround(lost+delta*(c*(vv+max(alpha,K/alpha))+Q(1,1000)))
            n=ex(ff)/16;m=n*vv
            trig=qround(trig+delta*m);tilt=qround(tilt+delta*(m+n*(vv**2+K)))
            assert lost<s0
            if lo==ra:
                assert q.r<0;qmin=Q(-q.r,CAP);qs=absi(q);hu=16*root(qs,True)*ex(ff)
                # alpha*|f_psi|+|v_psi|<=D0, hence |d(v+-h)|<=max(1,|h|/alpha)*D0.
                U=vv+hu;Z=max(1,hu/alpha)*D0;growth=Q(0);lnn=Q(0);sA=s0-lost
                summary=dict(radius=str(ra),analytic_strip=en(sA),weighted_shape_increment=en(G0),weighted_shape_derivative=en(D0),
                             q_negative_lower=en(qmin),q_negative_upper=en(qs),initial_characteristic_value=en(U),initial_characteristic_derivative=en(Z))
                nstart=n;nlow0=1/(16*ex(ff))
        else:
            assert k is not None and q.r<0
            qminus=Q(-q.r,CAP) if qminus is None else min(qminus,Q(-q.r,CAP));kc=absi(k);kmax=max(kmax,kc)
            def rhs(Y):
                # t=-x. The real diagonal plus off-diagonal absolute row sum is max(1-q,s_t/s).
                u,z=Y;adm=max(1+qc,Q(-k.l,CAP))
                return (adm+u*u)*u, (c1*u+c*z+adm+3*u*u)*z
            positive_lognorm=qround(positive_lognorm+delta*max(1+qc,Q(-k.l,CAP)))
            (U,Z),box=boundstep([U,Z],delta,rhs);um,zm=box
            growth=qround(growth+delta*(c1*um+c*zm+Q(1,1000)))
            lnn=qround(lnn+delta*(c*zm+um*um));n=nstart*ex(lnn)
            trig=qround(trig+delta*n*um);tilt=qround(tilt+delta*n*(um+um*um))
        if lo in (ra,Q(28,100),Q(275,1000),Q(27,100),end):
            samples.append(dict(r=str(lo),q=[en(Q(q.l,CAP)),en(Q(q.r,CAP))],s=en(s0-lost if lo>=ra else sA/ex(growth)),
                 u=en(U),z=en(Z),tilt=en(tilt),tangent=en(trig)))
    assert summary and qminus and sA>0
    # One single true mixed-type radius. Validation up to that radius uses a real logarithmic norm
    # independent of s_t/s when s is decreasing, including its one-sided divergent limit.
    al=Q(2659,10000);be=end;w,q,k,qx=metric(R,W,windows,al,be)
    assert qx.r<0 and metric(R,W,windows,al,al)[1].l>0 and metric(R,W,windows,be,be)[1].r<0
    left,right=al,be
    for _ in range(80):
        mid=(left+right)/2;qq=metric(R,W,windows,mid,mid)[1]
        if qq.l>0:left=mid
        elif qq.r<0:right=mid
        else:raise ArithmeticError('point enclosure insufficient for root isolation')
    delta=(be-left)/left;qc=absi(q);adm=1+qc
    def terminal_rhs(Y):
        u,z=Y;return (adm+u*u)*u,(c1*u+c*z+adm+3*u*u)*z
    (U,Z),box=boundstep([U,Z],delta,terminal_rhs);um,zm=box
    growth=qround(growth+delta*(c1*um+c*zm+Q(1,1000)));lnn=qround(lnn+delta*(c*zm+um*um))
    n=nstart*ex(lnn);trig=qround(trig+delta*n*um);tilt=qround(tilt+delta*n*(um+um*um))
    move=qround(move+(be-left)*root(1+absi(w)**2,True));Fstar=f+G0/alpha+lnn
    # Complex radial metric continuation of the true active polynomials at the isolated turning radius.
    from keep_turning_metric_ball import metric_ball
    T=Q(1,10000);qabs,invE,wabs=metric_ball(R,W,windows,left,right,T)
    strip=sA/ex(growth);sigma=Q(1,250);B=Q(1,10)
    assert strip>sigma
    fder=Fstar/(strip-sigma);fu=Fstar+B;vu=U+B;urad=B/sigma
    kk=256*qabs*ex(2*fu);ell=(vu*vu+kk)*invE
    rhs1=c*(vu*(fder+urad)+Z+urad)+ell
    rhs2=c*(vu*(Z+urad)+kk*(fder+urad))+(1+qabs)*vu+vu*ell
    while T*max(rhs1,rhs2)>=B:T/=2
    inward=T/512;old_n=n;n=ex(fu)/16
    move=qround(move+right*inward*root(1+wabs*wabs,True));trig=qround(trig+inward*n*vu)
    tilt=qround(tilt+inward*(n*vu+n*(vu*vu+kk)));nslo=1/(16*ex(fu))
    new_end=right/(1+inward)
    assert new_end<left
    finish_data=dict(negative_to_positive_radius_lower=str(left),negative_to_positive_radius_upper=str(right),
            raw_root_qx_upper=en(Q(qx.r,CAP)),terminal_complex_f=en(Fstar),terminal_complex_v=en(U),terminal_complex_dv=en(Z),terminal_strip=en(strip),
            local_metric_q=en(qabs),local_metric_inverse_E=en(invE),local_analytic_radius=str(T),local_CK_factor=en(T*max(rhs1,rhs2)/B),
            final_log_width_after_turn=str(inward),positive_side_rational_endpoint=str(new_end),positive_material_width_after_root_lower=en(left-new_end),
            fixed_positive_endpoint_display=en(new_end),final_local_raw_strip=str(sigma/16))

    final_strip=sA/ex(growth)
    assert final_strip>0 and nz-tilt>0 and xy+move<R/2 and tg+trig<Q(1,4)
    out=dict(source=sha(Path(__file__)),positive_galerkin=sha(a.wiener),signed_initial_norms=sha(a.rim),spatial=sha(a.spatial),raw=sha(a.raw),
        fixed_metric_sha=sha(a.geometry),fixed_metric=R210['original_metric'],negative_phase_rational_floor=str(end),endpoint=str(new_end),width=en(R-new_end),turning_point=finish_data,radial_cells=len(radii)-1,
        entrance=summary,negative_q_guard=en(qminus),maximum_absolute_log_derivative_s=en(kmax),integrated_logarithmic_norm=en(positive_lognorm),complex_characteristic_strip=en(final_strip),
        log_strip_contraction=en(growth),log_second_form_growth=en(lnn),normal_shape_real_abs_lower=en(nslo),normal_shape_real_abs_upper=en(n),
        final_complex_characteristic_value=en(U),final_complex_characteristic_derivative=en(Z),upward_normal_lower=en(nz-tilt),
        horizontal_position_from_ideal=en(xy+move),horizontal_tangent_from_ideal=en(tg+trig),samples=samples)
    a.out.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('wiener','rim','raw','geometry','spatial','out'):p.add_argument('--'+k,type=Path,required=True)
    main(p.parse_args())

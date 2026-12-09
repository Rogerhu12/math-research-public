"""Directed meridian jets, both transfer columns and physical height on a new reciprocal ridge."""
import json
import sys
from fractions import Fraction as F
from pathlib import Path
from flint import arb,ctx
from r940_enclose_a_wide_physical_early_ridge_before_the_unchanged_ninth_morse_filter_section import a,absolute,sym,cut


def main():
    cfg,out=map(Path,sys.argv[1:]);cf=json.loads(cfg.read_text());out.mkdir(exist_ok=True)
    ctx.prec=cf["bits"]
    N=cf["primitive_subdivisions"]
    ss=[cut(F(i,N)) for i in range(N+1)]
    sums=[arb(0)]
    for j in range(N):
        sums.append(sums[-1]+ss[j].union(ss[j+1])/N)
    def primitive(x):
        if x>F(1,2):return a(x)-a(".5")+primitive(1-x)
        n=int(x*N);w=x-F(n,N)
        return sums[n] if w==0 else sums[n]+a(w)*ss[n].union(cut(x))
    K=a("2.45");v0=a(".714");low=a(cf["low_level"]);high=a(".065")
    smooth=a(".0016");D=a(".004");l0=a(".014")
    r9=a(F(1386,1000)+F(6,100)*sum(F(1,i*i) for i in range(1,9)))
    loww=a(".00002")*arb(-2).exp()*(a(".02")/(81*r9))**2
    v9=loww/(1+loww**2).sqrt()
    ad=K*a(".052")*low;au=K*a(".042")*low;af=K*a(".003")*v9
    def phi(v,h):return v-h/v
    def invert(z,h):
        root=(z*z+4*h).sqrt()
        if z.mid()<0:return 2*h/(root-z)
        return (root+z)/2
    legs=[];r=arb(1)
    def add(ell,fn,lab,h,zd,constant=False):
        nonlocal r
        assert ell>0
        legs.append((r,ell,fn,lab,h,zd,constant))
        r+=ell
    def old_germ(t):
        n=v0-a("2.4")*D*a(t);S=cut(t)
        # One subtraction is factored symbolically to keep the flat old jet.
        return phi(n,ad)+S*ad*(v0-n)/(v0*n)
    z0=phi(v0,ad)-a("2.4")*D
    add(D,old_germ,"old-germ",ad,a("2.401"))
    add(D,lambda t:z0-D*(a("2.4")*a(t)+(K-a("2.4"))*primitive(t)),"slope-change",ad,K)
    z1=z0-D*(K+a("2.4"))/2
    def linear(zl,zr,t):
        return zl+(zr-zl)*a(t) if t<=F(1,2) else zr+(zl-zr)*a(1-t)
    zi=phi(low,ad)+K*smooth/2
    add((z1-zi)/K,lambda t:linear(z1,zi,t),"physical-descent",ad,K)
    add(smooth,lambda t:phi(low,ad)+K*smooth*primitive(1-t),"end-of-descent",ad,K)
    add(l0,lambda t:phi(low,ad),"low-flat",ad,arb(0),True)
    def change(left,right,h,sg,lab):
        zl=phi(left,h);zr=phi(right,h)
        add(smooth,lambda t:zl+sg*K*smooth*primitive(t),lab+"-start",h,K)
        add(sg*(zr-zl)/K-smooth,lambda t:linear(zl+sg*K*smooth/2,zr-sg*K*smooth/2,t),lab+"-slope",h,K)
        add(smooth,lambda t:zr-sg*K*smooth*primitive(1-t),lab+"-arrive",h,K)
    change(low,high,au,1,"up")
    width=r9-r-(phi(high,af)-phi(v9,af))/K-smooth
    add(width,lambda t:phi(high,af),"positive-flat",af,arb(0),True)
    change(high,v9,af,-1,"down")
    assert (r-r9).contains(0) and width>a(".018")
    # Every leg is monotone, including the first germ. There z' differs from
    # -2.4 by at most 2.4a/min(n)^2 + 5a*2.4/(min(n)*.714) < .001.
    assert a("2.4")*ad/a(".70")**2+5*ad*a("2.4")/(a(".70")*v0)<a(".001")
    def w(v):return v/((1-v)*(1+v)).sqrt()
    slabs=[]
    for r0,h,fn,lab,param,zd,constant in legs:
        def process(t0,t1,vv0,vv1,depth):
            assert depth<65
            wb=w(vv0).union(w(vv1))
            if not constant and wb.upper()>a("1.07")*wb.lower():
                mid=(t0+t1)/2;vm=invert(fn(mid),param)
                process(t0,mid,vv0,vm,depth+1);process(mid,t1,vm,vv1,depth+1)
                return
            slabs.append((r0+h*a(t0),r0+h*a(t1),vv0.union(vv1),wb,param,zd,constant,lab,t0))
        nb=1 if constant else cf["sections_per_leg"]
        vl=invert(fn(F(0)),param)
        for i in range(nb):
            t1=F(i+1,nb);vr=invert(fn(t1),param)
            process(F(i,nb),t1,vl,vr,0);vl=vr
    report={};fc=arb(1);gc=a("-2.938336171810089e-10").union(a("-2.933450393054158e-10"))
    height=arb(0);excess=arb(0);cart=[arb(0) for _ in range(7)]
    oldr=None;selected=[];bb=[]
    def grow(x,y):return arb(max(x.upper(),y.upper()))
    for xl,xr,vv,wb,aa,dp,con,lab,tl in reversed(slabs):
        dr=xr-xl;wm=wb.mid();Q=wm
        fm=absolute(fc);gm=absolute(gc)
        if con:
            slope=4*fc/xr+gc/wb
            fl=fc-dr*slope;gl=wb*(slope-4*fl/xl)
            mf=grow(fm,absolute(fl));mg=grow(gm,absolute(gl))
            # g=w(f'-4f/r) is monotone on a constant-w leg.
        else:
            U=dr*Q/wb.lower();V=dr*12*wb.upper()/(Q*xl**2);d0=4*dr/xl
            assert d0<1 and U*V < (1-d0)**2
            e=1/((1-d0)**2-U*V)
            mf=e*(fm+U*gm/Q);mg=e*(gm+Q*V*fm)
            ju=dr*absolute(Q/wb-Q/wm);jv=dr*absolute(12*(wb-wm)/(Q*xl**2))
            ea=sym(absolute(e**2*(U*jv+V*ju)))
            fl=(1-4*dr/xr+ea)*fc+(-dr*Q/wm+sym(absolute(e**2*(ju+U*U*jv))))*gc/Q
            gl=(12*dr*wm/(Q*xl*xr)+sym(absolute(e**2*(jv+V*V*ju))))*Q*fc+(1+4*dr/xl+ea)*gc
        vn=vv.upper();den=vv.lower()**2+aa
        f1=4*mf/xl+mg/wb.lower()
        r2=dp*mg/(den*(1-vn**2).sqrt())
        a0=xr*mg/3;a1=wb.upper()*f1
        a2=4*dp*mf/(xl*((1-vn**2).sqrt())**3)
        ss2=dp*(4*vn*mf/xl+(1+vn**2)*mg/den)
        for i,y in enumerate((mf,f1,r2,a0,a1,a2,ss2)):cart[i]=grow(cart[i],y)
        fc,gc=fl,gl; height+=dr*wb;excess+=dr*wb**2/(1+(1+wb**2).sqrt())
        bb.append((xl,xr,dr,wb**2))
        if tl == 0 or tl in (F(1,4),F(1,2),F(3,4)):
            selected.append((xl,fl,gl,lab))
    assert not fc.contains(0)
    vals=[v/abs(fc).lower() for v in cart]
    f0,f1,f2,a0,a1,a2,ss2=vals
    # The horizontal frequencies are 1 and 3 (their absolute weights sum to |A|).
    # Polar-to-Cartesian transformation contributes at most the displayed terms.
    j0=f0+a0;j1=f1+a1+2*f0+3*a0
    j2=f2+a2+2*(2*f1+3*a1)+(f1+a1)+4*f0+9*a0+2*f0+3*a0
    def B(x):return [str(x.lower()),str(x.upper())]
    report.update(new_head_height=B(height),meridian_excess=B(excess),first_to_ninth=B(fc),
                  cut_line=B(4+gc/(w(v0)*fc)), complete_radial_bounds=[B(x) for x in vals],
                  cartesian_jet_bound=B(grow(grow(j0,j1),j2)),physical_meridian_acceleration_bound=B(ss2),
                  positive_plateau=B(width),slabs=len(slabs))
    print("DIRECT_NEW_HEAD_PRIOR_TO_RENORMALIZATION",json.dumps(report),flush=True)
    out.joinpath("direct-new-head.json").write_text(json.dumps(report)+"\n")
    old=json.loads(Path("saved-weighted/weighted-true-motion-and-height-on-the-actual-first-eight-layers.json").read_text())
    last=max(old["all_sections"],key=lambda row:row["radius"])
    delta=a(".000020")
    assert float(r9.mid())-.00001954<last["radius"]<=float(r9.mid())
    # Saved addresses omit the right endpoint of the eighth fall. The last
    # address is one eighth of this h_8/2 leg from it. Only a scalar bound
    # on this last subinterval is needed. No installed layer is reintegrated.
    h8=a(".02")/64
    exactlast=r9-h8/16
    assert abs(float(exactlast.mid())-last["radius"])<1e-12
    oldlast=arb(last["height_over_cut"]["2"][0]).union(arb(last["height_over_cut"]["2"][1]))
    assert not oldlast.contains(0)
    wratio=absolute(a("-2.938336171810089e-10"))
    high8=a(".00002")*(1-arb(8).sqrt()).exp()
    U=delta/loww
    V=delta*12*high8/(r9-delta)**2
    dm=4*delta/(r9-delta)
    assert U*V<(1-dm)**2
    local=(1+U*wratio)/((1-dm)**2-U*V)
    old9low=abs(oldlast).lower()/local.upper()
    ratio=1/(abs(fc).lower()*old9low)
    suffix=ratio*a("5585.053")
    report.update(old_last_saved_radius=B(exactlast),old_last_saved_height=B(oldlast),
                  old_ninth_height_absolute_lower=B(old9low),
                  complete_unchanged_suffix_jet_bound=B(suffix))
    print("PHYSICAL_RECIPROCAL_HEAD",json.dumps(report),flush=True)
    out.joinpath("physical-reciprocal-head-jets.json").write_text(json.dumps(report)+"\n")
if __name__=="__main__":main()

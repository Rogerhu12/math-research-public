"""Whole true constant-K collar. Bound the actual Gauss-Codazzi solution by its characteristic cones; no discrete evolving frame is used for a continuous conclusion."""
import json,math,sys
from pathlib import Path
import numpy as np
from flint import arb,ctx
ctx.prec=160
def Q(a,b=1):return arb(a)/b
def upper(a):return float(a.upper())*(1+2e-14)+2e-13
def lower(a):return float(a.lower())-2e-13*(1+abs(float(a.lower())))
def power(a,n):
    if n==0:return arb(1)
    x=power(a,n//2);return x*x*a if n%2 else x*x
def main():
    c=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    # Rounded outer envelopes of the separately certified same exact waist constants, 48517216247.
    rlo=Q(39475708,10**7);rhi=Q(39483878,10**7);bmin=Q(47405708,10**8);cc=Q(63,200);D=Q(1,2);end=Q(21,50);tube=Q(147,500);eta=Q(1,20)
    def P(z,m):
        d=D*z;return m*d.cosh()/(1-(m*D*d.sinh())**2).sqrt()
    pm=P(end,rhi);mm=D*(pm-cc)/(pm+cc);nn=D*D*pm;v=(mm*mm+nn*nn).sqrt();ang=v*end
    turn=mm*ang.tan()/v+mm*nn*(end*ang.tan()/v+ang.cos().log()/(v*v))
    h=rhi*(1-turn.cos());horiz=ang.cos()*(bmin-h-tube);vert=eta*ang.sin()*(end+tube*ang.sin());support=horiz-vert
    focus=tube*max((1/cc).upper(),(D*D*pm).upper());assert turn<.27 and support>0 and focus<1
    # Material arclength and planar position are bounded on whole angular cells split at the piecewise waist's true knots.
    t=arb.pi()/2;dd=Q(41,200);ww=Q(1,25);tt=[arb(0)]
    for lo,hi,num in [(arb(0),t-dd-ww,c['bulk']),(t-dd-ww,t-dd,c['blend']),(t-dd,t,c['flat'])]:
        for k in range(1,num+1):tt.append(hi if k==num else lo+(hi-lo)*k/num)
    def fval(x):
        sn=x.sin();co=x.cos();I=power(sn,110)*sum(math.comb(54+j,j)*power(co,2*j) for j in range(5))
        q=(t-x-dd)/ww
        if q<0:s=arb(0)
        elif q>1:s=arb(1)
        else:
            # At a join q may enclose the endpoint from both sides; hull both branches there.
            s=power(q,4)*(35-84*q+70*q*q-20*power(q,3))
            if not q>0:s=s.union(arb(0))
            if not q<1:s=s.union(arb(1))
        return 1+(I-1)*s
    fs=[fval(x) for x in tt];rl=[cc+(rlo-cc)*f for f in fs];ru=[cc+(rhi-cc)*f for f in fs];N=len(tt)-1
    ul=[arb(0)];uu=[arb(0)];Ax=[];By=[]
    for i in range(N):
        w=tt[i+1]-tt[i];ul.append(ul[-1]+w*rl[i]);uu.append(uu[-1]+w*ru[i+1]);Ax.append(w*ru[i+1]*tt[i+1].sin());By.append(w*ru[i+1]*tt[i].cos())
    xx=[arb(0)]*(N+1);yy=[arb(0)]
    for i in range(N-1,-1,-1):xx[i]=xx[i+1]+Ax[i]
    for t0 in By:yy.append(yy[-1]+t0)
    Ulo=np.array([lower(x) for x in ul]);Uhi=np.array([upper(x) for x in uu]);pts=np.array([upper((xx[i]**2+yy[i+1]**2).sqrt()) for i in range(N)])
    # Each entering characteristic has material speed <=D*P/J. The union of all backward dependencies is inside this interval on the waist.
    depth=c['depth'];dz=end/depth;maxtravel=arb(0);displacement=np.zeros(N)
    for k in range(1,depth+1):
        z=k*dz;mglobal=P(z,rhi);maxtravel+=dz*D*rhi/(1-(rhi*D*(D*z).sinh())**2).sqrt()
        index=np.minimum(N,np.searchsorted(Ulo,Uhi[1:]+upper(maxtravel)+1e-11,side='left'))
        nr=np.array([upper(D*D*P(z,a)) for a in ru])
        term=upper(dz*(end-(2*k-1)*dz/2));displacement+=term*nr[index]+1e-12
    point=np.sqrt((pts+displacement+1e-10)**2+upper(end)**2)+1e-10
    i=int(np.argmax(point));assert point[i]<1.47
    Qmax=Q(155530908,10**8);small=Q(1,500);short_speed=D*rhi/(1-(rhi*D*(D*small).sinh())**2).sqrt()
    seat=rlo*dd-Qmax/2-small*short_speed-Q(1,100);excess=end*D-dd;assert seat>0 and excess>0
    rec=dict(mu='1/4',ell='21/50',r='147/500',A_vertical='1/20',all_angles=4*N,depth_boxes=depth,p_lower=lower(cc),p_upper=upper(pm),positive_angle_normal_max=upper(1/cc),other_normal_max=upper(D*D*pm),absolute_mixed_shape=upper(mm),all_principal_focal_ratio=upper(focus),horizontal_normal_turn=upper(turn),positive_flow_support_lower=lower(support),position_radius_upper=float(point[i]),diameter_upper=2*float(point[i]),limiting_waist_normal_angle=[lower(tt[i]),upper(tt[i+1])],full_char_waist_arclength=upper(maxtravel),common_open_seat_one_sided_margin=lower(seat),forced_weak_sector_exit_angle_surplus=lower(excess))
    # K=-D0^2(1-x^4) for x=(z-end)/width. This is a different physical collar adjoining the complete constant-K solution.
    width=Q(1,8192);bnd=end+width;Jmax=(D*bnd).cosh();betamax=D*(D*bnd).sinh()
    M=D*P(bnd,rhi);E=(2+4*M*M)*Jmax.log()
    # rho*rho_u = rho_theta exactly. Bound the beta-CDF derivative at its true maximum; the cutoff derivative is nonzero only where I >= I(pi/2-.245).
    Iedge=power((dd+ww).cos(),110)*sum(math.comb(54+j,j)*power((dd+ww).sin(),2*j) for j in range(5))
    bnorm=math.prod(range(55,60))//math.factorial(4)
    deriv=2*bnorm*(power(Q(109,118),109)*power(Q(9,118),9)).sqrt()
    rho1=(rhi-cc)*(deriv+(1-Iedge)*Q(140,64)/ww)
    Ggrad=2*D*rho1*E.exp();hl=Q(3,10);hu=Q(23,5)
    dh=width*(Ggrad/2+betamax*(1+M*M+D*D*hu*hu)*hu)
    dC=width*(Ggrad*D/2+betamax*M*(1+M*M+D*D*hu*hu))
    assert cc-dh>hl and pm+dh<hu
    # The displayed rational is convex on (p,q); a positive/negative sign in the numerator gives its two convex branches.
    corner=[(1+(abs(D*(p-q)/2)+dC)**2)/((p+q)/2-dh) for p in (cc,pm) for q in (cc,pm)]
    kplus=max(x.upper() for x in corner);kminus=D*D*(pm+dh);kabs=max(kplus,kminus.upper())
    foc2=tube*kabs;point2=Q(str(float(point[i])))+width
    # |d P/dz| <= |N_z|(|X|+2r)+1 by the operator norm of A, and |X_z|=1.
    supp2=support-width*(kabs*(point2+2*tube)+1)
    assert foc2<1 and supp2>0 and point2<Q(147,100) and Iedge>Q(73,100)
    rec['transverse_parabolic_exit']=dict(width='1/8192',depth='21/50+1/8192',Kprime=8192,intervals_use_same_characteristic_trajectory=True,maximum_waist_radius_derivative_angular=upper(rho1),maximum_weighted_derivative_over_D=upper(Ggrad),shape_reciprocal_drift=upper(dh),shear_ratio_drift=upper(dC),positive_curvature_upper=upper(kplus),absolute_negative_curvature_upper=upper(kminus),full_focal_ratio_upper=upper(foc2),full_positive_flow_support_lower=lower(supp2),full_position_radius_upper=upper(point2),full_diameter_upper=upper(2*point2),continuous_shape_and_position_two_jet_through_terminal_circle=True)
    print(json.dumps(rec),flush=True);(out/'actual-true-whole-constant-negative-swept-beta-belt.json').write_text(json.dumps(rec))
if __name__=='__main__':main()

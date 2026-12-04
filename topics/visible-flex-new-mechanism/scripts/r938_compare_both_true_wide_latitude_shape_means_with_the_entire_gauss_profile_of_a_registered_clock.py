"""Transport necessary bounds for the angular shape mean on a wide rotational reference, from both hard ends."""
from fractions import Fraction as Q
from flint import arb
import r938_compare_every_shift_of_the_two_registered_wide_rims_with_a_globally_calibrated_new_radial_lapse as phase
a=phase.a

def box(l,h):
    return l.lower().union(h.upper())

def meet(v,w):
    l=max(v.lower(),w.lower());h=min(v.upper(),w.upper())
    return None if l>h else box(l,h)

def cap_mean(cap,t,count):
    S,H,cut,h,axis,L=cap;S,h,cut,L=map(a,(S,h,cut,L))
    th=cut+(1-a(float(t)))*L/S;s,c=th.sin(),th.cos();p=S*s
    total=arb(0)
    # In (w,y), N_w.X_w=Sh b d and N_y.X_y=Sh/(b d), with no mixed coefficient.
    for j in range(count):
        u=arb.pi()*j/(2*count);v=arb.pi()*(j+1)/(2*count)
        y2=s*s*u.sin().union(v.sin())**2
        b=(1-y2).sqrt();d=(1-h*h*y2).sqrt()
        total+=d*c*c*y2/(h*h*b**3)+(s*s-y2)/(b*d)
    return -S*h*total/(p*count)

def data(profile,state,cap,rise,gamma,depth):
    tab=phase.cells(profile,state,depth,rise);rows=[];t=Q(float(profile.x[0]))
    knots=list(map(lambda x:Q(float(x)),profile.x))
    widths=[(r-l)/2**depth for l,r in zip(knots,knots[1:]) for _ in range(2**depth)]
    for (d,al,p,pt,cur,b,bp),dt in zip(tab,widths):
        rho=1+a(gamma)*b;mu=(al*pt*a(gamma)*bp-cur*rho)/rho**3
        rows.append((dt,p,pt,mu,mu/p));t+=dt
    if t!=knots[-1]:raise ValueError('Incomplete radial interval')
    return rows

def transport(profile,state,cap,rise,gamma,depth,passes):
    rows=data(profile,state,cap,rise,gamma,depth);n=len(rows);B=(arb(10)/(2*a(float(cap[1])))).upper()
    left_P=profile.bounds[0][1][0];left=box(-1-B*abs(left_P-1),-1+B*abs(left_P-1))
    right=cap_mean(cap,profile.x[-1],512)
    # The true native waist has total signed curvature −2π. The protected shoulder has nonnegative P_s.
    tv=[arb(0)];t=Q(float(profile.x[0]));times=[t]
    for h,p,pt,mu,K in rows:
        tv.append(tv[-1]+a(h)*abs(pt).upper());t+=h;times.append(t)
    tail=[arb(0)]*(n+1)
    for i in range(n-1,-1,-1):tail[i]=tail[i+1]+a(rows[i][0])*abs(rows[i][2]).upper()
    largest=None
    for i,(_,p,pt,mu,K) in enumerate(rows):
        upper=min(abs(left).upper()+B*tv[i+1],abs(right).upper()+B*tail[i])
        deficit=mu.lower()-B*upper.upper()
        if largest is None or deficit.lower()>largest[0]:
            largest=(deficit.lower(),dict(index=i,time=[str(times[i]),str(times[i+1])],mu=str(mu),K=str(K),
                       abs_mean_upper=str(upper.upper()),mu_minus_B_abs_mean=str(deficit.lower())))
    result=dict(left=str(left),right=str(right),curvature_cap=str(B),total_TV_upper=str(tv[-1].upper()),
                comparison=largest[1],radial_cells=n,passes=[],strict=False)
    if largest[0]>0:result.update(strict=True,reason='positive latitude forces a greater angular shape mean than both hard ends permit');return result
    far=max(p.upper() for _,p,_,_,_ in rows)*B
    z=[box(-far,far) for _ in range(n+1)];z[0]=left;z[-1]=right
    for it in range(passes):
        before=[(w.lower(),w.upper()) for w in z]
        for rev in (False,True):
            for i in (range(n-1,-1,-1) if rev else range(n)):
                dt,p,pt,mu,K=rows[i];dt=a(dt);dist=(B*dt*abs(pt)).upper()
                both=meet(z[i]+box(-dist,dist),z[i+1]+box(-dist,dist))
                if both is not None:
                    ell=both/p
                    A=(B+K.upper()/B).upper();D=(B-K.lower()/B).upper()
                    nr=meet(box(-B,B),box(-A,A)-ell) if A>=0 and D>=0 else None
                    if nr is not None:nr=meet(nr,ell+box(-D,D))
                    if nr is not None and K>0 and ell<0:nr=meet(nr,box(-B,(K.lower()/ell.lower()).upper()))
                    if nr is not None and K>0 and ell>0:nr=meet(nr,box((K.lower()/ell.upper()).lower(),B))
                    if nr is not None:
                        inc=dt*pt*nr;j=i if rev else i+1
                        poss=z[i+1]-inc if rev else z[i]+inc
                        both=meet(z[j],poss)
                        if both is not None:z[j]=both;continue
                result.update(strict=True,reason='the two-ended Codazzi interval or its local shape hull is empty',
                         failure=dict(pass_number=it,direction='backward' if rev else 'forward',index=i,time=[str(times[i]),str(times[i+1])],
                                      P=str(p),K=str(K),before=str(z[i]),after=str(z[i+1])))
                return result
        contraction=max(float(abs(w.lower()-u).upper()+abs(w.upper()-v).upper()) for w,(u,v) in zip(z,before))
        result['passes'].append(contraction)
        if contraction<1e-12:break
    result['middle_box']=str(z[n//2]);return result

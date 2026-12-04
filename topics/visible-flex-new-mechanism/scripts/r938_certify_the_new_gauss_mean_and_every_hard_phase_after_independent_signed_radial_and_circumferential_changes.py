"""Enclose every radial curvature, both mean fluxes and all hard shifts after two signed compact clock changes."""
from fractions import Fraction as Q
from flint import arb
import r938_compare_both_true_wide_latitude_shape_means_with_the_entire_gauss_profile_of_a_registered_clock as mean
a=mean.a
box=mean.box
cap_mean=mean.cap_mean
meet=mean.meet

class RationalScale:
    def __init__(self,knots,controls,positive=True):
        self.kn=list(map(lambda x:Q(float(x)),[0]*4+list(knots)+[1]*4))
        self.rows=[[Q(0)]*4+list(map(lambda x:Q(float(x)),controls))+[Q(0)]*4]
        if positive and min(self.rows[0])<0:raise ArithmeticError('the new radial metric would shrink')
        if len(self.rows[0])+4!=len(self.kn):raise ValueError('spline dimensions disagree')
        self.ks=[self.kn]
        for p in (3,2):
            k=self.ks[-1];v=self.rows[-1]
            self.rows.append([p*(y-x)/(k[i+p+1]-k[i+1]) for i,(x,y) in enumerate(zip(v,v[1:]))])
            self.ks.append(k[1:-1])
    def value(self,x,d):
        k=self.ks[d];v=self.rows[d];p=3-d
        if x==1:return v[-1]
        i=next(j for j in range(p,len(v)) if k[j]<=x<k[j+1])
        b=v[i-p:i+1].copy()
        for r in range(1,p+1):
            for j in range(p,r-1,-1):
                l=k[i-p+j];h=k[i+1+j-r];t=(x-l)/(h-l)
                b[j]=(1-t)*b[j-1]+t*b[j]
        return b[p]
    def interval(self,left,right):
        xx=[left]+[x for x in self.kn[4:-4] if left<x<right]+[right]
        vals=[[],[],[]]
        for l,h in zip(xx,xx[1:]):
            v=[self.value(l,k) for k in range(3)];w=[self.value(h,k) for k in range(3)]
            t=h-l
            vals[0].extend((v[0],v[0]+t*v[1]/3,w[0]-t*w[1]/3,w[0]))
            vals[1].extend((v[1],v[1]+t*v[2]/2,w[1]))
            vals[2].extend((v[2],w[2]))
        return [a(min(z)).union(a(max(z))) for z in vals]
def alpha_derivatives(profile,state,depth):
    phase=mean.phase;gate=phase.gate
    xx=list(map(lambda x:Q(float(x)),profile.x));node=[a(float(x)) for x in state[0]]
    for side,j in ((0,0),(1,-3)):
        for b in range(3):node[j+b]=node[j+b].union(profile.bounds[side][0][b])
    out=[]
    def run(v,d):
        if d:
            l,h=gate.split(v);run(l,d-1);run(h,d-1)
        else:out.append(min(k.lower() for k in v).union(max(k.upper() for k in v)))
    for i,(l,h) in enumerate(zip(xx,xx[1:])):
        ds=a(h-l);al=gate.base.six(node[3*i:3*i+3],node[3*i+3:3*i+6],ds)
        run([5*(y-x)/ds for x,y in zip(al,al[1:])],depth)
    return out
def certificate(profile,state,cap,knots,coef,nu,depth,raw,den,M,slopes,lower_by_phase):
    scale=RationalScale(knots,coef,False);lapse=RationalScale(knots,nu,False)
    cells=mean.phase.cells(profile,state,depth,Q(1,5));ad=alpha_derivatives(profile,state,depth)
    xx=list(map(lambda x:Q(float(x)),profile.x))
    widths=[(h-l)/2**depth for l,h in zip(xx,xx[1:]) for _ in range(2**depth)]
    t=xx[0];rows=[];table=[];length=arb(0);Kmax=arb(0)
    for dt,(_,al,p,pt,cur,_,_),at in zip(widths,cells,ad):
        w,wt,wtt=scale.interval(t,t+dt);v,vt,_=lapse.interval(t,t+dt);t+=dt;e=w.exp();eta=(w+v).exp()
        pn=e*p;ptn=e*(pt+p*wt);mu=(-cur-al*p*wtt-(al*pt+at*p/2)*wt+al*vt*(pt+p*wt))*(-w-2*v).exp()
        K=mu/pn;Kmax=max(Kmax,abs(K).upper());length+=a(dt)*eta/al.sqrt()
        rows.append((dt,pn,ptn,mu,K));table.append((a(dt),al/(eta*eta),pn,ptn,-mu,arb(0),arb(0)))
    if t!=xx[-1]:raise ArithmeticError('incomplete conformal radial certificate')
    result=transport_rows(profile,cap,rows,5)
    phase,gap,offset=lower_by_phase(table,profile.bounds[1][1][0],M,raw,den,slopes)
    return dict(gauss_max=str(Kmax),gauss_pass=bool(Kmax<a(Q(1042,100))),length=str(length),signed_mean=result,
        phase_pass=phase,phase_margin=gap,limiting_offset=offset)

def transport_rows(profile,cap,rows,passes):
    n=len(rows);B=(arb(10)/(2*a(float(cap[1])))).upper()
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

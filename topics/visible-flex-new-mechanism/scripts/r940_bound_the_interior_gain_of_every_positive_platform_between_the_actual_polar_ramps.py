"""Directed outer ramp data and an integral upper bound uniform in every admissible platform."""
import json
import sys
from pathlib import Path
from fractions import Fraction
from flint import arb,ctx

def a(x):
    q=Fraction(str(x))
    return arb(q.numerator)/q.denominator

def hull(x):
    return (-x).union(x)

def au(x):
    return arb(abs(x).upper())

def bounds(x):
    return [str(x.lower()),str(x.upper())]

def wnu(v):
    return v/(1-v*v).sqrt()

def step(i,n):
    if i==0:return arb(0)
    if i==n:return arb(1)
    t=arb(i)/n
    return 1/(1+(1/t-1/(1-t)).exp())

def high_order_straight(f,v,m,straight,c,k,d,panels,end=None):
    """Taylor enclosure of W f''-k*r*f'+m*k*f=0 on the affine falling ramp."""
    largest=arb(0)
    power=34
    h=(c-straight)/panels
    for step_id in range(panels):
        r1=c-step_id*h
        nu=k*((a('.998') if end is None else end)-r1-d/2)
        # Centered Taylor variable x=(r-r1)/h; physical value is x=-1.
        y=-k*h
        den0=nu*(1-nu*nu)
        dn=[den0,y*(1-3*nu*nu),-3*nu*y*y,-y**3]
        W=[r1*dn[0]]+[r1*dn[i]+h*dn[i-1] for i in (1,2,3)]+[h*dn[-1]]
        rd=8*h
        low=(nu-k*rd)*(1-nu-k*rd)*(1+nu-k*rd)
        assert low>0 and r1>rd
        ak=k/low
        # Complex first-order system for [F,h*f']; induced infinity norm.
        L=arb(arb(1).union(h*ak+h*h*ak*m/(r1-rd)).upper())
        C=(8*L).exp()*arb(au(f).union(h*au(v)).upper())
        cf=[f,h*v]
        for n in range(power-1):
            val=k*h*(r1*(n+1)*cf[n+1]+h*(n-m)*cf[n])
            for j in range(1,min(n,4)+1):
                val-=W[j]*(n-j+2)*(n-j+1)*cf[n-j+2]
            cf.append(val/(W[0]*(n+2)*(n+1)))
        e0=C*(arb(1)/8)**(power+1)*8/7
        e1=e0/h*(power+1+arb(1)/7)
        # Sum the tight endpoint and a second absolute bound valid in each cell.
        fs=sum(((-1)**i)*w for i,w in enumerate(cf))+hull(au(e0))
        vs=sum(i*((-1)**(i-1))*cf[i] for i in range(1,len(cf)))/h+hull(au(e1))
        fmax=sum(au(x) for x in cf)+au(e0)
        vmax=sum(i*au(cf[i]) for i in range(1,len(cf)))/h+au(e1)
        maxw=wnu(nu+k*h)
        hmax=maxw*(r1*vmax+m*fmax)/(m-1)
        wc=(fmax*fmax+hmax*hmax).sqrt()
        largest=arb(wc.union(largest).upper())
        f,v=fs,vs
    return f,v,largest

def envelope(l,u,h,P,kap,least,count=4096):
    iw=h/l;ir=arb(0);ir_weighted=arb(0);dr=(u-l)/count
    for i in range(count):
        x=l+i*dr;y=x+dr
        # Integral inequalities use a single lower bound on the whole cell.
        dist=min(y-l,u-x,key=lambda v:float(v.upper()))
        v=max(least,P-kap*dist,key=lambda v:float(v.lower()))
        low=arb(wnu(v).lower())
        iw-=dr*(1/l-1/x)*low
        ir+=dr/(x*low)
        ir_weighted+=dr*u/(x*x*low)
    return iw,ir,ir_weighted

def closure_report():
    rho=a('.4');k=a('2.4');l=a('.02')+a('.995')/k+a('.00101');s=a('.0211')
    t=k*(l-s);drop=(1-(1-t*t).sqrt())/k
    result=[]
    def norm(x,y):return (x*x+y*y).sqrt()
    for RR,HH,uu,minimum,gate in [('1.18','2.95','.998','.85','3.99602'),
                                    ('1.14','2.95','.998','.85','3.98112'),
                                    ('1.49','2.55','1.298','.45','3.78202'),
                                    ('1.49','2.78','1.298','.45','3.97544')]:
        R,H=list(map(a,(RR,HH)));u=a(uu)-a('.995')/k-a('.00101');w=wnu(a(minimum))
        distances=[rho+1/k+norm(R+a('.001')+s,H+a('.41')-1/k),
            rho+norm(R+a('.001')+l,H+a('.41')-drop),
            rho+norm(R+a('.001')+u,H+a('.41')-drop-w*(u-l)),
            rho+norm(2*R+a('.001'),a('.91')),
            norm(2*u,H),norm(R+u,H),norm(2*R,a('.50')),
            2*rho+norm(2*(R+a('.001')),a('.01'))]
        assert all(d<a(gate) for d in distances)
        result.append(dict(R=RR,H=HH,D_upper=gate,all_upper=[str(d.upper()) for d in distances]))
    assert rho+norm(a('1.18'),a('3.15')+rho)>a('4.14')
    return result

def main():
    cp,out=map(Path,sys.argv[1:]);cfg=json.loads(cp.read_text());out.mkdir(exist_ok=True)
    ctx.prec=cfg['bits']
    geometry=closure_report()
    print('CLOSED_HEIGHT_CLASSES_FROM_THE_ACTUAL_POLAR_RAMP',json.dumps(geometry),flush=True)
    c=a('.985');P=a('.995');k=a('2.4');d=a('.001')
    l=a('.02')+P/k+d+a('.00001');u=a('.998')-P/k-d-a('.00001')
    peak=u+a('.00001');straight=peak+d
    pieces=[(u,peak,P,P)]
    N=512
    primitive=[arb(0)]
    for i in range(N):
        primitive.append(primitive[-1]+step(i,N).union(step(i+1,N))/N)
    for i in range(N):
        pieces.append((peak+d*i/N,peak+d*(i+1)/N,P-k*d*primitive[i],P-k*d*primitive[i+1]))
    lr=(u/l).log()
    outside=(1+(1-a('.03')**2).sqrt()-2*(1-P*P).sqrt())/k
    h=a(cfg['whole_height_upper'])-outside
    report={'closed_height_classes':geometry,'l':bounds(l),'u':bounds(u),'outside_height_lower':str(outside.lower()),
            'positive_platform_height_upper':str(h.upper()),'classes':{}}
    cap=a('2.488')
    price={floor: envelope(l,u,h,P,cap,a(floor)) for floor in cfg['norms']}
    sums={floor:arb(0) for floor in price}
    for j in (2,3):
        m=j*j;lam=m*(m-1);wcut=wnu(a('.03'))
        lo,hi=[a(z) for z in cfg['true_cut'][str(j)]]
        f,v,largest=high_order_straight(arb(1),lo.union(hi)/c,m,straight,c,k,d,cfg['outer_panels'])
        g=wnu(k*(a('.998')-straight-d/2))*(v-m*f/straight);Q=arb(1)
        for r0,r1,v0,v1 in reversed(pieces):
            w=wnu(v0.union(v1));wm=w.mid();dr=r1-r0
            d0=dr*m/r0;U=dr*Q/w.lower();V=dr*lam*w.upper()/(Q*r0**2)
            e=1/((1-d0)**2-U*V)
            assert d0<1 and U*V<(1-d0)**2
            ju=dr*au(Q/w-Q/wm);jv=dr*au(lam*(w-wm)/(Q*r0**2))
            diag=au(e**2*(U*jv+V*ju))
            B00=1-m*dr/r1+hull(diag);B11=1+m*dr/r0+hull(diag)
            B01=-dr*Q/wm+hull(au(e**2*(ju+U**2*jv)))
            B10=lam*dr*wm/(Q*r0*r1)+hull(au(e**2*(jv+V**2*ju)))
            fp=e*(au(f)+U*au(g));gp=e*(au(g)+V*au(f))
            current=(fp**2+(r1*gp/(m-1))**2).sqrt()
            largest=arb(current.union(largest).upper())
            f,g=B00*f+B01*g,B10*f+B11*g
        A=-u*g/(m-1)
        report[str(j)]={'f_at_right':bounds(f),'signed_horizontal_at_right':bounds(A),
                        'fixed_ramp_field_upper':str(largest.upper())}
        for floor,(iw0,ir0,ir1) in price.items():
            tau,eta=map(a,cfg['norms'][floor][str(j)])
            gap=(1-eta*eta).sqrt()
            assert 2*arb(lam).sqrt()>(2*m-1)*eta
            y0=(2*arb(lam).sqrt()-(2*m-1)*eta)/gap
            if j==2:
                iw,ir=iw0,ir0
                delta=1-1/((1+y0*y0).sqrt()+y0)
                assert y0>1
                exponent=(tau*m*iw+(m-1)*ir/tau-(2*m-1)*eta*lr)/(2*gap)-delta*lr/2
                ts=tau
            else:
                # For the scale tau(r)=tau*r/u, Tr M=2 and det M=m.
                # The discriminant of M is 4-4m<0 and the skew term is positive.
                iw,ir=h/u,ir1
                y0=(2*arb(lam).sqrt()-(2*m-2)*eta)/gap
                assert y0>2
                exponent=(tau*m*iw+(m-1)*ir/tau-(2*m-2)*eta*lr)/(2*gap)-lr
                ts=tau*l/u
            pmin=2*ts*ts*gap*gap/(1+ts*ts+((1-ts*ts)**2+4*eta**2*ts**2).sqrt())
            n2=f*f-2*eta*tau*f*A+tau*tau*A*A
            val=(n2/pmin).sqrt()*exponent.exp()
            upper=arb(val.union(largest).union([a('1.244'),a('1.698')][j-2]).upper())
            sums[floor]+=upper**2
            report['classes'].setdefault(floor,{})[str(j)]={'iw':str(iw.upper()),'ir':str(ir.upper()),
                'variable_gain':str(val.upper()),'whole_gain':str(upper.upper())}
    for floor,z in sums.items():
        report['classes'][floor]['combined']=str(z.sqrt().upper())
    print('ACTUAL_FIXED_PLATFORM_GAIN_FOR_ARBITRARY_PHYSICAL_CONTROL',json.dumps(report),flush=True)
    assert sums['.95'].sqrt()<a('75') and sums['.85'].sqrt()<a('175') and sums['0'].sqrt()<a('180.4499')
    (out/'whole-platform-linear-gain.json').write_text(json.dumps(report,indent=2)+'\n')

if __name__=='__main__':main()

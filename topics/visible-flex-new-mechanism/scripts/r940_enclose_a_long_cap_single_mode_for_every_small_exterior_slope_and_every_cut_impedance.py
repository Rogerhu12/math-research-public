"""Uniform single-mode comparison with independent physical height and horizontal cut data."""
import json
import sys
from pathlib import Path
from flint import arb,ctx
from r940_bound_the_interior_gain_of_every_positive_platform_between_the_actual_polar_ramps import a,au,hull,wnu,step,bounds,high_order_straight,envelope
def main():
    conf,out=map(Path,sys.argv[1:]);cfg=json.loads(conf.read_text());out.mkdir(exist_ok=True)
    ctx.prec=192
    c=a('1.285');P=a('.995');k=a('2.4');d=a('.001')
    l=a('.02')+P/k+d+a('.00001');u=a('1.298')-P/k-d-a('.00001')
    peak=u+a('.00001');straight=peak+d
    pieces=[(u,peak,P,P)]
    N=512
    primitive=[arb(0)]
    for i in range(N):
        primitive.append(primitive[-1]+step(i,N).union(step(i+1,N))/N)
    for i in range(N):
        pieces.append((peak+d*i/N,peak+d*(i+1)/N,P-k*d*primitive[i],P-k*d*primitive[i+1]))
    m=4;lam=12;j=2;R=a('1.49');tailstart=a('1.386');wcut=wnu(a('.03'))
    lr=(u/l).log();h=a('2.78')-(1+(1-a('.03')**2).sqrt()-2*(1-P*P).sqrt())/k
    iw,ir,ir1=envelope(l,u,h,P,a('2.49'),arb(0),8192)
    tau=a('.58');eta=a('.31');gap=(1-eta**2).sqrt()
    assert (2*arb(lam).sqrt()-(2*m-2)*eta)/gap>2
    exponent=(m*tau*h/u+(m-1)*ir1/tau-(2*m-2)*eta*lr)/(2*gap)-lr
    ts=tau*l/u;ev=2*ts**2*gap**2/(1+ts**2+((1-ts**2)**2+4*eta**2*ts**2).sqrt())
    columns=[]
    for f0,A0 in [(arb(1),arb(0)),(arb(0),arb(1))]:
        v=(m*f0-(m-1)*A0/wcut)/c
        f,v,largest=high_order_straight(f0,v,m,straight,c,k,d,4096,a('1.298'))
        g=wnu(k*(a('1.298')-straight-d/2))*(v-m*f/straight);Q=arb(1)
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
        n2=f*f-2*eta*tau*f*A+tau**2*A**2
        upper=arb(((n2/ev).sqrt()*exponent.exp()).union(largest).upper())
        columns.append(upper)
    I=arb(0)
    for x,y,w in [(c,tailstart,a('.031')),(tailstart,R,a('.0031'))]:
        for i in range(2048):
            rr=x+(y-x)*(i+1)/2048
            I+=(y-x)/2048*w*w*((rr-c)*(rr+c)).sqrt()/rr
    C=(1+a('1e-6'))/(1-a('1e-6'));d=((R-c)*(R+c)).sqrt()
    b2=(C-1)*d*d+C*d*I;B=b2.sqrt();Bt=b2/(2*d)
    cap=columns[0]*B+columns[1]*j*Bt
    report=dict(enclosed_columns=[str(z.upper()) for z in columns],Iupper=str(I.upper()),
        Bupper=str(B.upper()),Btupper=str(Bt.upper()),upper_motion_without_any_matching_line=str((2*cap).upper()),
        residual_debt=str((a('1.1175')-2*cap).lower()))
    print('UNIFORM_ALL_IMPEDANCES_SINGLE_MODE_CEILING',json.dumps(report),flush=True)
    assert 2*cap<a('.84')
    (out/'whole-polar-cap-two-column-ceiling.json').write_text(json.dumps(report)+'\n')
if __name__=='__main__':main()

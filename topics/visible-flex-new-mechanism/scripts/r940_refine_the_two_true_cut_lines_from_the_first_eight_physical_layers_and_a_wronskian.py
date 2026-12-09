"""Sharp Dirichlet transfers on two short prefixes of the previously certified filter."""
import json
import sys
from fractions import Fraction
from pathlib import Path
from flint import arb, arb_series, ctx

def A(x):
    s=Fraction(str(x))
    return arb(s.numerator)/s.denominator

def symmetric(x):
    return (-x).union(x)

ZERO=arb(0)
ONE=arb(1)

def ident():
    return (ONE,ZERO,ZERO,ONE)

def product(x,y):
    a,b,c,d=x;e,f,g,h=y
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h

def arabs(x):
    return arb(abs(x).upper())

def check(x,label):
    if not x:
        raise ArithmeticError(label)

def grid(base):
    # Shared exact dyadic endpoints. No cell meets both halves of the logistic.
    knots=set(Fraction(i,base) for i in range(base+1))
    for k in range(2,8):
        for i in range(1,16):
            z=Fraction(16+i,16*(2**k));knots.update((z,1-z))
    return sorted(knots)

def series(t,delta):
    return arb_series([t,delta])

def step(t,left):
    if not left:
        return 1-step(1-t,True)
    y=(-1/t+1/(1-t)).exp()
    return y/(1+y)

def flatten_derivative(t,left):
    S=step(t,left)
    v=A(".03")-A(".0024")*t
    z=1-v*v
    return -A(".0024")*(1-S)/(z*z.sqrt())

def summed(a,N):
    return sum((a[k] for k in range(N)),ZERO)

def flatten_nodes(knots,N):
    w0=A(".03")/(1-A(".03")**2).sqrt()
    ws=[w0]
    for a,b in zip(knots[:-1],knots[1:]):
        d=A(b-a)
        if a==0:
            v=A(".03")-A(".0024")*A(b)
            val=v/(1-v*v).sqrt()-w0+symmetric(A("1e-54"))
        elif b==1:
            val=symmetric(A("1e-54"))
        else:
            t0=series(A(a),d)
            tI=series(A(a).union(A(b)),d)
            f=flatten_derivative(t0,b<=Fraction(1,2))
            ff=flatten_derivative(tI,b<=Fraction(1,2))
            val=d*(sum((f[k]/(k+1) for k in range(N)),ZERO)+ff[N]/(N+1))
        ws.append(ws[-1]+val)
    return ws

def matrix_series(c1,c2,c3,N):
    # F'= [a b; c -a] F; coefficients evaluated about one physical point.
    cols=[ident()]
    aa=[c1[k] for k in range(N)];bb=[c2[k] for k in range(N)];cc=[c3[k] for k in range(N)]
    for k in range(N):
        p=q=s=t=ZERO
        for n in range(k+1):
            z0,z1,z2,z3=cols[k-n]
            p+=aa[n]*z0+bb[n]*z2
            q+=aa[n]*z1+bb[n]*z3
            s+=cc[n]*z0-aa[n]*z2
            t+=cc[n]*z1-aa[n]*z3
        cols.append((p/(k+1),q/(k+1),s/(k+1),t/(k+1)))
    return cols

def coeffs_matrices(leg,tcent,dt,w0,j,Q,left,proxy,N):
    r0,length,wL,wR,kind=leg
    m=j*j
    t=series(tcent,dt)
    physical_r=r0+length*t
    if kind=='flatten':
        if proxy=='first':
            nu=A(".03")-A(".0024")*t
            w=nu/(1-nu*nu).sqrt()
        elif proxy=='last':
            w=arb_series([wR])
        else:
            deriv=flatten_derivative(t,left)
            w=arb_series([w0]+[dt*deriv[k]/(k+1) for k in range(N)])
    elif proxy:
        w=arb_series([wL if proxy=='first' else wR])
    elif kind=="reciprocal":
        u0=1/wL;u1=1/wR
        inv=u0+(u1-u0)*step(t,True) if left else u1+(u0-u1)*step(1-t,True)
        w=1/inv
    else:
        w=wL*((wR/wL).log()*step(t,left)).exp()
    d=length*dt
    return matrix_series(d*m/physical_r,d*Q/w,-d*m*(m-1)*w/(Q*physical_r**2),N)

def constant_matrix(r0,l,w,j,Q):
    m=j*j
    return (1-m*l/(r0+l),-l*Q/w,m*(m-1)*l*w/(Q*r0*(r0+l)),1+m*l/r0)

def one_leg(leg,j,Q,knots,flat,N,sections=None):
    r0,length,wL,wR,kind=leg
    if kind=='constant':
        if sections is not None:
            for k in range(8):
                start=A(Fraction(k,8))
                sections[k]=constant_matrix(r0+length*start,length*(1-start),wL,j,Q)
        return constant_matrix(r0,length,wL,j,Q)
    M=ident()
    m=j*j
    for i in reversed(range(len(knots)-1)):
        a,b=knots[i:i+2]
        t0=A(b);dt=-A(b-a);tI=A(a).union(t0);left=b<=Fraction(1,2)
        proxy='first' if a==0 else 'last' if b==1 else ''
        if kind=='flatten':
            wp=flat[i+1];wI=flat[i].union(wp)
        else:
            wp=wI=ZERO
        # Independent positive bounds on either the proxy or the true flow.
        if kind=='flatten':
            low=A(".027");high=A(".031")
        elif proxy:
            c=wL if proxy=='first' else wR
            low=c*(1-A("1e-50"));high=c*(1+A("1e-50"))
        else:
            S=step(series(tI,0),left)[0]
            if kind=="reciprocal":
                sa=step(series(A(a),0),left)[0];sb=step(series(A(b),0),left)[0]
                wa=1/((1-sa)/wL+sa/wR);wb=1/((1-sb)/wL+sb/wR)
                box=wa.union(wb)
            else:
                box=wL*((wR/wL).log()*S).exp()
            low=arb(box.lower());high=arb(box.upper())
        d=abs(length*dt);rmin=r0+length*A(a)
        D=d*m/rmin;U=d*Q/low;V=d*m*(m-1)*high/(Q*rmin**2)
        check(D<1 and U*V<1,'exponential comparison')
        e=1/((1-D)*(1-U*V))
        bound=(e,e*U,e*V,e)
        if proxy and kind in ('blend','reciprocal'):
            Mloc=constant_matrix(rmin,d,wL if proxy=='first' else wR,j,Q)
        elif proxy=='last':
            Mloc=constant_matrix(rmin,d,wR,j,Q)
        else:
            coeff=coeffs_matrices(leg,t0,dt,wp,j,Q,left,proxy,N)
            top=coeffs_matrices(leg,tI,dt,wI,j,Q,left,proxy,N)[N]
            rem=product(tuple(arabs(x) for x in top),bound)
            Mloc=tuple(sum((c[k] for c in coeff[:N]),ZERO)+symmetric(rem[k]) for k in range(4))
        if proxy:
            # Actual/profile relative slope difference is below 1e-50 here.
            # Comparison is componentwise; w_L and w_R are always positive.
            err=product(product(bound,(ZERO,U*A("2e-50"),V*A("2e-50"),ZERO)),bound)
            Mloc=tuple(v+symmetric(e) for v,e in zip(Mloc,err))
        M=product(Mloc,M)
        if sections is not None and (8*a).denominator==1:
            sections[int(8*a)]=M
    return M

def interval_str(x):
    return [str(x.lower()),str(x.upper())]

def price(stages,lo,hi,j,knots,flat,N):
    # Map a physical endpoint Dirichlet column (height 0, flux 1) backwards.
    f=ZERO;g=ONE
    data=[]
    for i in reversed(range(lo,hi+1)):
        legs,Q=stages[i]
        M=ident()
        for leg in reversed(legs):
            M=product(one_leg(leg,j,Q,knots,flat,N),M)
        data.append((M,Q))
    for M,Q in data:
        b=g/Q
        f,g=M[0]*f+M[1]*b,Q*(M[2]*f+M[3]*b)
    return f,g,data

def change_ratio(data,physical):
    f=ONE;g=physical
    for M,Q in data:
        b=g/Q
        f,g=M[0]*f+M[1]*b,Q*(M[2]*f+M[3]*b)
    return f,g

def main():
    cfg,out=map(Path,sys.argv[1:3]);cfg=json.loads(cfg.read_text());out.mkdir(exist_ok=True)
    ctx.prec=cfg['bits'];N=cfg['order'];ctx.cap=N+2
    knots=grid(cfg.get("base_panels",128));flat=flatten_nodes(knots,N)
    report={}
    for j in ([int(sys.argv[3])] if len(sys.argv)>3 else [2,3]):
        m=j*j;lm=m*(m-1)
        c=A(cfg.get("cut_radius",".985"));entry=A(cfg.get("entry_width",".08"));r=c+A(".001")+entry;wc=flat[0];rows=[]
        for n in range(1,cfg['last_layer']+2):
            h=A(cfg.get("first_h",".09"))/n**2;H=A(cfg.get("high_scale",".0001"))*(1-arb(n).sqrt()).exp()
            L=H*(h/r)**2;rows.append((r,h,H,L));r+=3*h
        stages=[([(c,A(".001"),wc,flat[-1],'flatten')],flat[-1]),
                ([(c+A(".001"),entry,flat[-1],rows[0][3],'blend')],(flat[-1]*rows[0][3]).sqrt())]
        for n in range(cfg['last_layer']):
            r,h,H,L=rows[n];LL=rows[n+1][3]
            kind='reciprocal' if n<cfg.get('reciprocal_layers',0) else 'blend'
            legs=[(r,h,L,L,'constant'),(r+h,h/2,L,H,kind),
                  (r+3*h/2,h,H,H,'constant'),(r+5*h/2,h/2,H,LL,kind)]
            stages.append((legs,arb(lm).sqrt()*H*h/r**2))
        if 'proved_ninth_flux_intervals' in cfg:
            z=cfg['proved_ninth_flux_intervals'][str(j)]
            p=A(z[0]).union(A(z[1]))
            for i in reversed(range(len(stages))):
                legs,Q=stages[i]
                M=ident()
                for leg in reversed(legs):
                    M=product(one_leg(leg,j,Q,knots,flat,N),M)
                x=p/Q
                mid=x.mid()
                distance=arabs(x-mid)
                den=M[0]+M[1]*x
                check(abs(den).lower()>0,'nonzero height on projective head')
                ratio=(M[2]+M[3]*mid)/(M[0]+M[1]*mid)
                p=Q*(ratio+symmetric(distance/abs(den).lower()**2))
            cut=m+c/wc*p
            result=dict(cut=interval_str(cut),cut_width=interval_str(arb(cut.upper())-arb(cut.lower())),
                reused_real_ninth_physical_flux_over_height=z,finite_layers_reintegrated=8)
            print("REFINED_EIGHT_TRUE_PHYSICAL_LAYERS",j,json.dumps(result),flush=True)
            check(arb(cut.upper())-arb(cut.lower())<A('1e-10'),'target cut width')
            report[str(j)]=result
            continue
        B12,B22,head=price(stages,0,9,j,knots,flat,N)
        hcheck=A("1.243" if j==2 else "1.697")
        early=m+c/wc*(B22/B12+symmetric(hcheck/abs(B12)))
        print("EARLY_TRUE_CUT",j,interval_str(early),flush=True)
        C12,C22,_=price(stages,10,len(stages)-1,j,knots,flat,N)
        # Physical matrices B and C respectively start at the entrance to layer 9
        # and the entrance to layer 25; rows[8] is exactly the former circle.
        height_bound=A('1.243' if j==2 else '1.697')
        cut=m+c/wc*(B22/B12+symmetric(height_bound/abs(B12)))
        p9=C22/C12
        T,_=change_ratio(head,p9)
        amp=(1+symmetric(abs(B12/C12)*height_bound))/T
        lower=abs(amp).lower()
        check(lower>0,'positive height lower bound at layer nine')
        original= p9+symmetric(height_bound/(abs(C12)*lower))
        where=rows[8]
        line=m+where[0]/where[3]*original
        width=lambda z:arb(z.upper())-arb(z.lower())
        result=dict(cut=interval_str(cut),cut_width=interval_str(width(cut)),
            entrance_to_ninth_unnormalized_physical_flux_over_height=interval_str(original),
            entrance_to_ninth_line=interval_str(line),entrance_to_ninth_height_over_cut=interval_str(amp),
            radius_of_ninth=interval_str(where[0]),low_slope_of_ninth=interval_str(where[3]),
            absolute_prefix_dirichlet_height=interval_str(abs(B12)),
            absolute_second_segment_dirichlet_height=interval_str(abs(C12)),
            original_terminal_height_over_cut_upper=str(height_bound))
        print("SHARP_TRUE_PHYSICAL_CUT_AND_NINTH_ENTRANCE",j,json.dumps(result),flush=True)
        check(width(cut)<A('1e-10'),'target cut width')
        report[str(j)]=result
    (out/'certified-physical-cut-and-ninth-layer-input.json').write_text(json.dumps(report,indent=2)+'\n')

if __name__=='__main__':
    main()

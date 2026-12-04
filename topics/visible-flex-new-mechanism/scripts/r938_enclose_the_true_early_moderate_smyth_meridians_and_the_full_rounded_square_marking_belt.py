"""Directed hard geometry for a real finite marking arc and the reachable early symmetric Smyth meridians."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import hashlib
import json
import sys
import time
import numpy as np
from flint import arb,ctx


def ar(x):
    if isinstance(x,F):return arb(x.numerator)/arb(x.denominator)
    return arb(x)


def hull(a,b):
    m=(a+b)/2
    return arb(m,max(abs(m-a),abs(m-b)).upper())


def jets(den):
    W=ar(F(3,20));h=ar(F(117,100));H=ar(F(53,50));dq=ar(F(1,den))
    wl=W;wh=W;pl=arb(0);ph=arb(0);alen=arb(0)
    th=[arb(0),arb(0)];R=[arb(0),arb(0)];Z=[H,H]
    ans=[[] for _ in range(2)];qrange=[]
    for j in range(int(2.26*den)):
        a=ar(F(j,den));b=ar(F(j+1,den));m=(b*b-a*a)/2
        wlo=wl-W.sinh()*m/2
        assert wlo>0
        ws=hull(wlo,wh);d=ws.sinh()
        log=(b/a).log() if j else arb(0)
        J=m/2-a*a*log/2
        wnext=(wl-ph*log-J*wh.sinh()).lower(),(wh-pl*log-J*wlo.sinh()).upper()
        pl=(pl+m*wlo.sinh()).lower();ph=(ph+m*wh.sinh()).upper()
        ds=(ws/2).exp()*dq/(2*h);a1=alen+ds
        for i,dr in enumerate([dq*(ws/2).cosh(),dq*(ws/2).sinh()]):
            th1=th[i]+dr;tr=hull(th[i].lower(),th1.upper())
            dx=ds*tr.cos();dz=-ds*tr.sin();r1=R[i]+dx;z1=Z[i]+dz
            if a1.upper()>=1 and alen.lower()<=1:
                ans[i].append((hull(R[i].lower(),R[i].upper())+hull(min(arb(0),dx.lower()),max(arb(0),dx.upper())),
                    hull(Z[i].lower(),Z[i].upper())+hull(min(arb(0),dz.lower()),max(arb(0),dz.upper())),tr))
                if i==0:qrange.append(j)
            th[i]=th1;R[i]=r1;Z[i]=z1
        alen=a1;wl,wh=wnext
        if alen.lower()>1:break
    if not ans[0]:raise ValueError('Exact polar unit cutoff not bracketed')
    out=[]
    for values in ans:
        out.append([hull(min(v[k].lower() for v in values),max(v[k].upper() for v in values)) for k in range(3)])
    return out,[min(qrange),max(qrange)+1,den]


def clip(poly,dx,dy,b):
    out=[]
    for A,B in zip(poly,poly[1:]+poly[:1]):
        v0=dx*A[0]+dy*A[1]-b;v1=dx*B[0]+dy*B[1]-b
        if v0<=0:out.append(A)
        if (v0<0<v1) or (v1<0<v0):
            c=v0/(v0-v1);out.append((A[0]+c*(B[0]-A[0]),A[1]+c*(B[1]-A[1])))
    return out


def dyup(q):
    # Final containment is rational. The integer proposed from the
    # midpoint is used only after the directed comparison succeeds.
    den=2**34;num=int(round(float(q.upper())*den))+2
    while not ar(F(num,den))>q:num+=1
    return F(num,den)


def angled_support(direction,jet,s,r):
    a,b=direction;size=ar(a*a+b*b).sqrt();R,Z,theta=jet
    dot=(a*theta.cos()-b*theta.sin())/size
    # A lower initial angular separation gives the upper support of
    # all unit tangents with angle speed at most 1/r.
    if dot.upper()>=1:delta=arb(0)
    elif dot.upper()<=-1:delta=arb.pi()
    else:delta=dot.upper().acos().lower()
    L=ar(s);rr=ar(r);remaining=delta-L/rr
    if remaining>0:walk=rr*(delta.sin()-remaining.sin())
    elif remaining<0:walk=rr*delta.sin()+L-rr*delta
    else:walk=L
    return dyup(a*R+b*Z+size*walk)


def gate(ports,r,stations,m):
    v={(m,j) for j in range(-m,m+1)}|{(-m,j) for j in range(-m,m+1)}
    v|={(j,m) for j in range(-m,m+1)}|{(j,-m) for j in range(-m,m+1)}
    R,Z,_=ports[1];report=[]
    for s in stations:
        dl=ar(s)
        weak0=2*(R-dl);weak1=(2*(R-dl)**2+4*(Z-dl)**2).sqrt()
        if min(weak0,weak1)<=arb.pi()*ar(r):continue
        # Before the first crossing of R=r the opposite-point chord
        # on the strong mirror must stay >=2r. The weak pair remains
        # longer than pi*r on the whole interval [0,s].
        poly=[(F(-2),F(-2)),(F(2),F(-2)),(F(2),F(2)),(F(-2),F(2))]
        for d in sorted(v):
            poly=clip(poly,*d,angled_support(d,ports[0],s,r))
        poly=clip(poly,-1,0,-r)
        peak=max((2*x*x+4*z*z for x,z in poly),default=F(0))
        report.append(dict(station=str(s),vertices=len(poly),maximum_squared=highq(peak),
                limit=float(4*r*r),directed_exclusion=bool(peak<4*r*r),
                weak_lower=str(min(weak0,weak1))))
    return dict(radius=str(r),excluded=any(a['directed_exclusion'] for a in report),
          best=min(report,key=lambda a:a['maximum_squared']),stations=len(report))


def highq(q):return float(ar(q).upper())+2e-15


def circle_net_bound(A,scale,rad,halfz,upper):
    # Bounds on the distance to or from every point of a full
    # continuous horizontal circle extruded over |z|<=halfz.
    scalar=scale*10**5
    rr=int(rad*10**5)*scale;zz=int(halfz*10**5)*scale
    if F(rr,scalar)!=rad or F(zz,scalar)!=halfz:raise ValueError('circle data not integral at the checked scale')
    cur=None
    for x,y,z in A:
        x,y,z=int(x),int(y),int(z);h=isqrt(x*x+y*y);q=abs(z)*10**5
        if upper:a=(h+1)*10**5+rr;b=q+zz
        else:a=max(0,h*10**5-rr,rr-(h+1)*10**5);b=max(0,q-zz)
        d=a*a+b*b
        if cur is None or (d>cur if upper else d<cur):cur=d
    return ar(F(cur,scalar*scalar)).sqrt()


def belt(X,C,sc,a,r):
    d=F(1,250);beta=F(1,250);z=F(3,500);rho=F(29,100)
    m=int(100*r);assert r==F(m,100)
    dK=ar(2).sqrt()*ar(d);net=ar(F(1,256))+arb.pi()/512
    px=ar(F(2811,10**6))+ar(F(2,2**30));nf=ar(F(8509,10**6))
    out={}
    for sign in (-1,1):
        # Exact integers for switch from archived X−.29N to X±rN.
        src=(29+sign*m)*X-sign*m*C
        Cerror=px+ar(r)*nf+net*(1 if sign<0 else 1+ar(F(234,100))*ar(r))
        to=circle_net_bound(src,29*sc,a,z,False)-Cerror-dK-ar(r)
        fro=circle_net_bound(X,sc,a+sign*r,z,False)-px-net-dK-ar(r)
        out[str(sign)]=dict(polar_ball_to_belt=str(to),belt_ball_to_polar=str(fro),positive=bool(min(to,fro)>0))
    diam=circle_net_bound(X,sc,a,z,True)+px+net+dK
    inner=(29-m)*X+m*C
    center=circle_net_bound(inner,29*sc,a-r,z,True)+px+ar(r)*nf+net+dK+2*ar(r)
    pc=ar(a)+4*ar(d)/arb.pi()
    arc=ar(a)*(arb.pi()/2-2*ar(beta))/pc
    macro=ar(F(88363328,10**8))-(arb.pi()/2-ar(F(153,100)))
    # Inside the smoothed square's circular arc the actual circle
    # center has both coordinates d times the positive cosine moment.
    return dict(base_radius=str(a),material_P=str(pc),circular_material_width=str(arc),
             sweep=str(F(153,100)),marker_quarter_loss_lower=str(macro),signed_cross_margin=out,
             all_four_strict=all(v['positive'] for v in out.values()),
             hard_belt_D=str(diam),hard_belt_center_plus_diameter=str(center))


def main():
    ctx.prec=110;start=time.perf_counter_ns()
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);p=Path('restored-true-center-net.npz')
    raw=p.read_bytes()
    assert len(raw)==cfg['net_bytes'] and hashlib.sha256(raw).hexdigest()==cfg['net_sha256']
    data=np.load(p);X,C=data['X'],data['C'];sc=int(data['scale'])
    assert X.shape==C.shape==(129*129,3) and max(np.max(np.abs(X)),np.max(np.abs(C)))<3*sc
    ports,br=jets(cfg['scalar_grid'])
    report=dict(ports=[[str(a) for a in q] for q in ports],q_bracket=br,gates=[],belt=[],previous_2D_integrations=0)
    def save():
        report['elapsed_ns']=time.perf_counter_ns()-start
        (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    save()
    times=list(map(F,cfg['stations']))
    for r in map(F,cfg['radius_tests']):
        row=gate(ports,r,times,cfg['angular_faces']);report['gates'].append(row);save()
        print('TRUE_SHORT_Q_MERIDIAN',json.dumps(row),flush=True)
    for a in map(F,cfg['belt_radii']):
        row=belt(X,C,sc,a,F(27,100));report['belt'].append(row);save()
        print('TRUE_MARKING_BELT',json.dumps(row),flush=True)
    print('TRUE_MODERATE_BELT_SUMMARY',json.dumps(report),flush=True)


if __name__=='__main__':main()

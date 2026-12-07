"""Enclose the complete inward parallel, edge opening, and strengthened normal-cone condition for all phases."""
import json,sys,time
from functools import lru_cache
from fractions import Fraction as F
from pathlib import Path
from flint import ctx,arb
import r940_certify_every_turn_duration_the_full_initial_bounding_radius_and_four_material_witnesses_of_the_shortened_closed_longitude_band as g
Q=g.Q;I=g.I;r=F(499,500);A=F(997,200);DT=F(49,400)
ph=[F(1)-j*DT for j in range(9)]
raw=[('3.987','3.987','3.987','2.9563'),('4.864','3.987','4.665','3.61694'),('5.603','3','4.665','3.50477'),('6.131','3','4.665','3.16837'),('6.519','3','4.665','2.76433'),('6.799','3','4.665','2.30903'),('6.987','3','4.665','1.85420'),('8.461','3','4.665','1.49029'),('8.511','3','4.665','1.10011')]
schedule=[[F(t) for t in row] for row in raw]
def interp(k,a,b,j):
    def v(lam):
        u=(ph[k]-lam)/DT
        return (1-u)*schedule[k][j]+u*schedule[k+1][j]
    vals=[v(a),v(b)];return I(min(vals),max(vals))
@lru_cache(maxsize=250000)
def pair(u,v):return g.core.positive_primitive(u,g.E,.99,Q(v))
def coords(lo,hi,sg,a,b):
    x0,z0=pair(lo,b);x1,z1=pair(hi,a);x=sg*g.hull(x0,x1);zz=g.hull(pair(lo,a)[1],pair(hi,b)[1])
    p0=(Q(.99)*Q(min(lo,g.E))).tanh()
    p1=(Q(.99)*Q(g.E+F(1,100))).tanh() if hi>=g.E and lo<=g.E+F(1,50) else (Q(.99)*Q(min(hi,g.E))).tanh()
    return x,zz,sg*g.hull(p0,p1)
def width(l):
    t=min(F(1),max(F(0),l/F(9,10)));return F(23,50)+F(27,50)*t**3*(10-15*t+6*t*t)
def certify(k,a,b,N):
    lam=I(a,b);h=lam*g.P;c=(1-g.sq(h)).sqrt();sx,sy,sz,zc=[interp(k,a,b,j) for j in range(4)]
    ix,iy,iz=[1/g.sq(v) for v in (sx,sy,sz)];m=g.core.band.box(min(v.lower() for v in (ix,iy,iz)),min(v.upper() for v in (ix,iy,iz)))
    A1,B,d,z,parts,turns,eta=g.pose(a,b);stats=[None,None];fails=[];negative=[];nt=0
    def check(X,Z,tx,tz,w,tag,il):
        nonlocal nt;nt+=1
        rx=X-Q(r)*tz;rz=Z+Q(r)*tx-zc
        e=1-ix*g.sq(rx)-iz*g.sq(rz)-iy*g.sq(w)
        f=ix*rx*tz-iz*rz*tx+Q(1+r)*m
        for ii,el in enumerate((e,f)):
            if stats[ii] is None or stats[ii]>el.lower():stats[ii]=el.lower()
            if not el>0:
                rec=(tag,il,ii,str(el))
                if len(fails)<8:fails.append(rec)
                if el<0 and len(negative)<4:negative.append(rec)
    # The native cut is a true chart, and reflection gives the other half with the same tests.
    for sg,lim in ((-1,g.END),(1,g.CUT)):
        mesh=sorted(set(F(n,N)*lim for n in range(N+1))|{g.E,g.E+F(1,50)})
        for j,(lo,hi) in enumerate(zip(mesh,mesh[1:])):
            x,zz,p=coords(lo,hi,sg,a,b);v=lam*p;u=(1-g.sq(v)).sqrt()
            X=c*x+h*zz-eta;Z=-h*x+c*zz;tx=c*u+h*v;tz=-h*u+c*v
            lv=sorted([g.END+sg*lo,g.END+sg*hi]);w=I(width(lv[0]),width(lv[1]))
            check(X,Z,tx,tz,w,'native'+str(sg),j)
    bx,bz=g.coords(g.CUT,a,b);zb=-h*bx+c*bz
    for j in range(8):check(I(-g.L/2+g.L*F(j,16),-g.L/2+g.L*F(j+1,16)),zb,Q(1),Q(0),Q(1),'bridge',j)
    X=d;Z=z
    for j,((sa,sb),(le,dx,dz)) in enumerate(zip(parts,turns)):
        sign=(-1,1,-1)[j];startX=X;startZ=Z
        for a0,b0,count,kind in [(F(0),g.e,4,'a'),(g.e,1-g.e,N,'c'),(1-g.e,F(1),4,'b')]:
            Cx=X;Cz=Z;th0=sa+(sb-sa)*g.S(a0)
            for n in range(count):
                v0=a0+(b0-a0)*F(n,count);v1=a0+(b0-a0)*F(n+1,count)
                th=sa+(sb-sa)*g.hull(g.S(v0),g.S(v1));tx=th.cos();tz=th.sin()
                if kind=='c':
                    xx=Cx+sign*Q(g.R)*(tz-th0.sin());zz=Cz+sign*Q(g.R)*(th0.cos()-tx)
                else:
                    seg=le*Q(v1-v0);xx=X+seg*I(0,1)*tx;zz=Z+seg*I(0,1)*tz;X+=seg*tx;Z+=seg*tz
                check(xx,zz,tx,tz,Q(F(23,50)),'turn'+str(j)+kind,n)
            if kind=='c':
                th1=sa+(sb-sa)*g.S(b0);X=Cx+sign*Q(g.R)*(th1.sin()-th0.sin());Z=Cz+sign*Q(g.R)*(th0.cos()-th1.cos())
        X=startX+dx;Z=startZ+dz
        if j<2:
            dist=(A1,B)[j];tx=sb.cos();tz=sb.sin()
            for n in range(max(N//4,2)):
                z0=max(N//4,2);t=I(F(n,z0),F(n+1,z0))
                check(X+dist*t*tx,Z+dist*t*tz,tx,tz,Q(F(23,50)),'straight'+str(j),n)
            X+=dist*tx;Z+=dist*tz
    return not fails,nt,stats,fails,negative
def main(out):
    ctx.prec=144;start=time.perf_counter();pending=[];accepted=[];unknown=[];negative=[];trials=0;cellcount=0;mn=[None,None]
    for k in range(8):
        for j in range(16):
            a=ph[k+1]+DT*F(j,16);pending.append((k,a,a+DT/16,0))
    while pending and time.perf_counter()-start<310:
        k,a,b,deep=pending.pop();N=80 if deep<2 else 152
        ok,nn,values,bad,neg=certify(k,a,b,N);trials+=1;cellcount+=nn
        if ok:
            accepted.append((str(a),str(b)))
            for j,h in enumerate(values):
                if mn[j] is None or h<mn[j]:mn[j]=h
        elif neg:
            # A strictly negative cell is an obstruction to this candidate schedule, not to all physical roofs.
            negative.append((k,str(a),str(b),neg))
        elif deep==6:unknown.append((k,str(a),str(b),bad))
        else:
            c=(a+b)/2;pending.extend([(k,a,c,deep+1),(k,c,b,deep+1)])
    rec=dict(schedule=raw,exact_phase_total=str(F(49,50)),passed_phase_length=str(sum((F(b)-F(a) for a,b in accepted),F())),phase_groups=trials,checked_spatial_cells=cellcount,accepted_phase_groups=len(accepted),negative_phase_groups=len(negative),unresolved_phase_groups=len(unknown),queued=len(pending),minima=[str(v) for v in mn],seconds=time.perf_counter()-start,first_negative=negative[:2],first_unresolved=unknown[:2])
    (out/'summary.json').write_text(json.dumps(rec,indent=2)+'\n');(out/'full-rational-phase-partition.json').write_text(json.dumps(dict(accepted=accepted,negative=negative,undecided=unknown,queue=[(k,str(a),str(b),d) for k,a,b,d in pending]))+'\n')
    print('CONTINUOUS_ROLLING_DOMAIN',json.dumps(rec),flush=True)
if __name__=='__main__':main(Path(sys.argv[3]))

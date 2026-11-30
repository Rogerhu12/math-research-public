"""Measure one entire horizontal ring, with directed bounds, under arbitrary angular relabeling."""
from functools import lru_cache
from fractions import Fraction as Q
from hashlib import sha256
from io import BytesIO
import json,math
from pathlib import Path
from zipfile import ZipFile
from r894_certified_mass_energy_on_registered_tangent_boxes import interval,hull,PI,wave
from r938_actual_horizontal_rank_one_obstruction_at_registered_axis_roots import (
    actual,radius,primitive,power,report,Bridge,DEN,E,T,EXTENSION,L1,RM,SCALE,COS,SIN)

MARK=Q(611,640)
DELTA=E+Q(1,16)


def profile(turns,r,tilt):
    c,s=wave(turns.lo,turns.hi,1);C,S=wave(turns.lo,turns.hi,3)
    z,w=wave(turns.lo,turns.hi,2)
    cube=r*r*r
    x,y=r*c-cube*C/3,r*s+cube*S/3
    dx,dy=-r*s+cube*S,r*c+cube*C
    if tilt:
        lam=actual(SCALE);cc=actual(COS);ss=actual(SIN)
        x,dx=lam*(cc*x+ss*r.sq()*z),lam*(cc*dx-2*ss*r.sq()*w)
        y,dy=lam*y,lam*dy
    return x,y,dx,dy


def numerics(r,turn,tilt):
    a=turn*math.tau;c,s=math.cos(a),math.sin(a);C,S=math.cos(3*a),math.sin(3*a)
    x,y=r*c-r**3*C/3,r*s+r**3*S/3
    dx,dy=-r*s+r**3*S,r*c+r**3*C
    if tilt:
        cc,ss,lam=map(float,(COS,SIN,SCALE))
        x,dx=lam*(cc*x+ss*r*r*math.cos(2*a)),lam*(cc*dx-2*ss*r*r*math.sin(2*a))
        y,dy=lam*y,lam*dy
    return x,y,dx,dy


def preimage(psi,r,tilt):
    # The numerical ray only proposes a bracket. Every accepted endpoint is
    # checked by its rational signed cross product with the requested ray.
    c,s=wave(psi,psi,1);v=float(psi);cn,sn=math.cos(math.tau*v),math.sin(math.tau*v)
    mid=v;nominal=float((r.lo+r.hi)/2)
    for _ in range(9):
        x,y,dx,dy=numerics(nominal,mid,tilt)
        m=(dy*cn-dx*sn)*math.tau
        if not m:break
        trial=mid-(y*cn-x*sn)/m
        if abs(trial-v)>=.25:break
        mid=trial
    centre=Q.from_float(mid)
    def sign(t):
        x,y,_,_=profile(interval(t),r,tilt)
        return y*c-x*s
    for k in range(37,-1,-1):
        ell=max(psi-Q(1,4),centre-Q(1,2**k));rr=min(psi+Q(1,4),centre+Q(1,2**k))
        if ell<rr and sign(ell).hi<0<sign(rr).lo:return hull(ell,rr)
    raise ArithmeticError('could not certify physical azimuth '+str(psi))


def evaluate(c,n,law,rleft,rright):
    v=(interval(MARK+EXTENSION)-actual(EXTENSION)-DELTA)/(actual(L1)-2*DELTA)
    @lru_cache(None)
    def end(q,tilt):return preimage(q,rright if tilt else rleft,tilt)
    def polar(lo,hi,tilt):
        a,b=end(lo,tilt),end(hi,tilt)
        # Both original angular maps are increasing, with the lift fixed at zero.
        x,y,dx,dy=profile(hull(a.lo,b.hi),rright if tilt else rleft,tilt)
        p=(x.sq()+y.sq()).sqrt();jac=x*dy-y*dx
        if jac.lo<=0:raise ArithmeticError('refine the current polar denominator')
        return p,p*(x*dx+y*dy)/jac
    def jet(lo,hi):
        co,si=wave(lo,hi,1);C,S=wave(lo,hi,2)
        b0=(interval(1),co,si,C,S);b1=(interval(0),-si,co,-2*S,2*C)
        def coeff(start,b):return sum((c[start+i]*u for i,u in enumerate(b)),interval(0))
        A,B=coeff(0,b0),coeff(5,b0);Ap,Bp=coeff(0,b1),coeff(5,b1)
        bs=[1-A+B,2*A-6*B,6*B];ds=[-Ap+Bp,2*Ap-6*Bp,6*Bp]
        den=primitive(interval(1),bs);den=hull(max(den.lo,Q(1,4)),den.hi)
        w=primitive(v,bs)/den
        w=hull(max(Q(0),w.lo),min(Q(1),w.hi))
        wp=(primitive(v,bs,ds)-w*primitive(interval(1),bs,ds))/den
        l,lp=polar(lo,hi,False);r,rp=polar(lo,hi,True)
        return l+(r-l)*w,(1-w)*lp+w*rp+(r-l)*wp
    def knot(q):
        r,_=jet(q,q);co,si=wave(q,q,1)
        return r*co,r*si
    vertices=[knot(Q(j,n)) for j in range(n)]
    poly=interval(0);integral=interval(0);rows=[]
    for j in range(n):
        l,rr=Q(j,n),Q(j+1,n)
        x,y=vertices[j];a,b=vertices[(j+1)%n]
        poly+=((a-x).sq()+(b-y).sq()).sqrt()
        p,dp=jet(l,rr);speed=(p.sq()+dp.sq()).sqrt()
        integral+=speed/n
        rows.append(dict(turns=[str(l),str(rr)],radius=report(p),radians_derivative=report(dp),speed=report(speed)))
    d=law.jet(MARK)[0];D=hull(Q(d.lo,DEN),Q(d.hi,DEN))
    poly_ratio=poly/(2*PI*D);ratio=integral/D;lo=max(ratio.lo,poly_ratio.lo);hi=ratio.hi
    if lo>hi:raise ValueError('inconsistent true ring upper and lower enclosures')
    return dict(cells=n,target_D=report(D),horizontal_perimeter_over_target=[str(lo),str(hi)],
                chord_polygon_over_target=report(poly_ratio),excludes_any_angle_and_height_at_this_ring=lo**2>1+Q(1,10**6),
                horizontal_ring_shorter_than_target=hi<1,measurements=rows)


def main():
    h=Path('retained-original.zip').read_bytes()
    if len(h)!=708445 or sha256(h).hexdigest()!='998f07e47522bac90918eb7fa6ef327528ff993c4f32f8cb0d5303ac93208ead':
        raise ValueError('wrong original polar field')
    with ZipFile(BytesIO(h)) as a:
        matches=[p for p in a.namelist() if p.rsplit('/',1)[-1]=='vertical-section-shell-state.json']
        if len(matches)!=1:raise ValueError('missing retained field')
        state=json.loads(a.read(matches[0]))
    c=[interval(Q(v)) for v in state['polar']]
    if len(c)!=31 or state['working_updates']:raise ValueError('different fixed horizontal input')
    r=radius(interval(T+T**3/3)+actual(EXTENSION)+DELTA)
    R=radius(interval(RM+RM**3/3)-interval(DELTA)/actual(SCALE))
    law=Bridge(1);par=Path('horizontal-ring-comparison.json')
    record=dict(source=15356607476,s=str(MARK),trials=[],full_shell_qualification=False)
    for n in (32,64,128,256,512):
        try:test=evaluate(c,n,law,r,R)
        except ArithmeticError as err:
            record['trials'].append(dict(cells=n,unresolved=str(err)))
            par.write_text(json.dumps(record)+'\n');continue
        record['trials'].append({k:v for k,v in test.items() if k!='measurements'})
        record['current_table']=test;par.write_text(json.dumps(record)+'\n')
        print('R938_ACTUAL_HORIZONTAL_CIRCLE_LENGTH',json.dumps(record['trials'][-1]),flush=True)
        if test['excludes_any_angle_and_height_at_this_ring'] or test['horizontal_ring_shorter_than_target']:break
    if not record['trials']:raise ValueError('no true angular cells')

if __name__=='__main__':main()

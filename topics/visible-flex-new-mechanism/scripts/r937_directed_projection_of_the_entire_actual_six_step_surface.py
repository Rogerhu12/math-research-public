"""Directed graph and immersion test of the six-accept R937 shell at all moving material points."""
from collections import defaultdict,deque
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
import argparse,hashlib,json,time
import numpy as np
from r894_certified_mass_energy_on_registered_tangent_boxes import hull,interval,wave
from r932_enclose_the_actual_r925_cartesian_six_on_a_material_cell import (
    I,one,zero,J,Jet,drift,smooth,DRIFT,pointder)
from r932_enclose_the_extended_actual_ports_and_cartesian_shell import angle
from r937_directed_two_open_collars_and_frozen_target import (
    meridian,window,interval_jets)
from r937_terminal_strip_as_six_physical_boundary_values import EndCap,CUT
from r937_continue_real_contact_and_fold_with_time_eliminated import recover
from r937_repair_the_actual_bvp_contact_and_curvature import read_current
from r937_entire_spatial_pairs_for_six_accepted_full_rotation_steps import cap_bound,six,exact
from r937_entire_spatial_displacement_and_mixed_reach_for_actual_accepted_shape import (
    T,END,START,SPAN,W,ONE,ZERO,sub,cut,unit,mul,add,times,radial_polys,controls)


PORT=Q(1,80);B=Q(1,400);R=Q(105,1000);TOP=Q(47,40)


def both(x):return I(-x,x)
def negpos(x):return hull(-x,0)
def positive(x):return hull(0,x)


@lru_cache(None)
def base_radial(a,b):
    t,_=interval_jets((a,b,0,0))
    if a>=T:
        rho,z,w=meridian(t);chi=window((w-W)/W)
        return rho,TOP+chi*(z-TOP)
    u=t/T;f,fp=drift((u-Q(1,20))/(1-Q(1,20)))
    return t,f,fp/(T*(1-Q(1,20))),smooth((u-Q(15,100))/Q(65,100)),window(((t-START)/SPAN-W)/W)


def fold_bounds(xs):
    x,y,z=[j.d[:3] for j in xs]
    if z[0].hi<=Q(45,100) or (x[0].lo>=Q(-31,100) and x[0].hi<=Q(31,100)):
        return list(zip(x,y,z))
    w=one if z[0].lo>=Q(85,100) else hull(0,1)
    wz=zero if z[0].lo>=Q(85,100) else positive(Q(75,16))
    dx=both(Q(14,10)*B*B/2);dz=negpos(Q(14,10)*B)
    cx=negpos(B*B/2)
    sz=negpos(B) if x[0].lo>=0 else positive(Q(1,640)) if x[0].hi<=0 else hull(-B,Q(1,640))
    out=[(x[0]+w*dx,y[0],z[0]+w*dz)]
    for i in (1,2):
        out.append((x[i]*(1+w*cx)+wz*z[i]*dx,y[i],z[i]*(1+wz*dz)+w*sz*x[i]))
    return out


def base(a,b,p,q):
    t,phi=interval_jets((a,b,p,q))
    data=base_radial(a,b)
    if a>=T:
        r,h=data;s,c=phi.sincos();return fold_bounds([r*c,r*s,h])
    t,f,speed,blend,chi=data
    th0=angle(p,q,PORT);th=th0+blend*(phi-th0)
    def profile(th):
        sn,cs=th.sincos();s2,c2=(2*th).sincos();s3,c3=(3*th).sincos()
        return sn,cs,c2/2+(c3+s3)/4,-s2+Q(3,4)*(c3-s3)
    sn,cs,h,hp=profile(th)
    H=Q(72,100)+f/10+(1-f)*(Q(55,100)*cs+PORT*h)
    hp=(1-f)*(-Q(55,100)*sn+PORT*hp)
    dz=speed*(Q(1,10)-Q(55,100)*cs-PORT*h);l=(1+dz**2).sqrt()
    old=[(H+R/l)*cs-hp*sn,(H+R/l)*sn+hp*cs,Q(26,100)+t-R*dz/l]
    if a>=START+2*SPAN*W:return fold_bounds(old)
    sn,cs,h,hp=profile(th0);H=Q(33,40)+Q(55,100)*cs+PORT*h;hp=-Q(55,100)*sn+PORT*hp
    cyl=[H*cs-hp*sn,H*sn+hp*cs,Q(26,100)+t]
    return fold_bounds([u+chi*(v-u) for u,v in zip(cyl,old,strict=True)])


class Actual:
    def __init__(self,st,q,knots,modes,cap):
        self.knots=tuple(map(exact,knots));self.modes=tuple(map(int,modes));self.left=exact(.785);self.right=exact(CUT)
        self.edges={START,T,END,self.left,self.right,START+SPAN*W,START+2*SPAN*W,END-(END-T)*W,END-2*(END-T)*W,END-3*(END-T)*W}
        self.edges.update(x for x in self.knots if START<x<END)
        self.edges.update(T*x for x in (Q(15,100),Q(8,10)))
        self.edges.update(T*(Q(1,20)+Q(19,20)*Q(i)) for rr in DRIFT for i in rr[:2])
        self.edges={x for x in self.edges if START<=x<=END}
        self.source=[]
        for lab,val in zip(st['labels'][3:],st['q'][3:],strict=True):
            if lab[0]=='world':
                _,i,j,k=lab;tag=('world',i)
            else:
                _,region,n,i,j,k=lab;tag=('local',region,n,i)
                lo,hi=(START,T) if region=='bridge' else (T,END)
                self.edges.update(lo+(hi-lo)*Q(h,n) for h in (i-1,i+1) if 0<=h<=n)
            if val:self.source.append((tag,j,k,exact(val)))
        self.q=[[[exact(x) for x in row] for row in block] for block in q.reshape(-1,len(modes),3)]
        d,receipt=cap_bound(cap)
        peak=Q(receipt['finite_radius_surplus_bound'])
        coeff=cap.speed.c;rate=Q(0)
        for k,h in enumerate(np.diff(cap.w)):
            width=exact(cap.w[k+1])-exact(cap.w[k])
            rate=max(rate,sum(abs(exact(v))*width**j for j,v in enumerate(coeff[::-1,k])))
        rate=max(rate,abs(exact(cap.edge1))+W*abs(exact(cap.edge2)),Q(receipt['canonical_nodal_speed_bound']))
        # On w<=3a one has 0<r_w<.04, |r_ww|<.1, |Z_w|<=.06w², |Z_ww|<=.12w.
        # Then |v_w|<=7w, |rho_w|<.05, and |Hraw_w|<.07w². Include both cutoff derivatives.
        w=3*W;er=Q(receipt['vertical_displacement_bound'])
        height_rate=Q(7,100)*w*w+Q(35,16)*er/W
        tbound=(rate+Q(23,1000)*Q(5,100)*peak+height_rate+Q(35,16)*d/W)/(END-T)
        self.cap_debits=(d,tbound,(1+Q(23,1000))*peak)

    @lru_cache(maxsize=1024)
    def coeff(self,a,b):
        radial,bs=radial_polys(a,b,self.knots);gate=sub(ONE,cut(unit((a,b-a),self.left,self.right)))
        old=defaultdict(lambda:ZERO);extra=defaultdict(lambda:ZERO)
        for tag,j,k,c in self.source:
            poly=radial(tag)
            if poly!=ZERO:old[j,k]=add(old[j,k],times(poly,c))
        for i,row in enumerate(self.q):
            z=bs(i+3,3)
            if z==ZERO:continue
            for j,qq in zip(self.modes,row,strict=True):
                for k,c in enumerate(qq):
                    if c:extra[j,k]=add(extra[j,k],times(z,c))
        ans={}
        ratio=Q(7,100)/exact(.07)
        for key in set(old)|set(extra):
            o=mul(old[key],gate);w=extra[key]
            p=add(o,w);p2=add(times(o,ratio),w)
            def enclosure(u,v):
                c=controls(u,len(u)-1)+controls(v,len(v)-1)
                return hull(min(c),max(c))
            pr=tuple(pointder(p)) or ZERO;pr2=tuple(pointder(p2)) or ZERO
            ans[key]=(enclosure(p,p2),enclosure(pr,pr2)/(b-a))
        return ans

    def field(self,a,b,p,q):
        y=[list(row) for row in base(a,b,p,q)]
        if b>=END-3*(END-T)*W:
            for i in range(3):
                for k in range(3):y[i][k]+=both(self.cap_debits[i])
        for (j,k),(z,zt) in self.coeff(a,b).items():
            if j==0:m=one;mp=zero
            else:
                c,s=wave(p,q,abs(j))
                m,mp=(s,abs(j)*c) if j<0 else (c,-j*s)
            y[0][k]+=z*m;y[1][k]+=zt*m;y[2][k]+=z*mp
        return y


def cross(A,B):
    return [A[1]*B[2]-A[2]*B[1],A[2]*B[0]-A[0]*B[2],A[0]*B[1]-A[1]*B[0]]


def evaluate(model,box,lams):
    P,U,V=model.field(*box);N=cross(U,V);r=(P[0].sq()+P[1].sq()).sqrt()
    theta=P[0]*V[1]-P[1]*V[0];H=N[0]*P[0]+N[1]*P[1];A=-H;C=-r*N[2]
    return {k:(r.lo,P[2].lo,theta.lo,(A+l*C).lo) for k,l in lams.items()}


def queue_partitions(model,n):
    edges=sorted(model.edges)
    for a,b in zip(edges[:-1],edges[1:],strict=True):
        for j in range(n):yield (a,b,Q(j,n),Q(j+1,n))


def cover(model,cfg,out):
    angles=cfg['angles'];rates={str(x):Q(x) for x in cfg['lambda']}
    todo=deque((box,0,tuple(rates)) for box in queue_partitions(model,angles))
    now=time.monotonic();area={k:Q(0) for k in rates};stats={k:None for k in rates}
    unresolved=[];nc=0
    while todo and nc<cfg['max_cells'] and time.monotonic()-now<cfg['seconds']:
        box,depth,active=todo.popleft();a,b,p,q=box;nc+=1
        try:r=evaluate(model,box,{k:rates[k] for k in active});err=None
        except ArithmeticError as e:r={};err=str(e)
        bad=[]
        for k in active:
            if k in r and min(r[k])>0:
                area[k]+=(b-a)*(q-p)
                stats[k]=list(r[k]) if stats[k] is None else list(map(min,stats[k],r[k]))
            else:bad.append(k)
        if not bad:continue
        if depth==cfg['depth']:
            unresolved.append(dict(box=list(map(str,box)),rate=bad,reason=err,lower={k:list(map(str,r[k])) for k in bad if k in r}));continue
        m=(a+b)/2;n=(p+q)/2
        todo.extend(((l,h,v,w),depth+1,tuple(bad)) for l,h in ((a,m),(m,b)) for v,w in ((p,n),(n,q)))
    passed=[k for k,v in area.items() if v==END-START]
    return dict(one_global_lambda=passed,strict_global_side_graph_and_rank=bool(passed),
                checked_cells=nc,unresolved_final=len(unresolved),pending=len(todo),
                covered_area={k:str(v) for k,v in area.items()},required_area=str(END-START),
                known_lower_margins={k:None if v is None else list(map(str,v)) for k,v in stats.items()},
                audited_lambda=rates.keys(),unresolved=unresolved,
                pending_cells=[dict(box=list(map(str,box)),depth=d,rate=keys) for box,d,keys in todo])


def main():
    ap=argparse.ArgumentParser();ap.add_argument('cfg',type=Path);ap.add_argument('original',type=Path)
    ap.add_argument('parent',type=Path);ap.add_argument('selected',type=Path);ap.add_argument('out',type=Path)
    a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True);cfg=json.loads(a.cfg.read_bytes())
    st,_=read_current(a.original);_,knots,modes,_,_=recover(a.parent);q,ident=six(a.selected,knots,modes)
    model=Actual(st,q,knots,modes,EndCap(24));r=cover(model,cfg,a.out);r['audited_lambda']=list(r['audited_lambda'])
    for k in ('unresolved','pending_cells'):
        name=a.out/(k+'.json');name.write_text(json.dumps(r.pop(k),separators=(',',':'))+'\n')
        r[k+'_sha256']=hashlib.sha256(name.read_bytes()).hexdigest()
    r.update(actual_six_shape=ident,cap_debits=list(map(str,model.cap_debits)),entire_reach_proved=False,
             complete_gram=False,whole_shell_embedded_if_actual_mixed_pairs_and_graph_pass=True)
    msg=json.dumps(r,separators=(',',':'));(a.out/'summary.json').write_text(msg+'\n');print(msg)


if __name__=='__main__':main()

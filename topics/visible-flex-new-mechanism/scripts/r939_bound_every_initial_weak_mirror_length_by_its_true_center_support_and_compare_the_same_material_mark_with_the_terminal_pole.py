"""Enclose the true registered weak-mirror cut and a full-class physical length upper bound."""
import argparse,hashlib,json,time,math
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r938_certify_only_the_far_normal_rim_of_the_original_wide_waist_at_ring_sixty_eight as native
o=native.old
def aq(a):
    a=Q(a);return arb(a.numerator)/a.denominator
def ai(a):
    return arb(float(a.l)).union(arb(float(a.h)))
def roi(q):
    a=Q.from_float(q) if isinstance(q,float) else Q(q)
    return aq(a)

def axes(d,opt,r0,cut):
    ctx.prec=160;m=d['mode'].astype(int);W=native.Waist(65536,2048)
    def eta(u):
        if u>=1:return arb(0)
        if not u<1:return arb(0).union(arb(1))
        return (-1/(1-u*u)).exp()
    ends=[]
    for j in (0,1):
        angle,xi,yi,k=W.at(j,1);s,c=angle.sin(),angle.cos()
        gx,gy=W.cx[-1]-xi,yi;du=-(W.density.K-W.density.b)*eta(abs((j*arb.pi()/2-W.density.switch)/W.density.eps))/(2*W.density.mass*W.density.eps)
        ends.append([[-s*gx+c*gy,arb(1)/100,-c*gx-s*gy],[0,1,0],[0,-k,0],[0,-du,0],[1,0,0],[0,0,k]])
    lo=np.array([[[float(arb(v).lower()) for v in a] for a in y] for y in ends]);hi=np.array([[[float(arb(v).upper()) for v in a] for a in y] for y in ends])
    I=o.I(o.DOWN(lo.transpose(1,0,2)),o.UP(hi.transpose(1,0,2)));start=I.mid();E=o.normup(I-o.I(start))
    co=np.stack((np.ones(len(m)),np.where(m%4==0,1.,-1.)));zero=np.zeros_like(co)
    tab=[o.I(a) for a in (co,zero,-co,zero)]
    pieces=native.shifted_cells(d,7,3,50);data=[];strong=None;ring=None;outside=o.arbI(r0);target=o.arbI(cut)
    def extract(f):
        X,V,U=f[0],f[1],f[4]
        a=o.length(o.cross(U,o.E2));den=o.I(np.maximum(a.l,o.DOWN(.999999)),a.h);N=-o.cross(U,o.E2)/den[...,None]
        C=X-N*outside;z=o.dot(C,V);nz=o.dot(N,V);nh=(o.I(1)-nz.sq()).sqrt()
        return z,(o.dot(C,N)-z*nz)/nh,-nz,o.dot(X,V),(o.dot(X,X)-o.dot(X,V).sq()).sqrt()
    for l,(cell,rows) in enumerate(pieces):
        om,rem=native.omega(cell,rows,2**28,np.arange(2),m,tab,7)
        y,cover,start,E=o.construct(start,om,rem,o.arbI(cell['h']),E,7)
        if cell['j']==22 and (l+1==len(pieces) or pieces[l+1][0]['j']!=22):
            G=extract(o.inflate(o.I(start),E[...,None]));strong=[ai(G[4][0]),ai(G[3][0])]
            ring=roi(float(d['t'][23]))
        def visit(lx,hx,depth):
            zz=o.I(o.DOWN(lx),o.UP(hx));f=o.inflate(o.polyvalue(y,zz),cover[...,None]);z,h,q,_,_=extract(f)
            if z.l[1]>target.h or z.h[1]<target.l:return
            if depth<12:
                mid=(lx+hx)*.5;visit(lx,mid,depth+1);visit(mid,hx,depth+1)
            else:
                s=aq(cell['t0'])+cell['h']*(roi(lx).union(roi(hx)))
                data.append([s,ai(h[1]),ai(q[1])])
        visit(0.,1.,0)
    if not data or strong is None:raise ArithmeticError('The true weak cut is unbracketed')
    out=[data[0][i] for i in range(3)]
    for a in data[1:]:
        for i in range(3):out[i]=out[i].union(a[i])
    if not out[0]>ring:raise ArithmeticError('Cut does not contain original material circle 23')
    return out,strong,ring,len(data)

def bounds(opt,lower,strong,ring):
    z0=roi(opt['z0']);z1=roi(opt['z1']);S,h,H,r0,r,W,eps=[aq(x) for x in (opt['S'],opt['h'],opt['initial_H'],opt['center_offset'],opt['radius'],opt['halfwidth'],opt['epsilon'])]
    B=1/(r+r0);length=z1-z0;X0,h0,q0=lower;sh=S*h;theta=((z1-H+sh)/(sh-r0)).acos()
    h1=(sh-r0)*theta.sin();q1=-theta.cos()
    if not (0<theta and theta<arb.pi()/2 and q0>-1 and q0<1 and q1>-1 and q1<1):raise ArithmeticError('Unresolved endpoint geometry')
    # A center which is an extra r0-r inward from the true lower rolling ball still has h<=W-r
    # on the positive weak mirror, since N_y>=0.
    U=W-r;D=h1-h0;chord=(length**2+D**2).sqrt();R=1/B
    if not chord<2*R:raise ArithmeticError('The circular lower obstacle is unavailable for this choice')
    rise=(R*R-chord**2/4).sqrt();oc_z=(z0+z1)/2-D*rise/chord;oc_h=(h0+h1)/2+length*rise/chord
    if not(oc_h>h0 and oc_h>h1):raise ArithmeticError('The circular lower graph does not span both heights')
    # q_star=B(z-oc_z) has the same displacement. q-q_star is nonincreasing;
    # its primitive displacement difference is nonnegative at every height.
    total=arb(0);area=arb(0);n=opt['panels']
    for i in range(n):
        x=aq(Q(i,n)).union(aq(Q(i+1,n)));z=z0+length*x
        g=arb(0).max(R**2-(z-oc_z)**2).sqrt()
        low=arb(0).max(oc_h-g)
        ql=arb(-1).max(q1-B*length*(1-x));qu=arb(1).min(q0+B*length*x)
        if ql>qu:raise ArithmeticError('Actual endpoint turn is incompatible with the required radius')
        dist=arb(0).max(ql).max(-qu);norm=arb(0).max(1-dist*dist).sqrt()
        total+=norm*length/n;area+=(U-low)*length/n
    end=(h1-U)*q1-(h0-U)*q0-r0*(q1.asin()-q0.asin())
    center_arc=total+B*area+(h1-U)*q1-(h0-U)*q0
    bound=X0-ring+S*h*theta+total+B*area+end
    ratio=((1+eps)/(1-eps)).sqrt()
    Rstrong,Zstrong=strong;lhs=ratio*bound
    limit=Zstrong+arb(0).max(lhs**2-Rstrong**2).sqrt()
    den=B*length-q1+q0
    rows=[]
    for H1 in map(aq,opt['terminal_heights']):
        c=(Rstrong**2+(H1-Zstrong)**2).sqrt();delta=c/ratio-bound
        Wneed=W+delta/den if den>0 else None
        rows.append(dict(pole=str(H1),terminal_chord=str(c),gap_lower=str(delta.lower()),strict_exclusion=bool(delta>0),
             necessary_symmetric_relative_error_lower=str(((c*c-bound*bound)/(c*c+bound*bound)).lower()),
             necessary_initial_halfwidth_lower=str(Wneed.lower()) if Wneed is not None else None))
    return dict(initial_cap_mirror_angle=str(theta),upper_center_support=str(h1),upper_center_q=str(q1),center_height_span=str(length),
               weak_center_arc_upper=str(center_arc.upper()),upper_hard_disk_length=str((S*h*theta).upper()),native_shoulder_lead_upper=str((X0-ring).upper()),
               outer_to_center_arc_correction=str((-r0*(q1.asin()-q0.asin())).upper()),initial_ring23_to_pole_length_upper=str(bound.upper()),
               maximal_terminal_pole_height_upper=str(limit.upper()),integral_displacement_room_upper=str(area.upper()),terminal_rows=rows)

def main():
    pa=argparse.ArgumentParser()
    for k in ('config','input','out'):pa.add_argument('--'+k,type=Path,required=True)
    a=pa.parse_args();cfg=json.loads(a.config.read_bytes());opt=cfg['mirror_length'];tick=time.perf_counter_ns()
    f=a.input/'native'/cfg['native']['definition']['name'];raw=f.read_bytes()
    assert len(raw)==cfg['native']['definition']['bytes'] and hashlib.sha256(raw).hexdigest()==cfg['native']['definition']['sha256']
    with np.load(f,allow_pickle=False) as z:d=dict(z)
    lower,strong,ring,leaves=axes(d,opt,aq(opt['center_offset']),roi(opt['z0']))
    ans=dict(status='complete',native=cfg['native']['definition'],cut_bracket_cells=leaves,weak_true_cut=list(map(str,lower)),
             terminal_strong_material_ring23=list(map(str,strong)),native_station=str(ring),result=bounds(opt,lower,strong,ring))
    hard_r=Q.from_float(float(np.nextafter(float(strong[0].lower()),-np.inf)))/5
    ans['necessary_hard_radius_lower']=str(aq(hard_r).lower())
    ans['result_for_necessary_hard_radius']=bounds(dict(opt,radius=hard_r),lower,strong,ring)
    ans['elapsed_ns']=time.perf_counter_ns()-tick;a.out.mkdir(exist_ok=True);(a.out/'summary.json').write_text(json.dumps(ans)+'\n')
if __name__=='__main__':main()

"""An exact common metric on a positive-width side corridor from each true flat rim seat onto a round polar disk."""
import json,sys
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r940_enclose_the_periodic_rectifying_strip_against_its_other_half_rims_both_mirrors_and_both_ordered_receiver_balls_throughout_the_motion as band
Q=band.Q
def step(z):
    return z**3*(10-15*z+6*z*z),30*z*z*(1-z)**2,60*z*(1-z)*(1-2*z)
def side_ribbon(center,sign,L,s,w,curve):
    """curve(s) returns x,R,cos(gamma),sin(gamma),signed curvature at physical arc s."""
    s,w=np.broadcast_arrays(np.asarray(s,dtype=float),np.asarray(w,dtype=float));s=s.ravel();w=w.ravel()
    if np.any(abs(w)>.07500000000001):raise ValueError('width')
    W=np.zeros((6,len(s),3));old=s<L
    if np.any(old):
        x,R,co,si,k=curve(s[old]);W[0,old]=np.column_stack((x,sign*R,w[old]-1.015))
        W[1,old]=np.column_stack((co,sign*si,np.zeros_like(co)));W[2,old,2]=1
        W[3,old]=np.column_stack((-k*si,sign*k*co,np.zeros_like(co)))
    sel=~old
    if np.any(sel):
        ell=s[sel]-L;v=w[sel];z=np.clip(ell/.26,0,1);chi,cs,css=step(z)
        cs=np.where(ell<.26,cs/.26,0);css=np.where(ell<.26,css/.26**2,0)
        beta=.26-ell/2;n=np.column_stack((np.cos(beta),sign*np.sin(beta),np.zeros_like(beta)));t=np.column_stack((np.sin(beta),-sign*np.cos(beta),np.zeros_like(beta)))
        d=np.sqrt(4-v*v);f=-v*v/(2+d);fw=-v/d;fww=-4/d**3;a=2+chi*f;aa=cs*f;aw=chi*fw
        W[0,sel]=np.array([center,0,-1.015])+a[:,None]*n;W[0,sel,2]+=v
        W[1,sel]=aa[:,None]*n+(a/2)[:,None]*t;W[2,sel]=aw[:,None]*n;W[2,sel,2]+=1
        W[3,sel]=(css*f-a/4)[:,None]*n+aa[:,None]*t
        W[4,sel]=(cs*fw)[:,None]*n+(aw/2)[:,None]*t;W[5,sel]=(chi*fww)[:,None]*n
    return W
def main(cfg,out):
    out.mkdir(exist_ok=True);ctx.prec=144;delta=Q(.26);R=Q(2);width=Q(.075);r=Q(.991);z=(R*R-width*width).sqrt();f=width*width/(R+z);fw=width/z;fww=R*R/z**3
    cs=Q(F(15,8))/delta;css=Q(10)/(Q(3).sqrt()*delta**2);amin=R-f
    # Bounds on the complete Cartesian Hessian along a material straight segment.
    U=css*f+R/4+cs*f;V=cs*fw+fw/2;Y=fww
    K=(U+Y+((U-Y)**2+4*V*V).sqrt())/2
    # Auxiliary chart extends on the true sphere across the axial pole to beta=−.13,
    # for the part of its disk with |w|≤.075.
    angle=Q(.195);A=amin/R*angle.cos()-cs*f*angle.sin();B=fw*angle.sin()
    lower=min(Q(1),A.lower())-B
    assert K< Q(.89) and r*K<lower**2
    # Bound the first fundamental form from below to get the ordinary focal test.
    focal=K/(amin/R)**2;assert focal<Q(.90)
    cells=[];left=[];queue=[(F(1,50),F(1),0)]
    while queue:
        a,b,j=queue.pop()
        try:
            D=band.data(a,b);post=D['last'];pre=D['first']-Q(.15)*D['U']
            ok=post>Q(.30) and pre>0
        except (ValueError,ZeroDivisionError):ok=False
        if ok:cells.append([str(a),str(b),str(post.lower()),str(pre.lower())]);continue
        if j>=22:left.append([str(a),str(b)]);continue
        m=(a+b)/2;queue.extend([(a,m,j+1),(m,b,j+1)])
    assert not left and sum((F(b)-F(a) for a,b,*_ in cells),F(0))==F(49,50)
    # The true leading ray has slope zero on its entire first dwell in the physical
    # arc chart. Native side post at s=W is even longer than the pure post.
    # The new initial widths use the earlier complete wire-to-component estimates.
    departure=(width*width+f*f).sqrt()
    k=[Q(9.794989)+width,Q(9.398918)+2*width,Q(7.219827)+width+departure,Q(9.59203)+departure,Q(8.17468)+departure,2*Q(.52)+2*departure]
    assert max(q.upper() for q in k)<Q(9.9047031)
    # A real positive-area overlap with the full smaller disk is obtained at beta=.10 including the two width endpoints.
    assert z*Q(.10).cos()>R*Q(.13).cos()
    row=dict(phase_cells=len(cells),whole_phase='49/50',whole_ribbon_width='.15',common_length=6.44,old_rim_width='.15',inner_sphere_aperture='.13',minimum_end_straight_lower=str(min(arb(x) for a,b,x,y in cells)),transition_hessian=str(K),projected_chord_lower=str(lower),reach_ratio=str(r*K/(lower*lower)),focal_upper=str(focal),core_overlap=str(z*Q(.10).cos()-R*Q(.13).cos()),initial_new_pair_upper=str(max(v.upper() for v in k)),complete_initial_diameter_upper='9.9047031',joins='two opposite full open side seats, fixed terminal patches and smaller whole spherical disk')
    (out/'exact-side-plane-cells.json').write_text(json.dumps(cells)+'\n');(out/'summary.json').write_text(json.dumps(row)+'\n');print('WHOLE_TRUE_ISOMETRIC_POSITIVE_WIDTH_SIDE_ATTACHMENTS',json.dumps(row),flush=True)
if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))

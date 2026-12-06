"""Complete graph extensions and entire-sphere nearest feet for the two common-metric side ribbons."""
import json
import sys
from fractions import Fraction as F
from pathlib import Path

from flint import arb, ctx
import r940_enclose_the_periodic_rectifying_strip_against_its_other_half_rims_both_mirrors_and_both_ordered_receiver_balls_throughout_the_motion as band

Q = band.Q
WIDTH = F(3,40)
GRAPH_WIDTH = F(41,500)
EXTENT = F(1,10)
RADIUS = F(991,1000)
LENGTH = F(13,50)
CAP = F(13,100)


def square(x):
    lo=max(Q(0), abs(x).lower())
    hi=abs(x).upper()
    return band.box(lo*lo, hi*hi)


def sphere(w):
    d=(4-square(w)).sqrt()
    return -square(w)/(2+d), -w/d, -4/(d*d*d)


def transverse(t, shoulder):
    if not shoulder:
        return sphere(t*Q(GRAPH_WIDTH))
    f0,v,b=sphere(Q(GRAPH_WIDTH))
    d=Q(EXTENT)
    f=f0+d*v*t*(1-t*t+t*t*t/2)+d*d*b*t*t*(Q(F(1,2))-2*t/3+t*t/4)
    fw=v*(1-t)*(1-t)*(1+2*t)+d*b*t*(1-t)*(1-t)
    fww=-6*v*t*(1-t)/d+b*(1-t)*(1-3*t)
    return f,fw,fww


def quantities(z,t,shoulder):
    # Quintic switch in the true longitudinal arc, C2 at both ends.
    ch=z*z*z*(10-15*z+6*z*z)
    p=30*z*z*(1-z)*(1-z)/Q(LENGTH)
    pp=60*z*(1-z)*(1-2*z)/Q(LENGTH)**2
    f,fw,fww=transverse(t,shoulder)
    a=2+ch*f
    ds=p*f
    dw=ch*fw
    normal=(1+square(2*ds/a)+square(dw)).sqrt()
    beta=Q(LENGTH)*(1-z/2)
    return a,ds,dw,normal,beta,p,pp,f,fw,fww,ch


def graph_cell(z,t,shoulder):
    a,ds,dw,n,beta,p,pp,f,fw,fww,ch=quantities(z,t,shoulder)
    E=square(a/2)+square(ds)
    F0=ds*dw
    G=1+square(dw)
    Bss=(pp*f-a/4-2*square(ds)/a)/n
    Bsw=(p*fw-ds*dw/a)/n
    Bww=ch*fww/n
    xs=ds*beta.cos()+a*beta.sin()/2
    cy=a*beta.sin()-Q(RADIUS)*abs((beta.sin()+2*ds*beta.cos()/a)/n)
    det=[];diag=[]
    for sign in (Q(RADIUS),-Q(RADIUS)):
        h=E+sign*Bss
        diag.append(h.lower())
        det.append((h*(G+sign*Bww)-square(F0+sign*Bsw)).lower())
    tail_s=1-abs(f)/2
    tail_k=max((1/(2*tail_s)).upper(),abs(fww).upper())
    # Covers the constant continuation of the transverse shoulder as well.
    return {'graph_first_minor':min(diag),'graph_determinant':min(det),
            'positive_x_speed':xs.lower(),'signed_center_y':cy.lower(),
            'tail_focal_margin':(1-Q(RADIUS)*tail_k).lower()}


def foot_cell(z,t,unused):
    # Physical width only. The graph extension uses the slightly wider central spherical interval.
    w=t*Q(WIDTH)
    a,ds,dw,n,beta,*_=quantities(z,t*Q(WIDTH/GRAPH_WIDTH),False)
    c=beta.cos();v=beta.sin();bound=Q(0);cymin=Q(10)
    for offset in (Q(RADIUS),-Q(RADIUS),Q(0)):
        cx=(a+offset/n)*c-offset*2*ds*v/(a*n)
        cy=(a+offset/n)*v+offset*2*ds*c/(a*n)
        cz=w-offset*dw/n
        if not (cx>0 and cy>0):
            return {'closest_foot_width_slack':Q(-1),'closest_direction_y':cy.lower()}
        # The maximizer on u_x>=cos(CAP) is either the unrestricted direction C/|C|
        # or its meridional projection onto the limiting latitude.
        yz=(square(cy)+square(cz)).sqrt()
        radial=2*abs(cz)/(square(cx)+square(yz)).sqrt()
        rim=2*Q(CAP).sin()*abs(cz)/yz
        bound=max(bound,min(radial.upper(),rim.upper()))
        cymin=min(cymin,cy.lower())
    return {'closest_foot_width_slack':(Q(GRAPH_WIDTH)-bound).lower(),'closest_direction_y':cymin}


def check(test,case,budget=22):
    boxes=[(F(0),F(1),F(0),F(1),0)]
    minimum={};done=0;depth=0;total=F(0)
    while boxes:
        lo,hi,b,e,k=boxes.pop()
        try:
            row=test(band.interval(lo,hi),band.interval(b,e),case)
            ok=all(x>0 for x in row.values())
        except (ValueError,ZeroDivisionError):
            ok=False;row={}
        if ok:
            done+=1;total+=(hi-lo)*(e-b);depth=max(depth,k)
            for key,x in row.items():minimum[key]=x if key not in minimum else min(minimum[key],x)
        elif k>=budget:
            raise ArithmeticError((test.__name__,case,lo,hi,b,e,str(row)))
        elif (hi-lo)>=(e-b):
            m=(lo+hi)/2;boxes.extend(((lo,m,b,e,k+1),(m,hi,b,e,k+1)))
        else:
            m=(b+e)/2;boxes.extend(((lo,hi,b,m,k+1),(lo,hi,m,e,k+1)))
    assert total==1
    return dict(mesh_cells=done,largest_depth=depth,exact_area=str(total),
                certified_lower={k:str(v) for k,v in minimum.items()})


def main(out):
    ctx.prec=160
    out.mkdir(exist_ok=True)
    start_boxes=[]
    stack=[(F(1,50),F(1),0)]
    while stack:
        lo,hi,j=stack.pop()
        try:
            X,_,_=band.state(band.data(lo,hi),2,Q(1),Q(F(3,20)),1)
            ok=X[1]>Q(1)
        except (ValueError,ZeroDivisionError):
            ok=False
        if ok:
            start_boxes.append([str(lo),str(hi),str(X[1].lower())]);continue
        if j==24:raise ArithmeticError(('side starting radius',lo,hi))
        m=(lo+hi)/2;stack.extend(((lo,m,j+1),(m,hi,j+1)))
    assert sum((F(b)-F(a) for a,b,_ in start_boxes),F(0))==F(49,50)
    (out/'complete-starting-radius.json').write_text(json.dumps(start_boxes)+'\n')
    g=[check(graph_cell,i) for i in (False,True)]
    feet=check(foot_cell,False)
    r=Q(RADIUS)
    # Product inner-center x is monotone up to the endpoint of the physical planar rail.
    xgap=2*Q(CAP).cos()-(2-r)*Q(LENGTH).cos()-r
    # The cross-sectional radius is bounded from below at endpoints or horizontal minima.
    clearance=min(r,2*Q(LENGTH).sin())-(2+r)*Q(CAP).sin()
    assert xgap>0 and clearance>0
    row=dict(graph_cells=g,nearest_feet=feet,product_inside_x_gap=str(xgap),
             product_radial_gap=str(clearance),starting_radius_intervals=len(start_boxes),actual_width=str(WIDTH),
             auxiliary_sphere_width=str(GRAPH_WIDTH),sphere_aperture=str(CAP),
             signed_ball_radius=str(RADIUS))
    (out/'summary.json').write_text(json.dumps(row,indent=2)+'\n')
    print('ENTIRE_TWO_ISOMETRIC_RIBBONS_AND_TRUE_ROUND_CAP',json.dumps(row),flush=True)

if __name__=='__main__':
    main(Path(sys.argv[3]))

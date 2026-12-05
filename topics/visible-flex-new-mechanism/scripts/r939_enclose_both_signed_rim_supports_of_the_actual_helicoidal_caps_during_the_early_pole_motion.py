"""Bound signed cap supports on their true rims throughout the early pole motion."""
import json
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np
from flint import arb,ctx
from r939_bound_the_distance_between_the_two_entire_moving_helicoidal_caps_from_their_early_pole_normals_and_the_prescribed_pole_chord import (
    caps, cross, dot, exact, norm, rational,
)


ctx.prec=160
zero=arb(0)
one=arb(1)


def span(a,b):
    return a.union(b)


def vecsum(a,b,sign=1):
    return [v+sign*w for v,w in zip(a,b)]


def rotate(v,w,cos_t,sin_t):
    perpendicular=cross(w,v)
    along=dot(w,v)*(1-cos_t)
    return [cos_t*x+sin_t*y+along*z for x,y,z in zip(v,perpendicular,w)]


def native_ray(v,rotation,quat,phase):
    r=list(map(exact,rotation))
    if any(rotation):
        mag=norm(r)
        v=rotate(v,[x/mag for x in r],mag.cos(),-mag.sin())
    q=list(map(exact,quat))
    scale=norm(q)
    a=[-x/scale for x in q[:3]]
    w=q[3]/scale
    b=cross(a,v)
    c=cross(a,b)
    v=[x+2*(w*y+z) for x,y,z in zip(v,b,c)]
    C,S=phase.cos(),phase.sin()
    return [C*v[0]+S*v[1],-S*v[0]+C*v[1],v[2]]


def tilt(vec,alpha,beta):
    x,y,z=vec
    A,B=alpha.cos(),alpha.sin()
    C,D=beta.cos(),beta.sin()
    zp=B*y+A*z
    return [C*x+D*zp,A*y-B*z,-D*x+C*zp]


def slope(x,h,p,S):
    sn,cs=x.sin(),x.cos()
    A=S*cs
    root=(A**2-p**2).sqrt()
    rad=h*root
    rp=-S**2*h*sn*cs/root
    j=(S**2-rp**2).sqrt()
    ax=root*j/A
    turn=-p*h*ax/(rad**2)
    return A,rad,rp,j,ax,turn


def field(vec,h,p,S,parts):
    vx,vy,vz=vec
    if not vz>0:
        raise ValueError("a rim direction crossed the longitude chart")
    x=vx.asin()
    v=(vy/vz).atan()
    A,rad,rp,j,ax,turn=slope(x,h,p,S)
    zz,phi=zero,zero
    for cell in range(parts):
        xp=x*span(arb(cell)/parts,arb(cell+1)/parts)
        *unused,az,ap=slope(xp,h,p,S)
        zz+=az
        phi+=ap
    phase=v/h+x*phi/parts
    sin,cos=phase.sin(),phase.cos()
    Y=[x*zz/parts+p*v,rad*sin,rad*cos-h*(S**2-p**2).sqrt()]
    U=[ax/S,(rp*sin+rad*turn*cos)/S,(rp*cos-rad*turn*sin)/S]
    V=[p/A,rad*cos/(h*A),-rad*sin/(h*A)]
    N=[-rad*rp/(h*S*A),j*sin/S+p*rp*cos/(S*A),j*cos/S-p*rp*sin/(S*A)]
    return Y,[U,V,N]


def solve(cfg,out):
    donor=caps.offsets.Donors(cfg)
    with np.load('spindle/input/movie-0.npz') as z,np.load('spindle/new/family-0-controls.npz') as cb:
        coeff=cb['coefficients'][:24].reshape(2,3,4)
        C=[list(map(exact,z[f'C_{i}'][0])) for i in range(2)]
        gap=vecsum(C[1],C[0],-1)
        d0=norm(gap)
        directions=[]
        initial_h=[]
        for side in range(2):
            h,ph,yaw=z[f'h_phase_yaw_{side}'][0]
            initial_h.append(span(exact(h)+exact(coeff[side,0,3]),exact(donor.cap.h[side])))
            phase=span(exact(ph)+exact(yaw),exact(ph+yaw))
            ray=[(1-2*side)*a/d0 for a in gap]
            directions.append(native_ray(ray,coeff[side,0,:3],z[f'quat_{side}'][0],phase))
    with np.load('before/offset-world-1/new-spindle-0.npz') as z:
        tilt_coeff=z['coef'].reshape(3,2,2,2)
    with open('cap-balls/summary.json') as f:
        saved=json.load(f)
    S=rational(Fraction(*map(int,saved['sphere_radius'])))
    cut=rational(Fraction(*map(int,saved['retained_cut'])))
    L=S*cut
    B=max(rational(Fraction(*map(int,b['B']))).upper() for pair in saved['disks'] for b in pair)
    r=rational(Fraction(716,1000))
    join=exact(cfg['design_join_end'])
    fin=exact(cfg['terminal_pole_gap'])
    stop=arb(27)/1000
    fs=list(map(exact,donor.initial))
    xy,spin=norm(fs[:2]),norm(fs[2:5])
    M=donor.history['northern_frames'][0]
    old_rotation_error=norm([exact(M[i,j])-int(i==j) for i in range(3) for j in range(3)])
    # Polar projection is the nearest proper rotation in Frobenius norm near I.
    if not old_rotation_error<arb(1)/100:
        raise ValueError("the northern initial registration requires its full rotation")
    old_angle=2*(old_rotation_error/arb(2).sqrt()).asin()
    ntime,nangle,parts=cfg['rim_enclosures']
    pts=[(cut.sin()*(2*arb.pi()*i/nangle).cos(),cut.sin()*(2*arb.pi()*i/nangle).sin(),cut.cos()) for i in range(nangle)]
    angle_cost=S*cut.sin()*arb.pi()/nangle
    plans=cfg['screw_plans']
    end_h=[span(exact(min(x[0][s] for x in plans)),exact(max(x[0][s] for x in plans))) for s in range(2)]
    end_p=[S*span(exact(min(x[1][s] for x in plans)),exact(max(x[1][s] for x in plans))) for s in range(2)]
    clock=donor.history['clock']
    pose=donor.history['pose']
    report={'times':ntime,'angles':nangle,'quadrature_cells':parts,'early':[]}
    def save():
        (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    for it in range(ntime):
        t0=stop*it/ntime
        t1=stop*(it+1)/ntime
        t=span(t0,t1)
        def blend(x):
            y=x/join
            return y**3*(10-15*y+6*y**2)
        q=span(blend(t0),blend(t1))
        a=t**2*(3-2*t)
        delta=(fin-d0)*t
        angular=(delta*xy/d0).atan()+(q/(1-q)).asin()
        supports=[]
        cones=[]
        witnesses=[]
        for side in range(2):
            # Enclose the piecewise convex pose interpolant. Reusing all stored values is safe.
            pb=span(exact(min(pose[:,5+side])),exact(max(pose[:,5+side])))
            hbase=initial_h[side]+(1-q)*delta*fs[5+side]+q*pb
            h=(1-a)*hbase+a*end_h[side]
            hold=(1-a)*hbase+a*exact(cfg['h_targets'][0][side])
            p=a*end_p[side]
            tw=[t**2,4*t**2*(1-t),16*t**2*(1-t)**2]
            alpha,beta=[sum(w*exact(tilt_coeff[k,side,0,j]) for k,w in enumerate(tw)) for j in range(2)]
            ray=directions[side]
            change=angular+(delta*spin+arb.pi()*q+old_angle if side else zero)
            pole=tilt((zero,zero,one),alpha,beta)
            _,F0=field(pole,hold,zero,S,parts)
            Yp,F1=field(pole,h,p,S,parts)
            cosine=abs(dot(ray,F0[2]))
            cone=cosine.acos()-change-B*L
            if not cone>0:
                raise ValueError(f"cannot restrict the physical extrema to the rim at {it}, {side}, {cone}")
            cones.append(str(cone.lower()))
            local=[sum(dot(ray,F0[j])*F1[j][k] for j in range(3)) for k in range(3)]
            maxima=[arb(-100) for _ in range(3)]
            addresses=[None]*3
            for j,pt in enumerate(pts):
                Y,F=field(tilt(pt,alpha,beta),h,p,S,parts)
                u=dot(local,vecsum(Y,Yp,-1))
                y=r*dot(local,F[2])
                for k,hj in enumerate((u,u+y,u-y)):
                    if hj.upper()>maxima[k]:
                        maxima[k]=hj.upper()
                        addresses[k]=j
            supports.append([v+(L+(r if k else zero))*change+(1+(r*B if k else zero))*angle_cost for k,v in enumerate(maxima)])
            witnesses.append(addresses)
        clearance=[(d0+(fin-d0)*t0-supports[i][k]-supports[1-i][0]).lower() for i in range(2) for k in (1,2)]
        report['early'].append({'t_upper':str(t1),'center_to_opposite_surface':list(map(str,clearance)),'normal_cone_margins':cones,
                                'pole_relative_supports':[[str(v.upper()) for v in a] for a in supports],'outer_addresses':witnesses})
        save()
    vals=[arb(v) for row in report['early'] for v in row['center_to_opposite_surface']]
    m=min(v.lower() for v in vals)
    report.update(minimum_center_to_opposite_surface=str(m),passes_0716=bool(m>r),northern_base_angle_uncertainty=str(old_angle))
    save()
    print('EARLY_REAL_RIM_SUPPORT',json.dumps({k:v for k,v in report.items() if k!='early'}),flush=True)


if __name__=='__main__':
    solve(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))

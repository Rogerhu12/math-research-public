"""Certify ordered normal balls between the two enlarged helicoidal cap donors at early times."""
import json
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np
from flint import arb
from r939_enclose_both_signed_rim_supports_of_the_actual_helicoidal_caps_during_the_early_pole_motion import (
    caps, dot, exact, field, native_ray, norm, one, rational, span, tilt, vecsum, zero,
)


def upper_min(*bounds):
    return min(x.upper() for x in bounds)


def annular_support(ray, heading_error, alpha, beta, h, p, S, cut, stop_radius, B, r, parts, rim_only):
    """Enclose the three supports on the genuine new outer material, without redoing the old aperture."""
    nangle=384
    nradial=1 if rim_only else 5
    polar=tilt((zero,zero,one),alpha,beta)
    Yp,_=field(polar,h,p,S,parts)
    maxima=[arb(-100)]*3
    for j in range(nradial):
        width=zero if rim_only else (stop_radius-cut)/nradial
        rho=stop_radius if rim_only else cut+(j+arb(1)/2)*width
        sn,cs=rho.sin(),rho.cos()
        angle_cost=S*(width/2+sn*arb.pi()/nangle)
        circle=[arb(-100)]*3
        for k in range(nangle):
            angle=2*arb.pi()*k/nangle
            Y,frame=field(tilt((sn*angle.cos(),sn*angle.sin(),cs),alpha,beta),h,p,S,parts)
            y=dot(ray,vecsum(Y,Yp,-1))
            z=r*dot(ray,frame[2])
            for i,value in enumerate((y,y+z,y-z)):
                circle[i]=max(circle[i],value.upper())
        for i,value in enumerate(circle):
            radius=r if i else zero
            overhead=(1+radius*B)*angle_cost+(S*stop_radius+radius)*heading_error
            maxima[i]=max(maxima[i],(value+overhead).upper())
    return maxima,nangle*nradial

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
    r=rational(Fraction(718,1000))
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
    old=json.loads(Path('old/summary.json').read_text())
    late=json.loads(Path('broad/summary.json').read_text())['late']
    beta_cap=list(map(exact,late['hard_beta']))
    bound=[arb(b).upper() for b in late['B']]
    polar_radius=[arb(x).upper() for x in late['center_radius']]
    last_time=arb(late['early_time_remaining']).upper()
    if not last_time < stop or old['times']!=ntime:
        raise ValueError("earlier time cover does not include the new threshold")
    plan=cfg['screw_plans'][3]
    end_h=list(map(exact,plan[0]))
    end_p=[S*exact(x) for x in plan[1]]
    pose=donor.history['pose']
    report=dict(early=[],new_spatial_evaluations=0,late=late)
    def save():
        (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    for it,previous in enumerate(old['early']):
        t0=stop*it/ntime
        if t0>last_time:break
        t1=stop*(it+1)/ntime
        if not abs(arb(previous['t_upper'])-t1)<arb('1e-40'):
            raise ValueError("the retained time cells do not match")
        t=span(t0,t1)
        def blend(x):
            y=x/join
            return y**3*(10-15*y+6*y**2)
        q=span(blend(t0),blend(t1))
        a=t**2*(3-2*t)
        delta=(fin-d0)*t
        angular=(delta*xy/d0).atan()+(q/(1-q)).asin()
        base_supports=[[arb(v).upper()+(arb(1)/500 if k else zero) for k,v in enumerate(row)]
                       for row in previous['pole_relative_supports']]
        supports=[]
        for side in range(2):
            dL=S*(beta_cap[side]-cut)
            supports.append([upper_min(base_supports[side][k]+dL*(1+(r if k else zero)*bound[side]),
                                       polar_radius[side] if k else S*beta_cap[side]) for k in range(3)])
        dmin=d0+(fin-d0)*t0
        def gaps():
            return [(dmin-supports[i][k]-supports[1-i][0]).lower() for i in range(2) for k in (1,2)]
        before=gaps()
        methods=['projected old rim','projected old rim']
        spatial=0
        if min(before)<=r:
            for side in range(2):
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
                _,F1=field(pole,h,p,S,parts)
                cone=abs(dot(ray,F0[2])).acos()-change-bound[side]*S*beta_cap[side]
                rim_only=cone>0
                local=[sum(dot(ray,F0[j])*F1[j][k] for j in range(3)) for k in range(3)]
                extra,count=annular_support(local,change,alpha,beta,h,p,S,cut,beta_cap[side],
                                             bound[side],r,parts,rim_only)
                spatial+=count
                for k in range(3):
                    full=extra[k] if rim_only else max(extra[k],base_supports[side][k])
                    supports[side][k]=upper_min(supports[side][k],full)
                methods[side]='larger exterior rim' if rim_only else 'outer annulus and saved interior'
        after=gaps()
        report['new_spatial_evaluations']+=spatial
        report['early'].append(dict(time_upper=str(t1),methods=methods,before=list(map(str,before)),
                                    after=list(map(str,after)),new_material_sites=spatial,
                                    supports=[[str(x) for x in v] for v in supports]))
        save()
    rows=report['early']
    low=min(arb(x).lower() for row in rows for x in row['after'])
    pre=min(arb(x).lower() for row in rows for x in row['before'])
    report.update(early_lower=str(low),before_lower=str(pre),passes=bool(low>r),last_box=rows[-1]['time_upper'])
    save()
    print('ENLARGED_HARD_DISKS',json.dumps({k:v for k,v in report.items() if k not in ('late','early')}),flush=True)
    print('NEW_DISK_CLEARANCES',json.dumps([(j,v['methods'],[str(arb(w).lower()) for w in v['after']]) for j,v in enumerate(rows)]),flush=True)


if __name__=='__main__':
    solve(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))

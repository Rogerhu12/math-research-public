"""A changed static exterior on the same clamped collar; one pencil per distinct moving input."""
import json
import sys
from pathlib import Path

import numpy as np
import closed
import inclined
import marks


def varied_arrays(f,db,de,shell_count,nu):
    X=f['initial'].copy();Y=f['terminal'].copy()
    u=np.tile(np.arange(nu)*2*np.pi/nu,shell_count//nu)
    d=np.c_[de+db*np.cos(u),db*np.sin(u),0*u]
    X[:shell_count]+=d;Y[:shell_count]+=d
    return X,Y


def diameter(body,L,Lh):
    # Keep all non-shell support rows fixed when only the outer edge changes.
    Du=body.upper_D(np.pi/2,L,Lh)
    return Du


def tail_gates(body,p):
    L=p['length'];Lh=p['horizontal']
    mp=marks.path_gate(body,L,Lh,p)
    if mp['excess']>=0:return None
    cap,_=body.hardware(np.pi/2,L+p['dz'],Lh,p['phase'],p['yaw'])
    rmin=(body.cfg['shell_radius']+body.cfg['outer_roll'])/5
    return dict(paths=mp,unit_moment=body.angular_moment(np.pi/2,L,Lh,cap,1.),
                necessary_moment=body.angular_moment(np.pi/2,L,Lh,cap,rmin),
                reach_clearance=body.tube(np.pi/2,np.pi/2,L,L+p['dz'],Lh))


def run(cfg,prior,out):
    out.mkdir(exist_ok=True,parents=True)
    old=cfg['shape'];old['initial_angles']=[np.pi/2];old['terminal_angles']=[np.pi/2]
    ini=inclined.Sphere(old,inclined.collar())
    arch=json.loads(next(prior.rglob('marks.json')).read_text())
    shortlist=sorted([(j,w) for j,w in enumerate(arch) if 'lower' in w and w['path']['excess']<0],
                     key=lambda a:a[1]['needed']-a[1]['lower'])[:cfg['parents']]
    raw=[];winners=[];moving={};n=0;shape_idx=0
    for b in cfg['shell_radii']:
        for gap in cfg['rim_gaps']:
            co=dict(old,shell_radius=b,shell_offset=b-ini.r0-gap)
            body=inclined.Sphere(co,ini.collar)
            if co['shell_offset']<=0 or abs(b-co['shell_offset']-body.r0-gap)>2e-13:raise ValueError('new rim')
            for j,w in shortlist:
                p=w['pose'];L=p['length'];Lh=p['horizontal']
                Du=diameter(body,L,Lh)
                row=dict(index=n,parent=j,b=b,offset=co['shell_offset'],rim_gap=gap,actual_Dupper=Du,
                         old_lower=w['lower'],length=L,horizontal=Lh,proposed_pose=p)
                n+=1
                if Du>=10:
                    raw.append(row);continue
                check=tail_gates(body,p);row['geometry']=check
                if check is None or min(check['reach_clearance'],-check['necessary_moment'])<=0:
                    raw.append(row);continue
                oldf=np.load(next(prior.rglob(f'full-hard-marks-{j}.npz')))
                X,Y=varied_arrays(oldf,b-old['shell_radius'],co['shell_offset']-old['shell_offset'],53*144,144)
                lo,active=oldf['weights'],oldf['active']
                warm=marks.fit(X[active],Y[active],lo)[0]**.5
                # Terminal diameter is measured on the changed hard set.
                fixed=X[:53*144:18]
                upper=Y[53*144::18]
                d1=max(float(np.max(np.linalg.norm(fixed-u,axis=1))) for u in upper)
                haus=(d1-Du)/2
                row.update(warm_weight_lower=warm,new_hard_diameter_Hausdorff=haus)
                if haus<=.001:raw.append(row);continue
                lo2,up,count,Q,shift=marks.maximize(X,Y,Du,shape_idx,out)
                if lo2<warm:lo2=warm
                row.update(lower=lo2,finite_rigid_upper=up,active=count,marked_model=shape_idx,
                           margin=lo2-.3*Du)
                shape_idx+=1
                if lo2>.3*Du:
                    winners.append(row)
                    key=(p['horizontal'],p['length'])
                    if key not in moving:moving[key]=p
                raw.append(row)
                print('CHANGED_SHELL_HARD_AND_BVP_GATE',json.dumps(row),flush=True)
            (out/'changed.json').write_text(json.dumps(dict(cases=raw,winners=winners),indent=1)+'\n')
    # The change is on the clamped portion. The distributed lower and upper
    # operators are shared exactly between shells attached to the same
    # moving annulus. All complete-sphere g and diameter labels stay distinct.
    pencils=marks.complete_pencils(ini,list(moving.values()),cfg,out)
    (out/'complete.json').write_text(json.dumps(dict(winners=winners,pencils=pencils,
                               counts=[len(raw),len(winners),len(moving)]),indent=1)+'\n')
    print('CHANGED_EXTERIOR_TOTAL',len(raw),len(winners),len(moving),len(pencils),flush=True)


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))

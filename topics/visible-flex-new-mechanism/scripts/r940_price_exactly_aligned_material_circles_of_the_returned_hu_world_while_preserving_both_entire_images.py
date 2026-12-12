"""Rotate whole material circles of a real Hu cap and evaluate only exact registered pairs at every sampled time."""
from pathlib import Path
import json
import sys

import numpy as np
from scipy.optimize import brentq

import r940_correct_all_registered_hu_time_sections_with_independent_cartesian_cap_fields_after_the_true_pose_fit as fitted

disks=fitted.disks
old=fitted.old
angular=fitted.angular


def recover(parent,make,radius):
    path=next(parent.rglob('independent-time-cartesian-hu-field-coefficients-and-their-shared-initial-metric.json'))
    report=json.loads(path.read_text())
    if not report['independent']:raise ValueError('the full independent Cartesian Hu fields are required')
    world,tags,knots,ancestor=fitted.restore(parent,make,radius)
    which=min(report['independent'],key=lambda o:o['merit']);co=np.array(which['coefficients'])
    R=json.loads(next(parent.rglob('hu-signed-rigid-witness-and-full-shape-on-the-attained-angular-world.json')).read_text())
    candidates=R['independent']
    def geometry(v):
        p=angular.peaks(v['sections']);return max(p['focal'],p['ordinary'],p['opposite'],p['rim'])
    regular=min(candidates,key=geometry)
    if geometry(regular)<geometry(which):
        raw,tags,knots,_=old.recover(parent,make,radius);p=R['fields'];cc=regular['coefficients']
        def earlier(n,nu,r,times):
            Z,r=raw(n,nu,r,times,R['initial_gain'])
            for t,z in Z.items():Z[t]=old.build(z,r,nu,t,p,cc)
            return Z,r
        row=dict(regular);row['merit']=geometry(regular);row['type']='returned lower-curvature physical world'
        return earlier,tags,knots,row
    which=dict(which);which['type']='returned independent-time physical world'
    def scene(n,nu,r,times):
        Z,r=world(n,nu,r,times);basis=fitted.basis(r,nu)
        for t,z in Z.items():Z[t]=fitted.registered_world(z,basis,t,co)
        return Z,r
    return scene,tags,knots,which


def cubic(x):
    return x**3*(10-15*x+6*x*x)


def taper(r,lo,hi):
    x=np.clip((r-lo)/(hi-lo),0.,1.)
    return 1.-cubic(x),-30*x*x*(1-x)**2/(hi-lo),-60*x*(1-x)*(1-2*x)/(hi-lo)**2


def stations(maxshift,lo,hi):
    roots=[lo,hi]
    for i in range(1,maxshift):
        u=brentq(lambda x:cubic(x)-(1-i/maxshift),0.,1.,xtol=3e-15)
        roots.append(lo+(hi-lo)*u)
    return roots


def true_rows(Y,Z0,r,nu,k,time,lo,hi):
    multiple=nu*k*time/64.
    if abs(multiple-round(multiple))>1e-10:raise ArithmeticError('time is not aligned')
    rate,dr,dd=taper(r,lo,hi);moves=multiple*rate;step=np.rint(moves).astype(int);good=abs(moves-step)<2e-9
    i=np.flatnonzero(good);theta=(np.arange(nu)[None,:]+step[i,None])%nu
    # Exact material shift in the continuous registration. At a regular transition
    # sample it is an integer grid offset; on the constant inner disk it is a rotation.
    z=Y.reshape(6,len(r),nu,3)[:,i[:,None],theta,:].copy()
    base=Z0.reshape(6,len(r),nu,3)[:,i].reshape(6,-1,3)
    dp=(2*np.pi*k*time/64)*dr[i,None,None];dp2=(2*np.pi*k*time/64)*dd[i,None,None]
    z[3]+=2*dp*z[4]+dp**2*z[5]+dp2*z[2];z[4]+=dp*z[5];z[1]+=dp*z[2]
    return z.reshape(6,-1,3),base,r[i],float(np.max(abs(moves[i]-step[i])))


def inspect(z,ref,r,nu,flag,rad,full):
    return disks.measures(z,ref,r,nu,rad,flag,full)


def run(settings,parent,make,geom,saved):
    radius=settings['tube'];flag=settings['flag'];world,tags,knots,previous=recover(parent,make,radius)
    centers=np.asarray([x[0] for x in tags]);common=np.r_[saved,centers,np.array(settings['Plate'].SPANS).ravel(),np.linspace(.0012,1.059,83)]
    candidates=[(k,a,b) for k in (-16,-10,-6,-3,3,6,10,16) for a,b in ((.14,1.045),(.30,1.035),(.48,1.035))]
    sites=np.unique(np.r_[common,[v for k,a,b in candidates for v in stations(abs(k),a,b)]])
    Z,r=world(137,64,sites,np.array([0.,1.]));report={'source':previous['merit'],'physical_world':previous['type'],'terminal':[],'independent':[]}
    dest=settings['out']/'exactly-aligned-material-orbits-and-all-signed-poses-of-the-hu-cap.json'
    def save():
        path=dest.with_suffix('.partial');path.write_text(json.dumps(report,separators=(',',':')));path.replace(dest)
    for k,a,b in [(0,.14,1.045),*candidates]:
        z,ref,rr,check=true_rows(Z[1.],Z[0.],r,64,k,1.,a,b)
        data=inspect(z,ref,rr,64,flag,radius,True)
        report['terminal'].append(dict(parameters=[k,a,b],row=data,radii=len(rr),alignment=check));save()
        print('TRUE ALIGNED MATERIAL HU TERMINAL',k,a,b,data['gram'],data['signed'],flush=True)
    del Z
    nonzero=report['terminal'][1:];target=.810777
    passing=[u for u in nonzero if min(u['row']['signed'])>target+.0002]
    chosen=[min(nonzero,key=lambda v:v['row']['gram']),max(nonzero,key=lambda v:min(v['row']['signed']))]
    if passing:chosen.append(min(passing,key=lambda v:v['row']['gram']))
    picked=list(dict.fromkeys(tuple(s['parameters']) for s in chosen))
    for k,a,b in picked:
        nu=192;steps=abs(k)*(nu//64)
        ghosts=[max(previous['sections'],key=lambda row:row[v])['t'] for v in ('gram','focal','ordinary','opposite','rim')]
        times=np.unique(np.rint(steps*np.r_[0.,1.,np.linspace(0.,1.,9),ghosts]).astype(int))/steps
        extra=[v for t in times for v in stations(int(round(t*steps)),a,b)]
        rt=np.unique(np.r_[common,extra,np.linspace(.00108,1.059,99)])
        Z,r=world(203,nu,rt,times)
        rows=[];pose=[]
        for t in times:
            z,ref,rr,check=true_rows(Z[t],Z[0.],r,nu,k,t,a,b)
            v=inspect(z,ref,rr,nu,flag,radius,t==1.)
            v.update(t=float(t),alignment=check,radial_count=len(rr),max_radial_gap=float(np.max(np.diff(rr))))
            rows.append(v)
            if t==1.:
                x,y=old.shared.marks(ref[0],z[0])
                pose=[old.whole_pose.evaluate(x,y,j) for j in (1,-1)]
        report['independent'].append(dict(parameters=[k,a,b],rows=rows,poses=pose));save()
        print('INDEPENDENT EXACTLY ALIGNED HU MATERIAL CLOCK',k,a,b,angular.peaks(rows),rows[-1]['signed'],
              [(s['grid_upper'],s['decision']) for s in pose],max(v['alignment'] for v in rows),flush=True)
    return report


if __name__=='__main__':
    p=Path(sys.argv[-1])
    def start(c):
        c['capture_complete_material_jets']=True
        return disks.actual.run(c,p,continuation=run)
    disks.actual.world.main(sys.argv[1:-1],experiment=start)

"""Build initial positive Gauss area on the attained Hu world without moving its two signed material witnesses."""
from pathlib import Path
from fractions import Fraction
import json
import sys

import numpy as np

import r940_price_exactly_aligned_material_circles_of_the_returned_hu_world_while_preserving_both_entire_images as aligned
import r940_differentiate_the_actual_positive_gauss_area_and_the_full_angular_hu_rolling_support_budget as areas

disks=aligned.disks
angular=aligned.angular
shared=aligned.old.shared


def cartesian(r,nu):
    a=2*np.pi*np.arange(nu)/nu;e=np.c_[np.cos(a),np.sin(a)];b=e[:,::-1]*np.array([-1.,1.])
    rr=r[:,None,None];e=np.broadcast_to(e,(len(r),nu,2));b=np.broadcast_to(b,e.shape)
    return np.stack((rr*e,e,rr*b,np.zeros_like(e),b,-rr*e)).reshape(6,-1,2)


def quadratic(P,center,M):
    p=P[0]-center;g=p@M;s=np.sum(p*g,axis=1);i=np.flatnonzero(s<1.)
    W=P[:,i];d=g[i];u=np.maximum(1-s[i],0.);ds=2*np.einsum('kpi,pi->kp',W[1:3],d)
    dd=2*np.einsum('kpi,pi->kp',W[3:],d)
    for row,(a,b) in enumerate(((1,1),(1,2),(2,2))):
        dd[row]+=2*np.einsum('pi,ij,pj->p',W[a],M,W[b])
    z=np.empty((6,len(i)));z[0]=u**4;z[1:3]=-4*u**3*ds
    z[3:]=-4*u**3*dd+12*u**2*np.stack((ds[0]**2,ds[0]*ds[1],ds[1]**2))
    return i,z


def prices(y,r,flag):
    T,invT,N,J=areas.normal_data(y,flag);g=T@T.swapaxes(1,2)
    W=np.linalg.inv(np.linalg.cholesky(g));B=np.einsum('qpi,pi->pq',y[3:],N)[:,[0,1,1,2]].reshape(-1,2,2)
    eig=np.linalg.eigvalsh(W@B@W.swapaxes(1,2));pos=np.maximum(0.,eig[:,0])*np.maximum(0.,eig[:,1])*J
    return pos,r*np.max(abs(eig),axis=1),N,eig


def propose(z,r,nu,rad,flag,marks):
    P=cartesian(r,nu);density,focal,N,eig=prices(z,rad,flag)
    diff=np.diff(r,prepend=r[0],append=r[-1]);quadr=np.repeat((diff[1:]+diff[:-1])*np.pi/nu,nu)
    ids=sorted(set(i*nu+j for i in np.linspace(0,len(r)-1,min(len(r),28),dtype=int) for j in range(0,nu,max(1,nu//24))))
    options=[]
    for i in ids:
        ir,iu=divmod(i,nu);rr=r[ir];th=iu*2*np.pi/nu
        if not .11<rr<.99:continue
        A=np.stack((np.cos(th)*z[1,i]-np.sin(th)*z[2,i]/rr,np.sin(th)*z[1,i]+np.cos(th)*z[2,i]/rr))
        C=A@A.T;mn=np.linalg.eigvalsh(C)[0]
        for physical_radius in (.085,.14,.20,.255):
            h=physical_radius/np.sqrt(mn)*(1+1e-8)+1e-10;center=P[0,i]
            if h>=min(rr-.015,1.042-rr) or (len(marks) and min(np.linalg.norm(marks-center,axis=1))<=h*1.025):continue
            M=C/physical_radius**2;ix,V=quadratic(P,center,M)
            if len(ix)<12:continue
            for gamma in (.75/rad,1.10/rad,1.65/rad):
                amp=-min(gamma*physical_radius**2/8,.0215)
                new=z[:,ix]+amp*V[:,:,None]*N[i]
                pos,pk,_,_=prices(new,rad,flag)
                gain=float(quadr[ix]@(pos-density[ix]));highest=float(pk.max());before=float(focal[ix].max())
                if gain<.0002 or highest>max(1.18,before+.05):continue
                options.append(dict(material=[float(rr),float(th)],center=center.tolist(),M=M.tolist(),h=float(h),normal=N[i].tolist(),
                                    amplitude=float(amp),gain=gain,focal=highest))
    options.sort(key=lambda q:q['gain'],reverse=True)
    chosen=[]
    for p in options:
        if all(np.linalg.norm(np.array(p['center'])-s['center'])>p['h']+s['h'] for s in chosen):
            chosen.append(p)
        if len(chosen)>=22:break
    return chosen


def certify_disks(fields,protected):
    Q=lambda v:Fraction.from_float(float(v))
    inner=Fraction(15,1000);outer=Fraction(1042,1000);amp=Fraction(22,1000)
    checked=[]
    for f in fields:
        c=list(map(Q,f['center']));h=Q(f['h']);m=[[Q(a) for a in row] for row in f['M']]
        tr0=m[0][0]-1/(h*h);tr1=m[1][1]-1/(h*h);off=(m[0][1]+m[1][0])/2
        if tr0<=0 or tr0*tr1<=off*off:raise ArithmeticError('material ellipse has no verified containing disk')
        if sum(a*a for a in c)<=(h+inner)**2 or sum(a*a for a in c)>=(outer-h)**2:raise ArithmeticError('material disk reaches a fixed collar')
        if Q(f['amplitude'])**2*sum(Q(a)**2 for a in f['normal'])>=amp**2:raise ArithmeticError('initial physical norm allowance')
        for p,k in checked:
            if sum((a-b)**2 for a,b in zip(c,p))<=(h+k)**2:raise ArithmeticError('overlapping material disks')
        for p in protected:
            if sum((c[i]-Q(p[i]))**2 for i in range(2))<=(h+Fraction(1,10**10))**2:raise ArithmeticError('protected material coordinate within disk')
        checked.append((c,h))
    return len(checked)


def change(Z,P,fields,t,end,gain):
    z=Z.copy();u=np.clip(t/end,0.,1.);clock=1-u*u*(3-2*u)
    if clock==0.:return z
    for f in fields:
        i,w=quadratic(P,np.array(f['center']),np.array(f['M']))
        z[:,i]+=gain*clock*f['amplitude']*w[:,:,None]*np.array(f['normal'])
    return z


def run(c,parent,make,geom,saved):
    rad=c['tube'];flag=c['flag'];world,tags,knots,prior=aligned.recover(parent,make,rad)
    result=json.loads(next(parent.rglob('exactly-aligned-material-orbits-and-all-signed-poses-of-the-hu-cap.json')).read_text())
    cases=result['independent'];passing=[u for u in cases if min(u['rows'][-1]['signed'])>.810777]
    def score(u):
        peak=angular.peaks(u['rows']);shortfall=max(0.,.810777-min(u['rows'][-1]['signed']))
        return peak['gram']+peak['focal']+.5*peak['ordinary']+18*shortfall
    case=min(passing or cases,key=score)
    k,a,b=case['parameters'];times=np.array([v['t'] for v in case['rows']]);nu=192;steps=abs(k)*3
    common=np.r_[saved,[x[0] for x in tags],np.array(c['Plate'].SPANS).ravel(),np.linspace(.0012,1.059,83)]
    extra=[v for t in times for v in aligned.stations(int(round(t*steps)),a,b)]
    rt=np.unique(np.r_[common,extra,np.linspace(.00108,1.059,99)])
    Z,r=world(203,nu,rt,times);P=cartesian(r,nu)
    Y,ref,rr,check=aligned.true_rows(Z[1.],Z[0.],r,nu,k,1.,a,b)
    x,y=shared.marks(ref[0],Y[0]);weights=[shared.make_weights(x,y,sg,96) for sg in (1,-1)]
    active=np.unique(np.concatenate([np.flatnonzero(w[:len(Y[0])]>0) for w in weights]))
    protect=cartesian(rr,nu)[0,active];fields=propose(Z[0.],r,nu,rad,flag,protect)
    verified=certify_disks(fields,protect)
    record=dict(material_clock=[k,a,b],original_signed=[shared.signed_rms(x,y,sg,w) for sg,w in zip((1,-1),weights)],
                protected_points=protect.tolist(),fields=fields,verified_disjoint_closed_disks=verified,independent=[])
    out=c['out']/'true-early-curvature-disks-and-protected-signed-hu-material-marks.json'
    def save():
        tmp=out.with_suffix('.partial');tmp.write_text(json.dumps(record,separators=(',',':')));tmp.replace(out)
    save()
    for gain,end in ((0.,.55),(.50,.55),(1.,.55),(1.,.85)):
        if gain>0. and not fields:break
        Z0=change(Z[0.],P,fields,0.,end,gain);rows=[]
        for t in times:
            z=change(Z[t],P,fields,t,end,gain)
            zz,fs,r2,er=aligned.true_rows(z,Z0,r,nu,k,t,a,b)
            row=disks.measures(zz,fs,r2,nu,rad,flag,t==1.);row['t']=float(t)
            if t==1.:
                xx,yy=shared.marks(fs[0],zz[0])
                row['same_weight_signed']=[shared.signed_rms(xx,yy,sg,w) for sg,w in zip((1,-1),weights)]
                if max(abs(np.asarray(row['same_weight_signed'])-record['original_signed']))>2.e-10:
                    raise ArithmeticError('a protected actual endpoint mark moved')
            rows.append(row)
        record['independent'].append(dict(gain=gain,end=end,sections=rows));save()
        print('TRUE HU DISJOINT POSITIVE-CURVATURE INITIAL PATCHES',len(fields),gain,end,angular.peaks(rows),rows[0]['positive_area'],
              rows[-1]['forced'],rows[-1]['same_weight_signed'],flush=True)
    return record


if __name__=='__main__':
    p=Path(sys.argv[-1])
    def start(c):
        c['capture_complete_material_jets']=True
        return disks.actual.run(c,p,continuation=run)
    disks.actual.world.main(sys.argv[1:-1],experiment=start)

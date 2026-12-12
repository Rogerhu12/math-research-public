"""Glue actual Hu material disks through a continuous path of positive planar Grams and normal curvature tensors."""
import json
import sys
from pathlib import Path

import numpy as np
import r940_select_continuous_rigid_poses_and_transition_profiles_for_the_returned_shared_hu_material_disks as pose

disks=pose.disks
import r940_interpolate_the_registered_first_and_second_forms_of_two_true_surface_disks_in_a_moving_orthonormal_frame as germ


def install(z,last,rr,nu,tags,L,cap,diagnostics=False):
    acoords=2*np.pi*np.arange(nu)/nu;R,TH=np.meshgrid(rr,acoords,indexing='ij')
    R=R.ravel();TH=TH.ravel();y=z.copy();core=np.zeros(len(R),bool);sat=0;error=0.
    for r,ang,h,k,phase,_ in tags:
        i=int(np.argmin(abs(rr-r)))*nu+int(round(nu*phase))%nu
        turn=np.angle(np.exp(1j*(TH-ang)))
        ids=np.flatnonzero(((R-r)/h)**2+(turn/k)**2<1.)
        if not len(ids):raise ArithmeticError('missing actual material template center')
        x=np.zeros((6,len(ids)));v=x.copy();x[0]=R[ids]-r;v[0]=turn[ids];x[1]=1.;v[2]=1.
        out,cm,n,err=germ.join(z[:,ids],last[:,ids],z[:,i],last[:,i],x,v,h,k,L,cap,True,diagnostics)
        y[:,ids]=out;core[ids]|=cm;sat+=n;error=max(error,err)
    return y,core,sat,error


def run(c,parent,make,geometry,rs):
    prevfile='continuous-hu-patch-poses-and-transition-coefficients-of-the-new-initial-metric.json'
    previous=json.loads(next(parent.rglob(prevfile)).read_text())
    positive=[q for q in previous['independent'] if 0.<q['strength']<1.]
    if not positive:raise ValueError('the real finite copy fields have not been priced')
    chosen=min(positive,key=lambda q:max(max(a[k] for k in ('focal','ordinary','opposite','rim')) for a in q['sections']))
    rad=c['tube'];flag=c['flag'];tags=previous['patches'];cap=.176
    physical,old,knot,_=disks.chord.restore_saved(parent,make)
    ranges=np.array(c['Plate'].SPANS).ravel()
    center=np.asarray([a[0] for a in tags])
    tt=np.unique(np.r_[previous['times'],knot,.39*knot[:-1]+.61*knot[1:]])
    hist=dict(previous_gain=chosen['gain'],previous_strength=chosen['strength'],patches=tags,cap=cap,
              material_clock=previous['literal_material_clock'],independent=[],fd=[])
    out=c['out']/'slow-logarithmic-full-gram-and-shape-operator-transitions-of-the-actual-hu-cap.json'
    def save():
        temp=out.with_suffix('.partial');temp.write_text(json.dumps(hist,separators=(',',':')));temp.replace(out)
    def world(n,nu,x,times):
        data=physical(n,nu,x,times,rad);x=data[0.][1].radii
        basis=disks.phase_jet(*map(np.asarray,previous['literal_material_clock']),x)
        bank={t:disks.complete(u[1],t,old,basis) for t,u in data.items()}
        _,templates=disks.install({1.:bank[1.]},x,nu,tags,previous['template_cap'])
        for t,z in bank.items():
            Y=pose.new_world(z,templates,previous,chosen['gain'],t)
            bank[t]=z+chosen['strength']*(Y-z)
        return bank,x
    # Test an off-center transition on a true angle already contained in both grids.
    r,a,h,k,p,_=tags[0];test=r+.52*h;eps=2.1e-5
    radials=np.unique(np.r_[rs,center,ranges,test+np.arange(-2,3)*eps])
    check,x=world(181,128,radials,[0.,.5,1.]);ang=int(round(128*p))%128
    idx=[int(np.argmin(abs(x-test-j*eps)))*128+ang for j in range(-2,3)]
    for t,z in check.items():
        y,_,_,error=install(z,check[1.],x,128,tags,1.4,cap,True);v=y[0,idx]
        dr=(v[0]-8*v[1]+8*v[3]-v[4])/(12*eps)
        dd=(-v[0]+16*v[1]-30*v[2]+16*v[3]-v[4])/(12*eps*eps)
        den=lambda q:1.+np.linalg.norm(q)
        err=[float(np.linalg.norm(dr-y[1,idx[2]])/den(y[1,idx[2]])),float(np.linalg.norm(dd-y[3,idx[2]])/den(y[3,idx[2]])),error]
        hist['fd'].append(dict(t=t,radial=test,errors=err));save()
        if err[0]>.004 or err[1]>.018 or err[2]>1.e-11:raise ArithmeticError(('slow true registered transition',err))
    del check
    x=np.unique(np.r_[rs,center,ranges,np.linspace(.00112,1.059,93),np.concatenate([z[0]+z[2]*np.array([-.47,-.19,.13,.45]) for z in tags])])
    bank,x=world(193,192,x,tt)
    # Each nonzero width is a different fixed physical world.
    for L in (None,.85,1.45,2.3,3.4):
        if L is None:apply=lambda z:(z,np.zeros(z.shape[1],bool),0,0.)
        else:apply=lambda z:install(z,bank[1.],x,192,tags,L,cap)
        ref,core,_,_=apply(bank[0.]);T=ref[1:3,core].transpose(1,0,2);G=T@T.swapaxes(1,2);sections=[]
        for t in tt:
            y,cm,sat,err=apply(bank[t]);m=disks.measures(y,ref,x,192,rad,flag,t==1.)
            A=y[1:3,cm].transpose(1,0,2)
            exact=0. if not len(A) else float(abs(A@A.swapaxes(1,2)-G).max())
            if exact>8.e-9:raise ArithmeticError(('material core changed',exact))
            m.update(t=float(t),core_gram=exact,core_stations=int(cm.sum()),saturated=sat);sections.append(m)
        hist['independent'].append(dict(log_length=L,sections=sections));save()
        print('INDEPENDENT HU METRIC AND CURVATURE TENSOR TRANSITION',L,
              {k:max(s[k] for s in sections) for k in ('gram','focal','ordinary','opposite','rim','forced','core_gram')},
              sections[0]['core_stations'],sections[0]['positive_area'],sections[-1]['signed'],flush=True)


if __name__=='__main__':
    parent=Path(sys.argv[-1])
    def start(c):
        c['capture_complete_material_jets']=True
        return disks.actual.run(c,parent,continuation=run)
    disks.actual.world.main(sys.argv[1:-1],experiment=start)

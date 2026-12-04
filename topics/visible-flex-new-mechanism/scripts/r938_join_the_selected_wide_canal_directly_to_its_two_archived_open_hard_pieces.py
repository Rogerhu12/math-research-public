"""Read the two open hard pieces, change the selected canal only in their collars, and evaluate the one resulting surface."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import numpy as np
import r938_restore_two_open_wide_donor_collars_through_the_same_tangent_plane_on_the_selected_canal as join

paid=join.paid
geom=paid.geom

def old_labels(parent,rows):
    second=parent.world;first=second.world;raw=first.world
    side,_,x,u0,a=rows[:,:5].T
    def invert(f,target,lo,hi):
        for _ in range(46):
            t=(lo+hi)/2;below=f(t)<target
            lo=np.where(below,t,lo);hi=np.where(below,hi,t)
        return (lo+hi)/2
    angle=lambda w:geom.linear_material(raw,x,w)[0]
    a=a+2*np.pi*np.rint((angle(u0)-a)/(2*np.pi))
    w=invert(angle,a,u0-2*np.pi,u0+2*np.pi)
    h=first.angle_width
    t0=x*(1-x)**3*np.exp(-x/h);t1=(x-1)*x**3*np.exp(-(1-x)/h)
    u1=invert(lambda t:t+t0*first.twist[0](t)+t1*first.twist[1](t),w,w-2*np.pi,w+2*np.pi)
    b0,b1=[f(u1) for f in first.speed]
    def speed(s):
        m=s*(1-s);return (s*s+b0*m)/(1+(b0+b1-2)*m)
    zero=np.zeros_like(x);one=zero+1
    v=invert(speed,x,zero,one)
    def z(s,h):
        q=np.minimum(1.,s/h);return q*q*(1-q)**4*h*h/2
    h0,h1=second.width
    d0=z(v,h0);d1=z(1-v,h1)
    u2=invert(lambda t:t+d0*second.angular[0](t)+d1*second.angular[1](t),u1,u1-2*np.pi,u1+2*np.pi)
    d0=second.radial[0](u2);d1=second.radial[1](u2)
    s2=invert(lambda t:t+z(t,h0)*d0+z(1-t,h1)*d1,v,zero,one)
    y=parent.radial.value(s2,u2,0,0);u=parent.theta.value(y,u2,0,0)
    return y,u

def six_at(field,x,u):
    return np.concatenate([field(x[i:i+96],u[i:i+96]) for i in range(0,len(x),96)],axis=1)

def measures(f):
    X,T,U,A,M,D=f
    cross=np.cross(U,T);area=geom.norm(cross);N=geom.unit(cross)
    e=paid.S.dot(T,T);g=paid.S.dot(U,U);b=paid.S.dot(T,U)
    if not np.all(area>1e-9):raise ValueError('Singular material tangent at a fresh station')
    b0=-paid.S.dot(N,A);b1=-paid.S.dot(N,M);b2=-paid.S.dot(N,D)
    h=(b0*g-2*b1*b+b2*e)/(2*area**2);K=(b0*b2-b1**2)/area**2
    k=abs(h)+np.sqrt(np.maximum(0,h*h-K))
    return X,N,k,area,e,b,g

def stats(f,x,u,r,nang=0):
    X,N,k,a,e,b,g=measures(f);i=int(np.argmax(k))
    d=dict(peak_curvature=float(k[i]),location=[float(x[i]),float(u[i])],minimum_area=float(min(a)),maximum_radius=float(max(geom.norm(X))),minimum_z=float(min(X[:,2])),flow=geom.flow(X,N,r))
    if nang:
        E=e.reshape(-1,nang).mean(1);G=g.reshape(-1,nang).mean(1)
        rr=np.repeat(E,nang);ss=np.repeat(G,nang)
        rel=abs((e/rr+g/ss)/2-1)+np.hypot((e/rr-g/ss)/2,b/np.sqrt(rr*ss))
        d.update(local_ring_RMS_gram=float(max(rel)),latitude_phase_error=geom.phase(e,b,g,nang))
    return d

def main():
    p=argparse.ArgumentParser()
    for key in ('config','input','out'):p.add_argument('--'+key,type=Path,required=True)
    a=p.parse_args();cfg=json.loads(a.config.read_bytes());o=cfg['operator'];out=a.out;out.mkdir(exist_ok=True);tic=time.perf_counter_ns()
    doc=dict(status='opening selected archives',worlds=[],prior_harmonic_fits_repeated=0,prior_physical_widths_repeated=0,prior_Cauchy_steps_repeated=0)
    def checkpoint():
        doc['inner_ns']=time.perf_counter_ns()-tic;geom.write_json(out/'summary.json',doc)
    def member(group,key):
        ref=cfg[group][key];p=a.input/group/ref['name'];b=p.read_bytes()
        if len(b)!=ref['bytes'] or hashlib.sha256(b).hexdigest()!=ref['sha256']:raise ValueError('Changed input '+ref['name'])
        if p.suffix=='.json':return json.loads(b)
        with np.load(p,allow_pickle=False) as z:return dict((k,z[k]) for k in z.files)
    def write(name,values):
        p=out/name;np.savez_compressed(p,**values);b=p.read_bytes()
        return dict(name=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    checkpoint()
    try:
        D=member('port','selected');c=member('prior','physical');h=member('prior','coordinates');summary=member('prior','summary')
        old=[member('prior',k) for k in ('work','held')];raw=member('prior','witness')
        if summary['chosen_core_fraction']!=float(c['core']) or float(c['core'])!=.0017 or float(h['core'])!=float(c['core']):raise ValueError('Wrong parent')
        D['rim'][1,0,0,2]+=o['height']-float(D['height']);D['disk_nodes'][:,0,0,2]+=o['height']-float(D['height']);D['height']=np.array(o['height'])
        if not np.array_equal(D['rim'],c['rim']):raise ValueError('Different material poses')
        body=join.restore(o,c['rim'],c,h);L=o['material_length']
        fd=member('left','field');ld=member('left','summary');ix=3
        if ld['new_positions'][ix]['file']!=cfg['left']['field']:raise ValueError('Unregistered Cauchy collar')
        rec=ld['new_positions'][ix];end=rec['normalized_cauchy_extent'];effective=rec['physical_cauchy_extent']
        # L of that historical chart is identified by the two stored representations of the same end.
        prev=effective/end;use=fd['x']<=end*(1+1e-13)
        if max(fd['x'][use])<end*(1-1e-13) or effective<=1.25*max(o['open_widths']):raise ValueError('Insufficient Cauchy extent')
        left=join.Collar(prev*fd['x'][use],fd['nodes'][use],L,0.,0)
        disk=member('disk','state');scale=float(D['scale']);cut=float(D['cut']);arc=scale*disk['arc'];nodes=disk['coefficients'].copy()
        nodes[:,0]*=scale;nodes[:,2]/=scale;nodes[:,0,0,2]+=float(D['height'])-scale*float(disk['height'])
        if int(D['quarter']):
            modes=np.array([1.,-1j,-1.,1j])[np.arange(nodes.shape[2])%4]
            nodes=nodes[:,:,:,[1,0,2]]*modes[None,None,:,None]*np.array([-1.,1.,1.])
        right=join.Collar(arc,nodes,-L,cut,1);donors=[left,right]
        hard=geom.cloud(D,o['hard_angles'])
        # Preserve old near-canal samples only when their registered material labels lie outside the changed collar.
        xy,uv=old_labels(body,raw['rows'])
        jp=np.linspace(0,len(xy)-1,18).astype(int)
        check=body.geometry(xy[jp],uv[jp])[2][0]
        diff=float(np.max(geom.norm(check-raw['X'][jp])))
        if diff>2e-8:raise ValueError('Saved raw sites did not recover on the original position: '+str(diff))
        j=np.linspace(0,len(old[1]['fraction'])-1,4).astype(int);kt=np.array([3,11,21,2]);xx=old[1]['fraction'][j];uu=old[1]['u'][kt]
        audit=body.geometry(xx,uu)[2]-old[1]['six'][:,j,kt]
        if np.max(abs(audit))>2e-6:raise ValueError('Selected physical and label controls failed parent replay')
        utest=(np.arange(o['open_audit_angles'])+.341)*2*np.pi/o['open_audit_angles']
        delta=[]
        factors=np.array([1.,L,1.,L**2,L,1.])[:,None,None]
        for side,donor in enumerate(donors):
            f=donor(np.full_like(utest,side),utest)/factors
            original=paid.S.sample(D['rim'][side],utest)
            delta.append([float(np.max(geom.norm(v))) for v in f-original])
        doc.update(status='new physical open collars',parent_physical=cfg['prior']['physical'],parent_coordinates=cfg['prior']['coordinates'],
            original_donors=[cfg['left']['field'],cfg['disk']['state']],positive_left_source_extent=effective,parent_six_replay=np.max(abs(audit),axis=(1,2)).tolist(),
            raw_to_registered_maximum_position_residual=diff,source_physical_seam_six_errors=delta)
        checkpoint();best=None
        for idx,width in enumerate(o['open_widths']):
            item=dict(physical_width=width,exact_open_width=width*o['open_flat_fraction'],held=[],status='evaluating')
            doc['worlds'].append(item);checkpoint()
            surface=join.OpenRims(body,donors,L,width,o['open_flat_fraction'])
            try:
                field=[];X=[];N=[];highest=0.;R=0.
                for st in old:
                    y,u=np.meshgrid(st['fraction'],st['u'],indexing='ij');x=y.ravel();u=u.ravel();f=st['six'].reshape(6,-1,3).copy()
                    near=np.minimum(x,1-x)<surface.width
                    f[:,near]=surface.evaluate(x[near],u[near],f[:,near])
                    report=stats(f,x,u,o['design_reach'],len(st['u']));report['changed_points']=int(sum(near))
                    field.append(f.reshape(st['six'].shape));item['held'].append(report)
                    q,n,*_=measures(f);X.append(q);N.append(n);highest=max(highest,report['peak_curvature']);R=max(R,report['maximum_radius'])
                radii=np.array(o['open_levels']);newx=np.unique(np.r_[radii*width/L,1-radii*width/L])
                u0=(np.arange(o['open_angles'])+.397)*2*np.pi/o['open_angles'];x,u=np.meshgrid(newx,u0,indexing='ij');x=x.ravel();u=u.ravel()
                new=six_at(surface.evaluate,x,u);item['resolved_physical_collar']=stats(new,x,u,o['design_reach'],len(u0))
                X1,N1,k,_,*_=measures(new);X.append(X1);N.append(N1);highest=max(highest,float(max(k)));R=max(R,float(max(geom.norm(X1))))
                keep=np.minimum(xy,1-xy)>=surface.width
                X.append(raw['X'][keep]);N.append(raw['N'][keep]);highest=max(highest,float(np.max(abs(raw['rows'][keep,-2:]))))
                R=max(R,float(max(geom.norm(raw['X'][keep]))))
                # Critical old locations within the new material bands get new geometry, including both curvature signs.
                lost=np.flatnonzero(~keep)
                if len(lost):
                    peak=np.max(abs(raw['rows'][lost,-2:]),axis=1)
                    probes=np.unique(np.r_[lost[::o['old_witness_stride']],lost[np.argsort(peak)[-24:]]])
                    x2,u2=xy[probes],uv[probes];yp=six_at(surface.evaluate,x2,u2)
                    item['new_values_at_old_canal_witnesses']=stats(yp,x2,u2,o['design_reach'])
                    x2,n2,k2,*_=measures(yp);X.append(x2);N.append(n2);highest=max(highest,float(max(k2)));R=max(R,float(max(geom.norm(x2))))
                item['literal_core_checks']=[]
                for side,donor in enumerate(donors):
                    a0=np.full_like(utest,side+(1-2*side)*.64*surface.flat*surface.width)
                    ff=surface.evaluate(a0,utest)-donor(a0,utest)
                    item['literal_core_checks'].append([float(np.max(geom.norm(v))) for v in ff])
                X=np.concatenate(X);N=np.concatenate(N);balls=paid.probe.test_contacts(X,N,hard,[float(D['height'])/5,o['design_reach'],o['auxiliary_radius']])
                item.update(status='read',all_new_and_retained_peak_curvature=highest,maximum_origin_radius=R,ordered=balls,
                    unchanged_prior_canal_points=int(sum(keep)),replaced_prior_canal_points=int(sum(~keep)),plane=surface.report,
                    signed_flow_work_and_collar=geom.flow(X,N,o['design_reach']))
                score=max(o['design_reach']*highest,R/(5*o['design_reach']),1+max(g['penetration'] for g in balls[1]['ordered'])/o['design_reach'])
                item['score']=score
                if best is None or score<best[0]:
                    best=(score,idx)
                    doc['selected_fields']=[write('wide-open-donor-register-'+str(i)+'.npz',dict(fraction=old[i]['fraction'],u=old[i]['u'],six=z,physical_width=width)) for i,z in enumerate(field)]
                    doc['selected_transition']=write('wide-open-true-donor-transition.npz',dict(x=x,u=u,six=new,physical_width=width))
                    doc['selected_index']=idx
            except (ValueError,FloatingPointError,np.linalg.LinAlgError) as err:item.update(status='unresolved',reason=repr(err),plane=surface.report)
            checkpoint()
        doc['status']='complete with a registered new surface' if best else 'no resolved whole transition'
        doc['scope']='The retained collars are the two specified finite Cauchy and scaled polar disk positions on open intervals. The join uses their full original angular series. Invertibility, curvature, normal-ball distances and entire-image comparison outside either donor arc are measured on the reported samples. A verified continuum tube, an enclosure of the true ODE donors, and a common rotational material metric remain separate.'
        checkpoint()
    except BaseException as err:doc.update(status='failure',error=repr(err));checkpoint();raise

if __name__=='__main__':main()

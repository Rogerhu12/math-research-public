"""Fit complete initial-germ metric and curvature transitions at the actual fifth-sphere hotspots."""
import json
from pathlib import Path

import numpy as np
from scipy.spatial.transform import Rotation,Slerp

import r940_interpolate_the_registered_first_and_second_forms_of_two_true_surface_disks_in_a_moving_orthonormal_frame as germ
import r940_turn_nonparallel_material_rulings_of_the_actual_fifth_cap_through_a_regular_developed_cone as cone


def restore_cone(world,archive,score):
    archive=Path(archive)
    report=json.loads((archive.parent/'the-common-quadratic-fields-and-their-actual-three-Grams-on-the-fifth-sphere.json').read_text())
    row=min(report['independent'],key=lambda a:(score(np.asarray(a['peak'])),a['norm']))
    name=row['model']
    with np.load(archive) as d:
        if not bool(d['conical']):raise ValueError('the actual conical cap archive is required')
        if name=='parent':co=np.zeros_like(d['controls'])
        elif name=='accepted':co=d['controls'].copy()
        elif name.startswith('tested-'):co=d['tests'][int(name.split('-')[1])].copy()
        elif name.startswith('probe-'):co=d['probes'][int(name.split('-')[1])].copy()
        else:raise ValueError(name)
        az=float(d['ruled_azimuth'][0]);rho=float(d['waist_inradius']);hh=float(d['waist_top'])
        times=d['knots'].copy();f=d['phases'].copy()
    if abs(np.linalg.norm(co)-row['norm'])>1.e-13:raise ArithmeticError('saved cone row and coefficients disagree')
    if not np.any(co):return world,row
    rot=Slerp(times,Rotation.from_rotvec(f[:,:3]))
    def true_world(t,q):
        z=world(0.,q);u=cone.polar_coordinates(z,az,rho,hh)
        D=cone.cone_jets(u,rho,hh,np.interp(t,times,f[:,3]),rot(float(t)).as_matrix())
        return (world(t,q) if t else z)+D@co
    return true_world,row


def coords(q):
    y,u=q.T
    if np.any(y>=1.):raise ValueError('use regular disk coordinates away from the axis')
    r=np.sqrt(1-y);a=2*np.pi*u;v=np.stack((np.cos(a),np.sin(a)),axis=1);d=v[:,::-1]*np.array([-1.,1.])
    return np.stack((r[:,None]*v,-.5/r[:,None]*v,2*np.pi*r[:,None]*d,-.25/r[:,None]**3*v,
                     -np.pi/r[:,None]*d,-(2*np.pi)**2*r[:,None]*v),axis=1)


def chart_jet(center,chart):
    J=chart[1:3]
    # Rows of J are material tangent directions; columns are the two Cartesian coordinates.
    I=np.linalg.inv(J);T=I@center[1:3]
    D=center[[3,4,4,5]].reshape(2,2,3)-np.einsum('ija,ab->ijb',chart[[3,4,4,5]].reshape(2,2,2),T)
    H=np.einsum('ai,ijk,bj->abk',I,D,I)
    return np.stack((center[0],T[0],T[1],H[0,0],H[0,1],H[1,1]))


def choose(foot,scale):
    counts={};weights=(2.,4.,3.,1.,.3)
    for row in foot:
        for point,p in zip(row,weights):
            key=tuple(np.round(point,11));counts[key]=counts.get(key,0.)+p
    result=[]
    for (y,u),w in sorted(counts.items(),key=lambda e:-e[1]):
        if y<1.e-4 or y>.998:continue
        radius=np.sqrt(1-y);r=min(scale,.74*(1.-radius),.68*radius)
        if r<.004:continue
        x=np.array([radius*np.cos(2*np.pi*u),radius*np.sin(2*np.pi*u)])
        if any(np.linalg.norm(x-c[3])<=r+c[2] for c in result):continue
        result.append((y,u,r,x,w))
        if len(result)>=24:break
    if not result:raise ValueError('there is no interior eligible real contact')
    return result


def apply(z,first,q,ctr,z0,tags,L,strength):
    out=z.copy();core=np.zeros(len(q),bool)
    valid=q[:,0]<1.-1.e-12
    where=np.flatnonzero(valid);C=coords(q[valid]);cent=coords(np.asarray([p[:2] for p in tags]))
    for j,(cy,cu,R,x,_) in enumerate(tags):
        ids=np.flatnonzero(np.sum((C[:,0]-x)**2,axis=1)<R*R)
        if not len(ids):continue
        i=where[ids];d=C[ids].copy();d[:,0]-=x
        c=chart_jet(ctr[j],cent[j]);f=chart_jet(z0[j],cent[j])
        joined,inside,_,_=germ.join(z[i].transpose(1,0,2),first[i].transpose(1,0,2),c,f,
                                    d[:,:,0].T,d[:,:,1].T,R,R,L,.20,False,True)
        if not np.all(np.isfinite(joined)):raise ArithmeticError('a nonfinite registered physical patch')
        out[i]+=strength*(joined.transpose(1,0,2)-z[i]);core[i]|=inside
    return out,core


def run(world,selected,grid,cylinder,contact,r,folder,times,win,score):
    folder=Path(folder);folder.mkdir(parents=True,exist_ok=True)
    base_times=np.asarray(win['times']);rows=np.asarray(win['rows'])
    orig=selected['feet'];hot=np.unique(np.asarray(orig).reshape(-1,2).round(12),axis=0)
    fixed=np.unique(np.r_[times,base_times[np.argmax(rows,axis=0)]])
    work_times=np.unique(np.r_[fixed,.46*times[1:]+.54*times[:-1]])
    final_times=np.unique(np.r_[fixed,.23*times[1:]+.77*times[:-1],.72*times[1:]+.28*times[:-1]])
    out=folder/'positive-initial-germ-three-Gram-and-focal-transitions-on-the-complete-fifth-sphere.json'
    report=dict(parent_model=selected['model'],parent_norm=selected['norm'],tube=r,sets=[],construction=[],independent=[],derivatives=[])
    def save():
        temp=out.with_suffix('.partial');temp.write_text(json.dumps(report,separators=(',',':')));temp.replace(out)
    sets=[choose(orig,s) for s in (.038,.083)]
    for tag in sets:report['sets'].append([dict(material=[float(p[0]),float(p[1])],radius=float(p[2]),weight=p[4]) for p in tag])
    save()
    sample=np.array([[.38,.184],[.69,.439]]);direction=np.array([.61,.42]);step=1.9e-5
    def pos(v):
        q=sample+v*direction;return world(.37,q)[:,0]
    z=world(.37,sample);err=np.linalg.norm((pos(step)-pos(-step))/(2*step)-np.einsum('i,nij->nj',direction,z[:,1:3]),axis=1)/(1+np.linalg.norm(z[:,1],axis=1)+np.linalg.norm(z[:,2],axis=1))
    report['derivatives'].append(err.tolist());save()
    if max(err)>.002:raise ArithmeticError(('material coordinates are not the retained native coordinates',err))
    for tag in sets:
        xy=tag[0][3]+np.array([.48*tag[0][2],0.]);test=np.array([[1-xy@xy,(np.arctan2(xy[1],xy[0])/(2*np.pi))%1.]])
        h=1.2e-5;line=np.array([.017,.023]);ks=np.array([-2,-1,0,1,2])
        sites=test+ks[:,None]*h*line;centers=np.asarray([p[:2] for p in tag]);f=world(0.,sites);t=world(.47,sites)
        y,_=apply(t,f,sites,world(.47,centers),world(0.,centers),tag,1.3,1.)
        v=y[:,0];fd=(-v[0]+16*v[1]-30*v[2]+16*v[3]-v[4])/(12*h*h);d=line[0]**2*y[2,3]+2*np.prod(line)*y[2,4]+line[1]**2*y[2,5]
        er=float(np.linalg.norm(fd-d)/(1+np.linalg.norm(d)));report['derivatives'].append(er);save()
        if er>.025:raise ArithmeticError(('full surface-germ second derivative check',er))
    def make(n,m,shift,tt,more):
        allcent=np.unique(np.vstack([np.asarray([p[:2] for p in ts]) for ts in sets]),axis=0)
        pts=np.unique(np.round(np.vstack((grid(n,m,shift,hot.tolist()+list(more)),allcent)),13),axis=0)
        # Include the literal material centers, then locate them with coordinate tolerance.
        cis=[[int(np.argmin(np.sum((pts-np.asarray(p[:2]))**2,axis=1))) for p in ts] for ts in sets]
        base=world(0.,pts);Z=[base if t==0. else world(t,pts) for t in tt];CY=[cylinder(float(t),pts) for t in tt]
        return pts,tt,base,Z,CY,cis
    def evaluate(bank,case):
        q,tt,base,Z,CY,ci=bank;which,L,strength=case;rows=[];ff=[];core_error=0.;cc=0
        for t,z,cy in zip(tt,Z,CY):
            if which<0:Y=z;mask=np.zeros(len(z),bool)
            else:
                idx=ci[which];Y,mask=apply(z,base,q,z[idx],base[idx],sets[which],L,strength)
                cc=max(cc,int(mask.sum()))
                if t==0. and np.max(abs(Y-base)/(1+abs(base)))>2e-10:raise ArithmeticError('the true initial surface changed')
                if np.any(mask) and strength==1.:
                    A=Y[mask,1:3];B=base[mask,1:3]
                    core_error=max(core_error,float(np.max(abs(A@A.swapaxes(1,2)-B@B.swapaxes(1,2))/(1+abs(B@B.swapaxes(1,2))))))
            try:metric,rr=contact(Y,base,r,cy)
            except (ValueError,ArithmeticError,np.linalg.LinAlgError):return dict(case=case,status='singular')
            if not np.all(np.isfinite(metric)):return dict(case=case,status='nonfinite contact')
            k=int(np.argmax(rr['dscore']));j=int(rr['endpoint'][k])%len(q)
            ff.append([q[np.argmax(rr['gram_error'])].tolist(),q[np.argmax(rr['focal'])].tolist(),q[k].tolist(),q[j].tolist(),np.asarray(rr['where']['material']).tolist()])
            rows.append(np.asarray(metric).tolist())
        if core_error>8e-8:raise ArithmeticError(('true material core mismatch',core_error))
        return dict(case=case,status='regular finite sample',peak=np.max(rows,axis=0).tolist(),times=np.asarray(tt).tolist(),rows=rows,feet=ff,core_error=core_error,core_count=cc)
    work=make(19,39,.387,work_times,[]);cases=[(-1,0.,0.)]+[(j,L,s) for j in range(len(sets)) for L,s in ((.85,1.),(1.6,1.),(2.9,1.),(1.6,.25),(1.6,.0625))]
    for case in cases:
        row=evaluate(work,case);report['construction'].append(row);save()
        print('FIFTH SPHERE TRUE INITIAL-GERM TRANSITION',case,row['status'],row.get('peak'),row.get('core_error'),flush=True)
    ranked=sorted((u for u in report['construction'] if u.get('peak') and u['case'][0]>=0),key=lambda u:score(np.asarray(u['peak'])))
    if not ranked:raise ValueError('all physical construction patches were singular')
    whole=[u for u in ranked if u['case'][2]==1.]
    candidates=[cases[0]]+[u['case'] for u in ranked[:2]]
    if whole:candidates.append(whole[0]['case'])
    where=np.asarray(ranked[0]['feet']).reshape(-1,2).tolist()
    del work
    fine=make(27,57,.697,final_times,where)
    for case in dict.fromkeys(tuple(q) for q in candidates):
        row=evaluate(fine,case);report['independent'].append(row);save()
        print('INDEPENDENT FIFTH INITIAL-GERM WORLD',case,row['status'],row.get('peak'),row.get('core_error'),row.get('core_count'),flush=True)
    return report

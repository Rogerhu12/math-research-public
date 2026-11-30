"""Fit all three components on the R940 shell, with the new ten-percent reach and fixed-metric gates."""
import argparse
import json
from functools import wraps
from time import perf_counter_ns
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from r940_parallel_superellipse_and_two_complete_marked_open_ports import (
    CUTOFF,T0,TOP,MATERIAL,field,target,plate,cartesian,disk_mesh)
from r940_clamped_ambient_fields_and_continuous_one_tenth_diameter_bounds import TERMS,modes,certificate as rational_certificate

SCIENCE={}
STACK=[]


def measured(kind):
    def decorate(fn):
        @wraps(fn)
        def timed(*args,**kwargs):
            start=perf_counter_ns();frame=[0];STACK.append(frame);success=False
            try:
                value=fn(*args,**kwargs);success=True;return value
            finally:
                elapsed=perf_counter_ns()-start
                STACK.pop()
                if STACK:STACK[-1][0]+=elapsed
                row=SCIENCE.setdefault(kind,dict(calls=0,completed=0,failed=0,exclusive_ns=0))
                row['calls']+=1;row['completed']+=int(success);row['failed']+=int(not success)
                row['exclusive_ns']+=elapsed-frame[0]
        return timed
    return decorate


certificate=measured('continuous_whole_reach_displacement_and_grip')(rational_certificate)


@measured('full_registered_three_gram_normal_system')
def system(rows,rhs):
    J=np.concatenate(rows);b=np.concatenate(rhs);JJ=J.T@J
    scale=np.maximum(.0001,np.sqrt(np.diag(JJ)))
    return JJ,J.T@b,scale,np.linalg.svd(J/scale[None,:],compute_uv=False)


@measured('regularized_full_spatial_or_material_proposal')
def propose(JJ,g,weights,ridge):
    return np.linalg.solve(JJ+ridge**2*np.diag(weights**2)+np.eye(len(g))*1.e-12,-g)


RANGES=((CUTOFF,1.),(CUTOFF,.55),(.03,.84),(.25,1.),(.50,1.),(-.12,.32))


def basis(t):
    v=[];dt=[];dd=[]
    for a,b in RANGES:
        u=np.clip((t-a)/(b-a),0.,1.);y=4*u*(1-u)
        v.append(y**3);dt.append(12*y*y*(1-2*u)/(b-a));dd.append((96*y-120*y*y)/(b-a)**2)
    return tuple(np.stack(x,axis=1) for x in (v,dt,dd))


@measured('positive_radial_chart_certificate')
def chart_floor(c):
    total=Q(0)
    for (a,b),x in zip(RANGES,c[:,0],strict=True):
        total+=4*abs(Q.from_float(float(x)))/(Q.from_float(b)-Q.from_float(a))
    return 1-total


def listify(o):
    if isinstance(o,np.ndarray):return o.tolist()
    if isinstance(o,np.generic):return o.item()
    raise TypeError(str(type(o)))


def pack(h):
    return np.stack((h[:,0,0],np.sqrt(2.)*h[:,0,1],h[:,1,1]),axis=1)


class Table:
    @measured('real_surface_target_chart_and_spatial_basis_table')
    def __init__(self,n,m,offset,c):
        stops=np.unique(np.r_[np.linspace(CUTOFF,1.,n),-.18,-.07,0.,.17,.35,.52,.69,.83,.93])
        stops=np.unique(np.r_[stops,stops[:-1]+offset*np.diff(stops)])
        ts,ps=np.meshgrid(stops,2*np.pi*(np.arange(m)+offset)/m,indexing='ij')
        self.t=ts.ravel();self.p=ps.ravel();self.v,self.dt,_=basis(self.t)
        self.s=self.t+self.v@c[:,0];self.a=self.p+self.v@c[:,1]
        self.R=1+self.dt@c[:,0];self.P=self.dt@c[:,1]
        if chart_floor(c)<=0 or np.min(self.R)<=0:raise ValueError('folded material map')
        self.seed=field(self.s,self.a);self.b=modes(self.seed)
        self.L=np.linalg.inv(np.linalg.cholesky(target(self.t)))
        self.frame=self.L@np.stack((np.stack((self.R,self.P),axis=1),
            np.broadcast_to((0.,1.),(len(self.R),2))),axis=1)

    @measured('registered_three_gram_and_optional_complete_jacobian')
    def read(self,q,kind=None):
        X=self.seed+self.b@q;T=self.frame@X[:,1:3];h=T@T.swapaxes(1,2)
        vals,dirs=np.linalg.eigh(h);peak=np.max(abs(vals-1),axis=1);i=int(np.argmax(peak))
        res=pack(h-np.eye(2))
        report=dict(eta=float(peak[i]),rms=float(np.sqrt(np.mean(np.sum(res*res,axis=1)))),
                    t=float(self.t[i]),phi=float(self.p[i]),raw=[float(self.s[i]),float(self.a[i])],
                    eigenvalues=vals[i],sites=len(peak))
        if kind is None:return report
        if kind=='cartesian':
            d=self.frame@self.b[:,1:3];eye=np.eye(3)
            dy=np.einsum('nam,ij->naimj',d,eye).reshape(len(X),2,3,-1)
        elif kind=='chart':
            rows=[]
            for j in range(self.v.shape[1]):
                v=self.v[:,j,None];d=self.dt[:,j,None]
                for linear,second,cross in ((1,3,4),(2,4,5)):
                    u=(self.R[:,None]*X[:,second]+self.P[:,None]*X[:,cross])*v+X[:,linear]*d
                    a=X[:,cross]*v
                    rows.append(self.L@np.stack((u,a),axis=1))
            dy=np.stack(rows,axis=-1)
        else:raise ValueError(kind)
        dh=np.einsum('nai,nbij->nabj',T,dy,optimize=True)
        J=pack(dh+dh.swapaxes(1,2))
        # Every active radial band retains all three real Gram components.
        wt=.08+np.clip(peak/max(report['eta'],1.e-12),0.,1.)**4
        wt=np.sqrt(wt/len(peak))[:,None,None]
        return report,(wt*J).reshape(-1,J.shape[-1]),(wt[:,:,0]*res).ravel()


@measured('thirteen_phase_physical_curvature_and_two_ordered_balls')
def close_geometry(q):
    p=2*np.pi*np.arange(61)/61
    t=np.unique(np.r_[np.linspace(T0,0.,15),np.linspace(0.,1.,43)])
    tt,pp=np.meshgrid(t,p,indexing='ij');old=field(tt.ravel(),pp.ravel());Y=old+modes(old)@q
    rr,ang=np.meshgrid(np.linspace(.305,.35,8)[1:-1],p,indexing='ij')
    Y=np.concatenate((Y,plate(rr.ravel(),ang.ravel())))
    X=Y[:,0];V=Y[:,1:3];n=np.cross(V[:,0],V[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    h=V@V.swapaxes(1,2);L=np.linalg.inv(np.linalg.cholesky(h))
    b=np.einsum('ni,nji->nj',n,Y[:,[3,4,4,5]]).reshape(-1,2,2)
    cur=float(np.max(abs(np.linalg.eigvalsh(L@b@L.swapaxes(1,2)))))
    flip=np.array([1.,1.,-1.]);keep=np.arange(len(X))>=len(p)
    moving=np.concatenate((X,X[keep]*flip));norm=np.concatenate((n,n[keep]*flip))
    caps=[];cn=[]
    for sign in (1,-1):
        cloud,_=disk_mesh(p,int(sign),32);caps.append(cloud);cn.append(cartesian(cloud[:,0],cloud[:,1],sign)['normal'])
    caps=np.concatenate(caps);cn=np.concatenate(cn)
    cert=certificate(q);radius=float(Q(cert['global_radius_tested']));answers=[]
    for beta in np.linspace(0.,2*np.pi,13):
        c,s=np.cos(beta),np.sin(beta);rot=np.array([[c,-s,0.],[s,c,0.],[0.,0.,1.]])
        loc=np.vstack((moving@rot,caps));N=np.vstack((norm@rot,cn));tree=cKDTree(loc)
        worst=-np.inf
        for sign in (-1,1):
            dist,ids=tree.query(loc+sign*radius*N,k=2)
            i=np.arange(len(loc));other=np.where(ids[:,0]==i,1,0)
            worst=max(worst,float(np.max(radius**2-dist[i,other]**2)))
        answers.append(dict(phase=float(beta),max_ordered_ball_defect=worst))
    return dict(moving_curvature_times_radius=cur*radius,fixed_cap_curvature_upper=.82,
                sampled_sweeps=answers,continuous=cert)


def score(rows):
    return max(z['eta'] for z in rows)+.2*np.mean([z['rms'] for z in rows])


def improves(new,old):
    return (all(np.isfinite([z['eta'],z['rms']]).all() and z['eta']<=v['eta']+1.e-6
                for z,v in zip(new,old,strict=True)) and score(new)<score(old)-1.e-12)


def main(out):
    out.mkdir(parents=True,exist_ok=True)
    q=np.zeros((len(TERMS),3));c=np.zeros((len(RANGES),2))
    st=dict(material=MATERIAL,physical_parent='new exact R940 seed',complete=False,
            target_relative_reach='1/10',iterations=[],accepted=[],continuum_metric_verified=False)
    def save():
        st['science_costs']=SCIENCE
        st['scientific_exclusive_ns']=sum(x['exclusive_ns'] for x in SCIENCE.values())
        tmp=out/'summary.tmp'
        tmp.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n')
        tmp.replace(out/'summary.json')
        np.savez_compressed(out/'actual-shape-and-meridian-registration.npz',q=q,chart=c,material=MATERIAL)
    rules=((23,32,.35),(28,48,.19),(35,73,.62))
    try:
        tables=[Table(*r,c) for r in rules]
        prior=[d.read(q) for d in tables];st['initial']=prior;st['initial_geometry']=close_geometry(q);save()
        for iteration,kind in enumerate(('chart','cartesian','chart','cartesian','cartesian')):
            rows=[];rhs=[]
            for tbl in tables[:2]:
                _,a,b=tbl.read(q,kind);rows.append(a);rhs.append(b)
            JJ,g,scale,spectrum=system(rows,rhs);n=len(g)
            rec=dict(kind=kind,iteration=iteration,trials=[]);st['iterations'].append(rec)
            offers=[]
            for ridge in (.015,.16):
                delta=propose(JJ,g,scale,ridge)
                if not np.isfinite(delta).all():raise ArithmeticError('nonfinite full Gram direction')
                delta=delta.reshape((c.shape if kind=='chart' else q.shape))
                if kind=='chart':
                    size=max(np.max(np.abs(delta)),.025)
                    delta*=.025/size
                else:
                    mass=np.sum(abs(delta));delta*=min(1.,.045/max(mass,1.e-15))
                rec.setdefault('models',[]).append(dict(ridge=ridge,full_singular_values=spectrum,
                    directional_residual_slope=float(g@delta.ravel()),parameters=n))
                for step in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625):
                    qt=q+step*delta if kind=='cartesian' else q
                    ct=c+step*delta if kind=='chart' else c
                    row=dict(ridge=ridge,step=step);rec['trials'].append(row)
                    if chart_floor(ct)<=0:row['failure']='material radial derivative';continue
                    cert=certificate(qt)
                    if not(cert['all_phase_reach_proved'] and cert['held_verified'] and cert['grip_verified']):
                        row['failure']='whole geometry sufficient budget';row['continuous']=cert;continue
                    test=tables if kind=='cartesian' else [Table(*r,ct) for r in rules[:1]]
                    read=[tbl.read(qt) for tbl in test]
                    if kind=='chart':
                        if not improves(read,prior[:1]):row['failure']='work metric';continue
                        test.extend(Table(*r,ct) for r in rules[1:])
                        read.extend(tbl.read(qt) for tbl in test[1:])
                    row['metric']=read
                    if improves(read,prior):
                        offers.append((score(read),qt.copy(),ct.copy(),read,dict(ridge=ridge,step=step)))
                        break
            for _,qt,ct,read,which in sorted(offers,key=lambda v:v[0]):
                geom=close_geometry(qt)
                if (geom['moving_curvature_times_radius']>1+5.e-8 or
                        any(x['max_ordered_ball_defect']>5.e-8 for x in geom['sampled_sweeps'])):
                    rec.setdefault('physical_conflicts',[]).append(dict(which=which,geometry=geom));continue
                q,c,prior=qt,ct,read
                if kind=='chart':tables=[Table(*r,c) for r in rules]
                st['accepted'].append(dict(type=kind,**which,actual_metric=prior,geometry=geom,
                                            exact_chart_floor=str(chart_floor(c))))
                save();break
            save()
        st.update(complete=True,final=prior,final_geometry=close_geometry(q))
    except Exception as exc:
        st['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save()
        print(json.dumps(dict(complete=st['complete'],error=st.get('error'),initial=st.get('initial'),
            accepted=[dict(type=x['type'],ridge=x['ridge'],step=x['step']) for x in st['accepted']],
            final=st.get('final'),science_costs=SCIENCE,scientific_exclusive_ns=st['scientific_exclusive_ns'],candidate_counts=[len(i['trials']) for i in st['iterations']],
            geometry=st.get('final_geometry',{}).get('continuous'),continuum_metric_verified=False),
            default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('out',type=Path)
    main(ap.parse_args().out)

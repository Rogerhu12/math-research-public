"""Read the whole marked sphere after its waist, both moving screw caps and the compact ambient transition."""
import argparse
import hashlib
import json
import time
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree
import r939_extend_the_equal_perimeter_waist_to_the_two_moving_screw_disks_by_an_ambient_flow_in_their_actual_material_tubes as flow


def measure(P,old,waist,cap):
    x,s,u,ss,su,uu=P.reshape(6,-1,3)
    t=np.stack((s,u),axis=1);g=t@t.transpose(0,2,1)
    n=np.cross(u,s);area=np.linalg.norm(n,axis=-1);n/=area[:,None]
    second=np.stack([-np.sum(n*v,axis=-1) for v in (ss,su,su,uu)],axis=1).reshape(-1,2,2)
    gg=np.linalg.inv(np.linalg.cholesky(g));kk=np.linalg.eigvalsh(gg@second@gg.transpose(0,2,1))
    u0=np.linalg.inv(np.linalg.cholesky(old));mu=np.linalg.eigvalsh(u0@g@u0.transpose(0,2,1))
    cloud=np.r_[x,x*[1.,1.,-1.]];tree=cKDTree(cloud);balls=[]
    for sign in (-1,1):
        r=.29628;d,ii=tree.query(x+sign*r*n,k=10)
        active=np.linalg.norm(x[:,None,:]-cloud[ii],axis=-1)>1.e-8
        dp=np.where(active,r-d,-np.inf);i,j=np.unravel_index(np.argmax(dp),dp.shape)
        balls.append(dict(sign=sign,depth=float(dp[i,j]),source=int(i),target=int(ii[i,j]),source_z=float(x[i,2])))
    return dict(points=len(x),mu=[float(mu.min()),float(mu.max())],principal=[float(kk.min()),float(kk.max())],
                worst_bend_point=int(np.max(np.abs(kk),axis=1).argmax()),
                worst_stretch_point=int(np.max(np.abs(mu-1),axis=1).argmax()),
                ordered=balls,minimum_area=float(area.min()),norm=float(np.max(np.linalg.norm(x,axis=1))),
                cap_samples=int(cap.sum()),cap_gram_error=float(np.max(abs(mu[cap]-1))) if cap.any() else None,
                waist_samples=int(waist.sum()),waist_gram_error=float(np.max(abs(mu[waist]-1))) if waist.any() else None)


def compression(W,a,b):
    p=W.reshape(6,-1,3);out=p.copy()
    rad=np.linalg.norm(p[0],axis=1);sel=rad>a
    if np.any(sel):
        x=[flow.Jet(p[:,sel,j]) for j in range(3)]
        r=sum(v*v for v in x).sqrt()
        dx=(r.x[0]-a)/(b-a)
        e=1+dx**4
        f=r.compose(a+(b-a)*dx/e**.25,e**(-1.25),-5*dx**3/e**2.25/(b-a))
        out[:,sel]=np.stack([(v*(f/r)).x for v in x],axis=2)
    return out.reshape(W.shape)


def validate_frame(M,doc):
    # Direct partial time derivative at fixed unit and tubular radius, then compare
    # both spatial variational slots of the Eulerian field in independent directions.
    rng=np.random.default_rng(693351)
    u=np.arange(27)*.75;angle=np.linspace(.797,.921,len(u));delta=rng.uniform(-.109,.137,len(u))
    Q=np.stack((np.sin(angle)*np.sin(u),-np.sin(angle)*np.cos(u),np.cos(angle)),axis=1)
    qt=[flow.Jet.constant(v) for v in Q.T];d=flow.Jet.constant(delta)
    t=.437;dt=2.e-6;F=M.frame(t);p=F.push(qt,d)
    orig=np.arange(len(u))
    ii,data=F.inverse(p)
    if not np.array_equal(ii,orig):raise ArithmeticError('Actual shell inverse lost a test point')
    inv=max(max(np.max(abs(x.x[0]-y.x[0])) for x,y in zip(data[0],qt)),np.max(abs(data[3].x[0]-delta)))
    p0,v0=F.local(*data)
    rest=np.stack([x.x[0] for x in v0],axis=1)-F.dpole
    vo=rest@F.O.T+(np.stack([x.x[0] for x in p0],axis=1)-F.pole)@F.dO.T+F.dP
    vfd=(M.frame(t+dt).push(qt,d)[0]-M.frame(t-dt).push(qt,d)[0])/(2*dt)
    # The inverse chart returns the original material unit. local() expects its other three fields.
    T=rng.normal(size=(2,len(u),3))*.14;p[1:3]=T;phys=F.rate(p)
    def evaluate(a,b):
        test=p.copy();test[0]=p[0]+a*T[0]+b*T[1];return F.rate(test)[0]
    eps=1.e-5;h=2.e-4
    dv=max(np.max(abs((evaluate(eps,0)-evaluate(-eps,0))/(2*eps)-phys[1])),
           np.max(abs((evaluate(0,eps)-evaluate(0,-eps))/(2*eps)-phys[2])))
    dd=[(evaluate(h,0)+evaluate(-h,0)-2*phys[0])/h**2,
        (evaluate(h,h)-evaluate(h,-h)-evaluate(-h,h)+evaluate(-h,-h))/(4*h**2),
        (evaluate(0,h)+evaluate(0,-h)-2*phys[0])/h**2]
    hess=max(np.max(abs(x-y)) for x,y in zip(dd,phys[3:]))
    err=float(np.max(abs(vfd-vo)))
    doc.update(inverse_error=float(inv),time_direction_error=err,eulerian_first_fd=float(dv),eulerian_second_fd=float(hess))
    if inv>5.e-9 or err>3.e-6 or dv>1.e-4 or hess>.016:
        raise ArithmeticError('Screw tube or either differentiated flow did not reproduce independent point evaluations '+str(doc))


def main(a,c):
    tic=time.perf_counter();r=dict(status='validating the physical cap flow',fields=[],validation={})
    def save():
        r['seconds']=time.perf_counter()-tic
        (a.out/'summary.json').write_text(json.dumps(r,allow_nan=False)+'\n')
    save();q=c['fit'];gate=c['terminal_radius'];src=a.input
    test=flow.Motion(q,72)
    try:
        validate_frame(test,r['validation'])
    finally:
        save()
    for layout in c['layouts']:
        name=layout['name'];mm=flow.Motion(q,layout['meridian_order'])
        with np.load(src/name/'reference.npz') as z:base=z['W'].reshape(6,-1,3)
        # All computations use unchanged initial labels. Recover a complete old
        # physical field and apply the genuine new motion to its stored spatial jets.
        rows=np.arange(base.shape[1])[::layout['stride']]
        b=base[:,rows];d=b[1:3].transpose(1,0,2);g=d@d.transpose(0,2,1)
        waist=abs(b[0,:,2])<.00999;cap=np.zeros(len(rows),bool)
        ids,cp=mm.initial.inverse(b)
        if len(ids):cap[ids]=(cp[0][2].x[0]>np.cos(.83)+2.e-7)&(abs(cp[3].x[0])<8.e-8)
        for t in (.5,1.):
            with np.load(src/name/('waist-'+str(t)+'.npz')) as z:p=z['W'].reshape(6,-1,3)[:,rows]
            y,meta=mm.apply(p,t,layout['tolerance'])
            raw=measure(y,g,waist,cap)
            if gate and t==1.:y=compression(y,*gate)
            rr=measure(y,g,waist,cap)
            path=a.out/(name+'-true-two-pitched-caps-with-free-bridge-'+str(t)+'.npz')
            np.savez_compressed(path,W=y,original_ids=rows,t=t)
            r['fields'].append(dict(layout=name,t=t,ode=meta,raw=raw,actual=rr,
                    saved=dict(name=path.name,bytes=path.stat().st_size,sha256=hashlib.sha256(path.read_bytes()).hexdigest())))
            r['status']='reading independent actual surfaces';save()
    r['status']='complete';save()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for key in ('input','config','out'):p.add_argument('--'+key,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);main(a,json.loads(a.config.read_bytes()))

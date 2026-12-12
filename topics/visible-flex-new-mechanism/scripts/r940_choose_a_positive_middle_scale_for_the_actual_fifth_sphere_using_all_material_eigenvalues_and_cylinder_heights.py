"""Scale the real middle fifth-sphere sections; retain both physical endpoints and the original initial metric."""
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

import r940_replace_the_measured_fifth_sphere_metric_and_focal_hotspots_by_slow_positive_initial_surface_germs as patch


import r940_integrate_each_nearby_material_chord_of_the_actual_fifth_sphere_without_subtracting_its_world_positions as secants


def restore(world,report,score,case=None):
    report=json.loads(Path(report).read_text());rows=[v for v in report['independent'] if v['status']=='regular finite sample']
    if not rows:raise ValueError('actual independent complete fifth-sphere fields are required')
    row=min(rows,key=lambda v:(score(np.asarray(v['peak'])),v['case'][0]>=0)) if case is None else next(v for v in rows if v['case']==case)
    k,L,strength=row['case']
    if k<0:return world,row
    tags=[]
    for a in report['sets'][k]:
        y,u=a['material'];x=np.sqrt(1-y)*np.array([np.cos(2*np.pi*u),np.sin(2*np.pi*u)])
        tags.append((y,u,a['radius'],x,a['weight']))
    centers=np.asarray([v[:2] for v in tags]);first=world(0.,centers)
    def shape(t,q):
        initial=world(0.,q)
        if t==0.:return initial
        return patch.apply(world(t,q),initial,q,world(t,centers),first,tags,L,strength)[0]
    return shape,row


def perimeter(z):
    p=z[:,0,:2];d=z[:,2,:2];dd=z[:,5,:2];h=float(z[0,0,2])
    if h<=0 or np.ptp(z[:,0,2])>3.e-10:raise ValueError('the unscaled hard boundary must be a level curve')
    area=np.sum(p[:,0]*np.roll(p[:,1],-1)-p[:,1]*np.roll(p[:,0],-1))
    speed=np.linalg.norm(d,axis=1);N=np.sign(area)*d[:,::-1]*np.array([1.,-1.])/speed[:,None]
    ed=np.roll(p,-1,axis=0)-p;ell=np.sum(ed*ed,axis=1)
    outer=np.sign(area)*ed[:,::-1]*np.array([1.,-1.])/np.sqrt(ell)[:,None]
    return p,N,h,ed,ell,outer,float(np.max(abs(np.sum(N*dd,axis=1))/speed**2))


def cylinder_test(z,n,waist,R):
    p,nc,H,ed,ell,outer,K=waist
    def gap(horiz):
        low=[];high=[]
        for i in range(0,len(horiz),40):
            d=horiz[i:i+40,None,:]-p;v=np.einsum('nki,ki->nk',d,nc).max(1)
            inside=np.einsum('nki,ki->nk',d,outer).max(1)<=0.
            w=np.clip(np.einsum('nki,ki->nk',d,ed)/ell,0.,1.);a=d-w[:,:,None]*ed
            dist=np.sqrt(np.min(np.sum(a*a,axis=2),axis=1))
            low.extend(v);high.extend(np.where(inside,-dist,dist))
        lo=np.asarray(low);hi=np.asarray(high)
        if np.any(lo>hi+3.e-9):raise ValueError('hard support and the inner polygon disagree')
        return lo,hi
    def deficit(lo,hi,dz):
        return 1.-np.hypot(np.maximum.reduce((lo,-hi,np.zeros_like(lo))),dz)/R
    x=z[:,0];a,b=gap(x[:,:2]);dz=np.maximum(abs(x[:,2])-H,0.)
    excess=[];feet=[]
    for sign in (-1.,1.):
        # This ordinary cylinder-source test uses the real inward and outward offset
        # support functions. Its inward branch additionally needs R K_waist<1.
        m=deficit(a-sign*R,b-sign*R,dz);excess.append(float(m.max()));feet.append(int(m.argmax()))
        v=x+sign*R*n;lo,hi=gap(v[:,:2])
        m=deficit(lo,hi,np.maximum(abs(v[:,2])-H,0.));excess.append(float(m.max()));feet.append(int(m.argmax()))
    return max(excess),feet,R*K


def cylinder_ratio(x,n,waist,r):
    p,nc,H,_,_,_,K=waist
    best=r*K;foot=0
    for i in range(0,len(x),40):
        a=x[i:i+40];nn=n[i:i+40];d=p[None,:,:]-a[:,None,:2];h=np.sum(d*d,axis=2)
        l=np.broadcast_to(-H-a[:,2:3],h.shape);u=np.broadcast_to(H-a[:,2:3],h.shape)
        A=np.einsum('ijk,ik->ij',d,nn[:,:2]);B=nn[:,2:3]
        root=np.hypot(A,B*np.sqrt(h));v=-A-np.copysign(root,A)
        first=np.divide(v,B,out=np.full_like(A,np.inf),where=B!=0.)
        second=np.divide(-B*h,v,out=np.zeros_like(h),where=v!=0.)
        for t,which in [(np.clip(0.,l,u),0),(l,1),(u,1),(np.clip(first,l,u),1),(np.clip(second,l,u),1)]:
            val=abs(A+B*t) if which else abs(np.einsum('ijk,jk->ij',d,nc))
            den=h+t*t;z=np.divide(2*r*val,den,out=np.zeros_like(val),where=den>1.e-24)
            if z.max()>best:best=float(z.max());foot=i+np.unravel_index(z.argmax(),z.shape)[0]
    return best,int(foot)


def clock(t,m,M,g,knots):
    j=np.clip(np.searchsorted(knots,t,side='right')-1,0,len(knots)-2);u=(t-knots[j])/(knots[j+1]-knots[j])
    n=len(knots);I=np.eye(n);W=np.zeros((len(t),n));idx=np.arange(len(t));W[idx,j]=1-u;W[idx,j+1]=u
    max_geometry=max(1.,float(max(g[0],g[-1])));zero=np.zeros_like(W);D=I[1:]-I[:-1]
    def feasible(e):
        Mx=[np.hstack((-W,zero)),np.hstack((W,zero)),np.hstack((D,-I[:-1])),np.hstack((-D,-I[:-1]))]
        by=[np.log(max_geometry/g),.5*np.log((1+e)/M),np.zeros(n-1),np.zeros(n-1)]
        if e<1.:
            Mx.append(np.hstack((-W,zero)));by.append(.5*np.log(m/(1.-e)))
        return linprog(np.r_[np.zeros(n),np.ones(n)],A_ub=np.vstack(Mx),b_ub=np.concatenate(by),
                       bounds=[(0.,0.)]+[(None,None)]*(n-2)+[(0.,0.)]+[(0.,None)]*n,method='highs')
    lo=0.;hi=1.
    for _ in range(30):
        if feasible(hi).success:break
        hi*=2
    else:raise ValueError('no recoverable finite scaling clock')
    for _ in range(40):
        mid=(lo+hi)/2
        if feasible(mid).success:hi=mid
        else:lo=mid
    ans=feasible(hi+1.e-6)
    if not ans.success:raise ArithmeticError('no coefficients for the stated scale window')
    return dict(knots=knots.tolist(),log_scale=ans.x[:n].tolist(),work_epsilon=hi,work_geometry=max_geometry)


def run(world,report,grid,cylinder,contact,r,out,times,score):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    folders=json.loads(Path(report).read_text());cases=[v for v in folders['independent'] if v.get('status')=='regular finite sample']
    testq=secants.canonical(grid(17,35,.421,[p for v in cases for row in v['feet'] for p in row]))
    tt=np.unique(np.r_[0.,.27,.53,.79,1.,np.concatenate([np.asarray(v['times'])[np.argmax(np.asarray(v['rows']),axis=0)] for v in cases])])
    ranked=[]
    for member in cases:
        shape,old=restore(world,report,score,member['case']);ref=shape(0.,testq);sections=[]
        for t in tt:
            z=ref if t==0. else shape(float(t),testq)
            pk,aux=secants.contact(z,ref,r,cylinder(float(t),testq),testq,t,shape,contact)
            sections.append(dict(t=float(t),values=pk.tolist(),secants=aux['secants']))
        peak=np.max([a['values'] for a in sections],axis=0)
        ranked.append(dict(case=old['case'],peak=peak.tolist(),rows=sections,score=float(score(peak))))
        print('RESOLVED FIFTH GERMS ALL ORDERED FEET',old['case'],peak.tolist(),max(sections,key=lambda a:a['secants']['raw'])['secants'],flush=True)
        f=out/'stable-secants-on-real-fifth-sphere-germ-candidates.json';f.write_text(json.dumps(ranked,separators=(',',':')))
    chosen=min(ranked,key=lambda v:(v['score'],v['case'][0]>=0))
    shape,old=restore(world,report,score,chosen['case'])
    dest=out/'true-positive-middle-scales-of-the-fifth-sphere-and-all-cylinder-heights.json'
    rec=dict(parent_case=old['case'],parent_peak=old['peak'],r=r,work=[],clock=[],independent=[])
    def save():
        f=dest.with_suffix('.partial');f.write_text(json.dumps(rec,separators=(',',':')));f.replace(dest)
    oldt=np.asarray(old['times']);hot=np.asarray(old['feet']).reshape(-1,2).tolist()
    knots=np.unique(np.r_[times,oldt[np.argmax(np.asarray(old['rows']),axis=0)]])
    if knots[0]!=0. or knots[-1]!=1.:raise ValueError('both exact endpoint sections are required')
    def price(n,m,frac,tt,angular,more,auditing):
        q=secants.canonical(grid(n,m,frac,hot+list(more)));ref=shape(0.,q)
        T=ref[:,1:3];W=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
        rim_q=np.c_[np.zeros(angular),np.arange(angular)/angular]
        for t in tt:
            z=ref if t==0. else shape(float(t),q);pk,aux=secants.contact(z,ref,r,cylinder(float(t),q),q,t,shape,contact)
            A=W@z[:,1:3];e=np.linalg.eigvalsh(A@A.swapaxes(1,2))
            waist=perimeter(shape(float(t),rim_q));kg,i=cylinder_ratio(z[:,0],aux['N'],waist,r)
            mi=float(e[:,0].min());ma=float(e[:,1].max());geo=float(max(kg,pk[1],pk[2]))
            where=[q[j].tolist() for j in [i,np.argmax(aux['gram_error']),np.argmax(aux['focal']),np.argmax(aux['dscore'])]]
            row=dict(t=float(t),m=mi,M=ma,focal=float(pk[1]),ordinary=float(pk[2]),full_cylinder=kg,geometry=geo,sites=where,secants=aux['secants'])
            if not auditing:
                rec['work'].append(row);save();continue
            all_rows=[]
            for i,chosen in enumerate([None]+rec['clock']):
                s=1. if chosen is None else float(np.exp(np.interp(t,chosen['knots'],chosen['log_scale'])))
                g,feet,k0=cylinder_test(z,aux['N'],waist,r/s)
                all_rows.append(dict(model=i-1,scale=s,gram=max(abs(s*s*mi-1),abs(s*s*ma-1)),geometry=geo/s,
                                     focal=float(pk[1]/s),ordinary=float(pk[2]/s),cylinder=kg/s,
                                     all_angle_deficit=g,hard_focal=k0,cap_feet=[q[j].tolist() for j in feet]))
            row['models']=all_rows;rec['independent'].append(row);save()
    work=np.unique(np.r_[knots,oldt,.5*(times[:-1]+times[1:])]);price(19,41,.526,work,384,[],False)
    t,m,M,g=[np.array([q[k] for q in rec['work']]) for k in ('t','m','M','geometry')]
    for grid0 in (knots,work):
        ans=clock(t,m,M,g,grid0)
        if not any(w['knots']==ans['knots'] for w in rec['clock']):rec['clock'].append(ans)
    save()
    new=np.unique(np.r_[work,.37*work[:-1]+.63*work[1:]])
    more=np.unique(np.asarray([v for w in rec['work'] for v in w['sites']]).round(12),axis=0)
    price(27,55,.713,new,704,more,True)
    for j in range(1+len(rec['clock'])):
        data=[q['models'][j] for q in rec['independent']]
        print('INDEPENDENT FIFTH SPHERE END-FIXED WHOLE-SURFACE SCALE',j-1,
              {k:max(v[k] for v in data) for k in ('gram','geometry','focal','ordinary','cylinder','all_angle_deficit','hard_focal')},
              data[0]['scale'],data[-1]['scale'],flush=True)
    return rec

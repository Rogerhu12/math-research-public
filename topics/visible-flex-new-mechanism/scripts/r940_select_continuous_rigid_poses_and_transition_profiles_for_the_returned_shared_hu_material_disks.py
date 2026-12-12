"""Fit actual transition two-jets while preserving the common Hu cap disks and their induced initial metric."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.spatial.transform import Rotation

import r940_copy_the_exposed_registered_centers_of_the_returned_hu_cap_into_open_material_disks_of_the_initial_sphere as disks


def multiplied(w, x):
    return np.stack([disks.actual.mul(w, x[:, :, j]) for j in range(3)], axis=-1)


def profile(w, eta):
    square=disks.actual.mul(w,w)
    return w+eta*(w-square)


def differential(z):
    g=z[1:3].transpose(1,0,2)
    whiten=np.linalg.inv(np.linalg.cholesky(g@g.swapaxes(1,2)))
    gi=whiten.swapaxes(1,2)@whiten
    h=z[[3,4,4,5]].transpose(1,0,2).reshape(-1,2,2,3)
    gamma=np.einsum('nijk,nlk,nlm->nijm',h,g,gi)
    jac=np.linalg.norm(np.cross(z[1],z[2]),axis=1)
    return whiten,gamma,jac


def rows(z, active, whiten, gamma, weight, scale):
    h=z[[3,4,4,5]][:,active].transpose(1,0,2).reshape(-1,2,2,3)
    d=z[1:3,active].transpose(1,0,2)
    h-=np.einsum('nijm,nmk->nijk',gamma,d)
    cov=np.einsum('nai,nijk,nbj->nabk',whiten,h,whiten)
    M=np.concatenate((z[0,active,None,:]/scale,whiten@d,(.4*scale*cov).reshape(-1,4,3)),axis=1)
    return (M*weight[:,None,None]).reshape(-1,3)


def fit_section(z, templates, dr, scale):
    whiten,gamma,jac=differential(z);rot=[];shapes=[];prices=[]
    for i,w,terminal,frame in templates:
        base=disks.tangent_frame(z,i).T@frame
        inside=(w[0]>1.e-9)&(w[0]<1.-1.e-9)
        if np.count_nonzero(inside)<3:
            rot.append([0.,0.,0.]);shapes.append(0.);prices.append([0.,0.,0]);continue
        target=z.copy();target[0]-=z[0,i]
        W=whiten[inside];G=gamma[inside];wt=np.sqrt(dr[inside]*jac[inside])
        def values(a):
            return rows(a,inside,W,G,wt,scale)
        best=np.inf;start=None;best_v=None;best_eta=0.
        for eta in (0.,-.85,.85,-.425,.425):
            chi=profile(w,eta)
            X=values(multiplied(chi,terminal))
            Y=values(multiplied(chi,target))
            U,_,Vh=np.linalg.svd(Y.T@X)
            Q=(U*np.array([1.,1.,np.linalg.det(U@Vh)]))@Vh
            rv=Rotation.from_matrix(Q@base.T).as_rotvec()
            nv=np.linalg.norm(rv)
            if nv>.72:rv*=.72/nv
            for gain in ((0.,.5,1.) if eta==0. else (.5,1.)):
                rel=gain*rv
                pose=Rotation.from_rotvec(rel).as_matrix()@base
                cost=np.sum((X@pose.T-Y)**2)
                if start is None:start=float(cost)
                if cost<best:
                    best=float(cost);best_v=rel.tolist();best_eta=eta
        rot.append(best_v);shapes.append(best_eta);prices.append([start,best,int(inside.sum())])
    return rot,shapes,prices


def new_world(z, templates, stored, gain, t):
    knots=np.array(stored['times'])
    r=np.asarray(stored['rotations']);c=np.asarray(stored['profiles'])
    k=int(np.clip(np.searchsorted(knots,t,side='right')-1,0,len(knots)-2));b=(t-knots[k])/(knots[k+1]-knots[k])
    # This turn of the original tangent frame is one continuous world rotation;
    # the convex polynomial profile is monotone for every coefficient in [-1,1].
    rv=gain*((1-b)*r[k]+b*r[k+1]);eta=gain*((1-b)*c[k]+b*c[k+1])
    Y=z.copy()
    for j,(i,w,X,F) in enumerate(templates):
        Q=Rotation.from_rotvec(rv[j]).as_matrix()@(disks.tangent_frame(z,i).T@F)
        v=X@Q.T;v[0]+=z[0,i];v-=z
        Y+=multiplied(profile(w,eta[j]),v)
    return Y



def clip(vertices, A, b):
    if not len(vertices):return vertices
    out=[];p=vertices[-1];v=float(A@p+b)
    for q in vertices:
        w=float(A@q+b)
        if (v<0.)!=(w<0.):out.append((w*p-v*q)/(w-v))
        if w>=0.:out.append(q)
        p=q;v=w
    return np.asarray(out)


def angular_rows(ring, angles):
    nu=ring.shape[1]
    f=np.fft.rfftfreq(nu)*nu
    w=np.exp(1j*angles[:,None]*f)/nu
    w[:,1:]*=2
    if nu%2==0:w[:,-1]*=.5
    return np.einsum('af,jfk->jak',w,np.fft.rfft(ring,axis=1)).real


def support_budget(position, rr, nu, tags, cap, flag):
    z=position.reshape(6,len(rr),nu,3);out=[]
    for r,a,h,k,phase,_ in tags:
        best={'area':0.};i=int(np.argmin(abs(rr-r)));ip=int(round(nu*phase))%nu
        origin=z[0,i,ip];tangent=z[1,i,ip];normal=flag*np.cross(tangent,z[2,i,ip]);normal/=np.linalg.norm(normal)
        e1=tangent/np.linalg.norm(tangent);frame=np.stack((e1,np.cross(normal,e1),normal))
        for width in (.20,.275,.35):
            # Exact parameter part of the plateau test, then a sampled chord-part test.
            if width**2+2*(1-np.cos(width*k))/k**2>.25:continue
            sample=np.flatnonzero(abs(rr-r)<=width*h+2.e-13)
            if len(sample)<3 or rr[sample[0]]>=r or rr[sample[-1]]<=r:continue
            angles=a+np.linspace(-width*k,width*k,21)
            jets=np.stack([angular_rows(z[:,j],angles) for j in sample],axis=1)
            X=jets[0]-origin
            max_dist=np.linalg.norm(X,axis=2).max()
            if max_dist>=.49*cap:continue
            N=flag*np.cross(jets[1],jets[2]);N/=np.linalg.norm(N,axis=2)[:,:,None]
            edges=np.concatenate((X[0],X[-1],X[1:-1,0],X[1:-1,-1]))@frame.T
            normals=N.reshape(-1,3)@frame.T
            if min(edges[:,2])<=0. or min(normals[:,2])<=0.:continue
            # Each row tests the full direction polygon. Between-station support margins
            # need a separate interval enclosure before this candidate area is a bound.
            limit=.48
            poly=np.array([[-limit,-limit],[limit,-limit],[limit,limit],[-limit,limit]])
            for B in (edges,normals):
                for row in B:
                    poly=clip(poly,row[:2],row[2]); 
                    if len(poly)<3:break
                if len(poly)<3:break
            if len(poly)<3:continue
            v=np.column_stack((poly,np.ones(len(poly))));v/=np.linalg.norm(v,axis=1)[:,None];u=np.roll(v,-1,axis=0)
            area=float(np.sum(2*np.arctan2(np.cross(v,u)[:,2],1+v[:,2]+u[:,2]+np.sum(v*u,axis=1))))
            if area>best['area']:
                best=dict(area=area,radial=[float(rr[sample[0]]),float(rr[sample[-1]])],angular_half=width*k,
                          smallest_boundary_dot=float(np.min(edges[:,2])),minimum_normal_dot=float(np.min(normals[:,2])),
                          max_chord=float(max_dist),direction_polygon=poly.tolist())
        out.append(best)
    return out

def run(c,parent,make,geometry,rs):
    name='shared-true-open-hu-material-disks-with-a-released-induced-initial-metric.json'
    previous=json.loads(next(parent.rglob(name)).read_text())
    if 'literal_material_clock' not in previous or not previous['independent']:
        raise ValueError('a completed independent material-disk world with its own saved clock is required')
    physical,old,knot,chosen=disks.chord.restore_saved(parent,make)
    tested=[s for s in previous['independent'] if s['field']>=0]
    def score(s):
        return max(max(row[k] for k in ('focal','ordinary','opposite','rim')) for row in s['sections'])
    best=min(tested,key=score);field=previous['fields'][best['field']]
    tags=field['tags'];cap=field['template_cap'];rad=c['tube'];flag=c['flag']
    index=sorted(set([0.,.25,.5,.75,1.]+[max(best['sections'],key=lambda z:z[k])['t'] for k in ('gram','focal','ordinary','rim')]))
    hist=dict(actual_parent=chosen['label'],field=best['field'],patches=tags,template_cap=cap,tube=rad,
              literal_material_clock=previous['literal_material_clock'],times=index,rotations=[],profiles=[],objective=[],independent=[])
    out=c['out']/'continuous-hu-patch-poses-and-transition-coefficients-of-the-new-initial-metric.json'
    def save():
        tmp=out.with_suffix('.partial');tmp.write_text(json.dumps(hist,separators=(',',':')));tmp.replace(out)
    def world(n,nu,rr,times):
        data=physical(n,nu,rr,times,rad);rr=data[0.][1].radii
        basis=disks.phase_jet(*map(np.asarray,hist['literal_material_clock']),rr)
        z={t:disks.complete(b[1],t,old,basis) for t,b in data.items()}
        return z,rr
    centers=np.asarray([a[0] for a in tags]);extra=np.array(c['Plate'].SPANS).ravel()
    rr=np.unique(np.r_[rs,centers,extra,np.linspace(.00134,1.0589,81)])
    z,rr=world(157,128,rr,index)
    _,templates=disks.install({1.:z[1.]},rr,128,tags,cap)
    d=np.repeat(np.gradient(rr),128)
    for t in index:
        if t==1.:
            r=np.zeros((len(tags),3)).tolist();e=np.zeros(len(tags)).tolist();p=[]
        else:r,e,p=fit_section(z[t],templates,d,cap)
        hist['rotations'].append(r);hist['profiles'].append(e);hist['objective'].append(p);save()
    print('TRANSITION COST BEFORE AND AFTER THE TRUE SO3 AND PROFILE FIT',[[float(sum(x[0] for x in p)),float(sum(x[1] for x in p))] for p in hist['objective']],flush=True)
    del z,templates
    ft=np.unique(np.r_[index,knot,.57*knot[:-1]+.43*knot[1:]])
    rr=np.unique(np.r_[rs,centers,extra,np.linspace(.00107,1.059,111)])
    z,rr=world(203,192,rr,ft);_,templates=disks.install({1.:z[1.]},rr,192,tags,cap)
    residual={t:new_world(z[t],templates,hist,1.,t)-z[t] for t in ft}
    largest=0.
    for t in ft:
        tangents=z[t][1:3].transpose(1,0,2);d=residual[t][1:3].transpose(1,0,2)
        W=np.linalg.inv(np.linalg.cholesky(tangents@tangents.swapaxes(1,2)));d=W@d
        largest=max(largest,float(np.sqrt(np.linalg.eigvalsh(d@d.swapaxes(1,2))[:,-1]).max()))
    hist['measured_relative_tangent_change']=largest;save()
    tests=[(0.,1.),(1.,1.)]+[(1.,min(1.,b/max(1.e-15,largest))) for b in (.16,.44,.78)]
    core=np.any(np.array([(w[0]==1.)&np.all(w[1:]==0.,axis=0) for _,w,*_ in templates]),axis=0)
    for gain,strength in tests:
        def apply(t):
            if gain==1.:return z[t]+strength*residual[t]
            return new_world(z[t],templates,hist,gain,t)
        ref=apply(0.);row=[]
        T=ref[1:3,core].transpose(1,0,2);G=T@T.swapaxes(1,2)
        for t in ft:
            Y=apply(t);A=Y[1:3,core].transpose(1,0,2)
            err=float(np.max(abs(A@A.swapaxes(1,2)-G)))
            if strength==1. and err>5.e-9:raise ArithmeticError(('shared disk Gram changed',float(t),gain,err))
            m=disks.measures(Y,ref,rr,192,rad,flag,t==1.);m.update(t=float(t),core_absolute_gram=err);row.append(m)
        hist['independent'].append(dict(gain=gain,strength=strength,sections=row));save()
        print('INDEPENDENT HU CAP WITH TRUE ROTATING PATCHES AND A RECORDED INITIAL GRAM',gain,strength,{k:max(q[k] for q in row) for k in ('gram','focal','ordinary','opposite','rim','forced','core_absolute_gram')},row[0]['positive_area'],row[-1]['signed'],flush=True)

    sample=np.unique(np.r_[rs,centers,extra,np.concatenate([p[0]+p[2]*np.linspace(-.35,.35,11) for p in tags])])
    data,rr=world(197,192,sample,[0.,1.])
    coverage=support_budget(data[1.],rr,192,tags,cap,flag)
    hist['sampled_material_contributions']=coverage;save()
    print('SAMPLED AVAILABLE POSITIVE GAUSS AREA ON DISJOINT RIGID CORES',sum(q['area'] for q in coverage),[q['area'] for q in coverage],flush=True)


if __name__=='__main__':
    parent=Path(sys.argv[-1])
    def start(c):
        c['capture_complete_material_jets']=True
        return disks.actual.run(c,parent,continuation=run)
    disks.actual.world.main(sys.argv[1:-1],experiment=start)

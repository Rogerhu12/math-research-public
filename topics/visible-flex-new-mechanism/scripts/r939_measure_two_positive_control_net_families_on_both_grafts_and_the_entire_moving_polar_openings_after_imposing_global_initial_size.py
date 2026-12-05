"""Reconstruct closed moving physical sections from certified horizontal radii and measure both grafts, two normal balls, and the initial material tensor."""
import argparse
import hashlib
import json
import time
from pathlib import Path

import numpy as np
from scipy.spatial import ConvexHull
from scipy.spatial.distance import cdist
import r939_rebuild_convex_physical_height_sections_from_positive_certified_fourier_curvature_controls_and_enforce_the_initial_ball_and_slab_by_two_polar_gauges as model

finite=model.finite
op=finite.old

def weights(t):
    i=min(int(np.floor(4*t)),3)
    s=4*t-i
    v=s**3*(10-15*s+6*s*s)
    w=np.zeros(5);w[i:i+2]=[1-v,v]
    return w

def geometry(W):
    X,T,U,A,V,C=W
    N=np.cross(U,T);N/=np.linalg.norm(N,axis=-1)[:,None]
    tangent=np.stack((T,U),axis=1)
    I=tangent@tangent.transpose(0,2,1)
    Q=np.linalg.inv(np.linalg.cholesky(I))
    II=-np.stack([np.einsum('ij,ij->i',N,Y) for Y in (A,V,V,C)],axis=-1).reshape(-1,2,2)
    K=np.linalg.eigvalsh(Q@II@Q.transpose(0,2,1))
    hor=U[:,0]*C[:,1]-U[:,1]*C[:,0]
    radius=np.sum(U[:,:2]**2,axis=1)**1.5/hor
    return X,N,K,radius

def lower_rows(native,ta,n):
    end=int(np.argmin(abs(native['t']-ta)))
    ids=np.unique(np.r_[np.arange(0,end+1,2),end])
    Y=native['jets'][ids,:,::max(1,len(native['u'])//n)].transpose(1,0,2,3).reshape(6,-1,3)
    N=np.cross(Y[2],Y[1]);N/=np.linalg.norm(N,axis=1)[:,None]
    return np.vstack([Y[0],[[0.,0.,0.]]]),N

def physical_grid(S,n,m,phase):
    lo,hi=S.lo,S.hi
    unit=np.array([0.,.002,.012,.03,.07,.14,.23,.36,.48,.57,.67,.79,.91,.966,.991,1.])
    z=np.unique(np.r_[np.linspace(lo-.006,lo,5),
       lo+(hi-lo)*(np.arange(n)+phase)/(n+.02),
       lo+S.o['lower_collar']*unit, hi-S.o['upper_collar']*unit,
       hi+(S.body.H-hi)*np.r_[np.linspace(0.,.97,13),.988,.997,.9993]])
    Z,T=np.meshgrid(z,2*np.pi*(np.arange(m)+phase)/m,indexing='ij')
    z,t=Z.ravel(),T.ravel()
    if S.time<S.o['unlock_time']:
        W,d=S.evaluate(model.J(z,1.,0.),model.J(t,0.,1.))
        X,N,K,rho=geometry(W)
        chart='position bearing'
    else:
        H=S.section(z,t);X,N,K,_=op.physical.normal_data(H,z,t);rho=H[5]
        d={};chart='horizontal normal angle'
    return z,t,X,N,K,rho,chart,d

def inspect(S,native,n,m,phase):
    z,t,X,N,K,rho,chart,d=physical_grid(S,n,m,phase)
    Y,nn=lower_rows(native,S.body.wide.ta,m);Y[-1,-1]=S.body.H
    hh=(Y,np.vstack([nn,[[0.,0.,1.]]]))
    pairs=[]
    for sg,i,j,_,depth,base in op.contacts(X,N,hh,.3):
        k=int(np.argmax(depth));ix=[int(i[k]),int(j[k])]
        pts=np.vstack((X,Y));a=[]
        for u in ix:
            p=pts[u%base].copy()
            if u>=base:p[2]*=-1.
            a.append(p.tolist())
        pairs.append(dict(sign=sg,penetration=float(depth[k]),ends=a,
                     free=[bool(S.lo<p[2] and p[2]<S.hi) or bool(S.lo<-p[2] and -p[2]<S.hi) for p in a]))
    kmin=np.unravel_index(np.argmin(K),K.shape);kmax=np.unravel_index(np.argmax(K),K.shape)
    allx=np.vstack((X,Y))
    report=dict(time=S.time,chart=chart,gauge=d,points=len(z),curvature=[float(K[kmin]),float(K[kmax])],
                sites=[[float(z[i]),float(t[i])] for i,j in (kmin,kmax)],collar_heights=[S.lo,S.hi],
                horizontal_radius_min=float(rho.min()),pairs=pairs,origin_radius=float(np.linalg.norm(allx,axis=1).max()),
                weak=float(np.max(abs(allx[:,1]))))
    if S.time==0.:
        P=np.vstack((allx,allx*[1,1,-1]));P=P[ConvexHull(P).vertices]
        report['sample_diameter']=float(max(cdist(P[j:j+256],P).max() for j in range(0,len(P),256)))
    return report,dict(z=z,t=t,X=X,N=N,K=K,rho=rho)

def main():
    p=argparse.ArgumentParser()
    for k in ('config','input','out'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();cfg=json.loads(a.config.read_bytes());o=cfg['polar_gauges'];a.out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='start',families=[])
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        (a.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def save(name,**arrays):
        path=a.out/name;np.savez_compressed(path,**arrays);s=path.read_bytes()
        return dict(name=name,bytes=len(s),sha256=hashlib.sha256(s).hexdigest())
    def read(slot,key):return op.prior.before.read(a.input/slot,cfg[slot][key])
    try:
        native=read('native','samples')
        nets=[read('joint_return','net'+str(i)) for i in range(5)]
        amp=[read('moment_return','amp'+str(i))['amp'] for i in range(5)]
        opts=cfg['outer_transport']
        F=op.physical.transport.Family(native,cfg['shifted']['ring'],nets,amp,cfg['moving_center_spectra'],.48,opts)
        old1=read('physical_return','controls');old2=read('finite_return','controls');labels=finite.Labels()
        def sources(time):
            w=weights(time);raw,l,_=F.field(time);b=op.physical.Bridge(raw,opts)
            a0=op.Bridge(b,op.Modes(b.body,F.r),w@old1['shape'])
            return b.body,l,finite.Body(a0,finite.Space(b.body,F.r),w@old2['shape'])
        B,m=model.choose_basis(o['order']);cert=model.Positive(m,o['arb_cells'])
        samples=[]
        for i in range(5):
            b,_,pre=sources(i/4);lo,hi=model.endpoints(b);s=model.sample(b,pre,m,o['fit_radial'],o['fit_angular'])
            samples.append((hi-lo,s))
        doc.update(status='all five previously stored fields read at new physical heights');write()
        for run,reg in enumerate(o['strengths']):
            item=dict(strength=reg,anchors=[],world=[],material=[])
            doc['families'].append(item);C=[]
            for i,(span,s) in enumerate(samples):
                if run==0:
                    prev=read('gauge_partial','net'+str(i));rows=prev['controls'];raw=prev['raw'];stats=prev['cert']
                    if not np.array_equal(m,prev['m']) or not np.array_equal(B.t,prev['knots']):raise ValueError('Saved horizontal certificate basis differs')
                else:
                    raw=model.net_fit(B,m,span,s,reg);rows,stats=cert.certify(raw,o['positive_floor'])
                C.append(rows)
                item['anchors'].append(dict(time=i/4,lowest=min(p[2] for p in stats),min_multiplier=min(p[1] for p in stats),
                    table=save(f'gauge-net-{run}-{i}.npz',controls=rows,raw=raw,cert=np.array(stats),knots=B.t,m=m)))
            C=np.stack(C);base={};old_material={}
            if run==0:
                previous=json.loads((a.input/'gauge_early'/'summary.json').read_bytes())['families'][0]
                item['world']=previous['world']
                item['material']=previous['material']
                old_material={g['time']:g for g in item['material']}
                for v in range(2):
                    mat=read('gauge_early','base'+str(v));base[v]=(mat['G'],op.prior.area(mat['W'],mat['x']))
            for j,time0 in enumerate(o['times']):
                if run==0 and (time0 not in o['material_times'] or time0 in old_material):continue
                b,l,_=sources(time0);w=weights(time0);S=model.Section(b,B,m,np.einsum('f,fij->ij',w,C),o,time0)
                if run:
                    info,arr=inspect(S,native,o['world_radial'],o['world_angle'],.381)
                    info['file']=save(f'gauge-world-{run}-{j}.npz',**arr);item['world'].append(info);write()
                if time0 in o['material_times']:
                    mr=dict(time=time0,layouts=[])
                    for v,(nx,na,ph) in enumerate(((47,60,0.),(64,77,.337))):
                        x0=np.unique(np.r_[0.,(np.arange(nx)+.47)/nx,1.,.0007,.006,.021,.968,.989,.9992])
                        x,u=np.meshgrid(x0,2*np.pi*(np.arange(na)+ph)/na,indexing='ij')
                        W,extra=finite.actual(S,l,[w@V for V in old1['labels']],[w@V for V in old2['labels']],labels,x,u)
                        G=op.prior.base.earlier.gram(W);ar=op.prior.area(W,x)
                        if time0==0.:base[v]=(G,ar)
                        interval=op.prior.base.earlier.relative(base[v][0],W)
                        L=b.L;uu=u[0];conv=np.array([1.,L,1.,L*L,L,1.])[:,None,None]
                        left=F.wide.raw(np.full(len(uu),F.wide.ta),uu+b.beta)
                        right=b.cap.upper(np.full(len(uu),L),uu,L)
                        mr['layouts'].append(dict(relative=interval,area_ratio=ar/base[v][1],chart=extra,
                             hard=[np.max(abs(W[:,k]-Y*conv),axis=(1,2)).tolist() for k,Y in ((0,left),(-1,right))],
                             file=save(f'gauge-material-{run}-{j}-{v}.npz',x=x,u=u,W=W,G=G)))
                    item['material'].append(mr);write()
            # Different angular/radial nodes at both grafts for the two endpoints and central times.
            item['held']=[]
            for i in range(5):
                b,l,_=sources(i/4);S=model.Section(b,B,m,C[i],o,i/4)
                z0,ar=inspect(S,native,o['world_radial']+13,o['world_angle']+25,.617)
                z0['file']=save(f'gauge-held-{run}-{i}.npz',**ar)
                item['held'].append(z0);write()
        doc.update(status='complete',scope='Directed positive Fourier control radii cover all interior height and time by the two nonnegative partitions. The physical donor-graft curvature, measured metric, diameter and two rolling balls are independently sampled. The two full material openings and the gauge size bounds have separate geometric proofs.');write()
    except BaseException as exc:
        doc.update(status='partial',issue=repr(exc));write();raise
if __name__=='__main__':main()

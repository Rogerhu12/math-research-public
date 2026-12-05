"""Read new true outer spheres at independent times with both actual material labels and both oriented ball witnesses."""
import argparse, hashlib, json, time
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull
from scipy.spatial.distance import cdist
import r939_close_the_whole_widening_polar_receiver_by_a_constant_meridian_radius_and_use_its_real_parallel_in_every_mirror_normalized_section as new
import r939_measure_two_positive_control_net_families_on_both_grafts_and_the_entire_moving_polar_openings_after_imposing_global_initial_size as audit
op=new.op;old=new.old;finite=old.finite

def measures(S,n,wide,tau,r,nr,na,phase):
    z,t=old.grid(S,nr,na,phase,True)
    H=S.center(z,t)
    C,N,K,qz=op.physical.normal_data(H,z,t)
    X=C+r*N;M=(1+r*K)
    NN=N*np.sign(M.prod(axis=1))[:,None]
    row=old.summary(H,z,t,r)
    idxs=[qz.argmax(),K[:,0].argmin(),qz.argmin()]
    row['sites']=[[float(z[i]),float(t[i]),H[:,i].tolist(),K[i].tolist()] for i in idxs]
    P,PN=audit.lower_rows(n,wide.ta,na)
    ph=2*np.pi*(np.arange(na)+phase)/na
    def capcut(S0,hgt):
        B=S0.section(np.full_like(ph,hgt),ph)
        return hgt-r*B[1]/np.hypot(1.,B[1])
    U=capcut(S.right,S.zr);L=capcut(S.left,S.zl)
    zs=U[None,:]+np.r_[0.,np.linspace(.018,.97,18),.996,.999][:,None]*(S.body.H-U[None,:])
    uf=np.broadcast_to(ph,zs.shape).ravel();zs=zs.ravel()
    cap=S.receiver.section(zs,uf);xc,nc,_,_=op.physical.normal_data(cap,zs,uf)
    zz=.104+np.linspace(0,1,12)[:,None]*(L[None,:]-.104);uu=np.broadcast_to(ph,zz.shape).ravel();zz=zz.ravel()
    sh=wide.section(zz,uu);xs,ns,_,_=op.physical.normal_data(sh,zz,uu)
    hard=np.vstack((P[:-1],xc,xs,[[0,0,S.body.H]])),np.vstack((PN,nc,ns,[[0,0,1.]]))
    if hard[0].shape!=hard[1].shape:raise ValueError("Every hard position must have its own declared normal")
    Y=np.vstack((X,hard[0]))
    row.update(time=tau,weak_halfwidth=float(abs(Y[:,1]).max()),radius=float(np.linalg.norm(Y,axis=1).max()),contacts=[])
    if tau==0.:
        v=np.vstack((Y,Y*[1,1,-1]));v=v[ConvexHull(v).vertices]
        row['initial_diameter']=float(max(cdist(v[i:i+256],v).max() for i in range(0,len(v),256)))
    for s,i,j,_,depth,ct in op.contacts(X,NN,hard,r):
        k=int(np.argmax(depth));p=[int(i[k]),int(j[k])]
        source=[(Y[i%ct]*([1.,1.,-1.] if i>=ct else [1.,1.,1.])).tolist() for i in p]
        row['contacts'].append(dict(sign=s,depth=float(depth[k]),points=source,free=[i%ct<len(X) for i in p]))
    return row,dict(z=z,phi=t,H=H,C=C,N=NN,X=X,centerK=K,outerK=K/M,qz=qz)

def main():
    pars=argparse.ArgumentParser()
    for k in ('config','input','out'):pars.add_argument('--'+k,type=Path,required=True)
    a=pars.parse_args();cfg=json.loads(a.config.read_bytes());opt=cfg['uniform_receivers']
    o=cfg['round_centers'];a.out.mkdir(exist_ok=True);start=time.perf_counter_ns();doc=dict(status='begin',families=[])
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start;(a.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def save(name,**v):
        f=a.out/name;np.savez_compressed(f,**v);s=f.read_bytes()
        return dict(name=name,bytes=len(s),sha256=hashlib.sha256(s).hexdigest())
    def read(key,k):return op.prior.before.read(a.input/key,cfg[key][k])
    try:
        n=read('native','samples');nets=[read('joint_return','net'+str(i)) for i in range(5)]
        amp=[read('moment_return','amp'+str(i))['amp'] for i in range(5)]
        F=op.physical.transport.Family(n,cfg['shifted']['ring'],nets,amp,cfg['moving_center_spectra'],.48,cfg['outer_transport'])
        first=read('physical_return','controls');second=read('finite_return','controls');labels=finite.Labels()
        wide=F.wide;u=np.linspace(0.,2*np.pi,2048,endpoint=False)
        port=wide.raw(np.full_like(u,wide.ta),u);N=np.cross(port[2],port[1]);N/=np.linalg.norm(N,axis=1)[:,None]
        for k,settings in enumerate(opt['variants']):
            T=dict(parameters=settings,frames=[]);doc['families'].append(T);initial={};write()
            r=settings['r'];left=old.ports.Donor(wide,False,r);lo=float(np.max(port[0,:,2]-r*N[:,2])+.0045)
            F.schedule=dict(cfg['outer_transport'],initial_H=settings['H0'],terminal_H=settings['H1'])
            anchors=[];templates=[];T['anchors']=anchors
            for ia in range(5):
                tau=ia/4;raw,_,_=F.field(tau)
                row=dict(time=tau);anchors.append(row)
                try:
                    body=new.Body(raw.body,o,tau,settings,left,lo,r)
                    row.update(steps=body.fit(opt),bounds=body.bounds,mirror_summary=body.info)
                    row['file']=save(f'bulk-normalized-control-{k}-{ia}.npz',weights=body.weights,knots=body.spline.t,c=body.curve.c,z=body.curve.x)
                    templates.append(body.weights.copy())
                except (ValueError,ArithmeticError) as exc:
                    row['issue']=str(exc);templates.append(None)
                write()
            if all(v is None for v in templates):continue
            defaults=next(v for v in templates if v is not None)
            for ia,w0 in enumerate(templates):
                if w0 is None:
                    good=[i for i,v0 in enumerate(templates) if v0 is not None]
                    j0=min(good,key=lambda g:abs(g-ia));templates[ia]=templates[j0].copy()
            for j,tau in enumerate(opt['times']):
                w=audit.weights(tau);raw,lab,_=F.field(tau);v=dict(time=tau);T['frames'].append(v);write()
                try:S=new.Body(raw.body,o,tau,settings,left,lo,r)
                except (ValueError,ArithmeticError) as exc:
                    v['construction_issue']=str(exc);write();continue
                S.weights=np.einsum('k,kij->ij',w,np.stack(templates))
                if S.weights.min()<-1e-12 or abs(S.weights.sum(axis=1)-1).max()>4e-13:raise ValueError('Interpolated simplex outside its positive chart')
                v.update(bulk_radius=S.receiver.b,center_bulk_radius=S.receiver.b-r,mirror_displacements=S.info,continuous_axis_data=S.bounds,center_limits=[S.zl,S.zr],
                    mirror_curve=save(f'mirror-widths-{k}-{j}.npz',c=S.curve.c,z=S.curve.x))
                g,arr=measures(S,n,wide,tau,r,opt['radial'],opt['angular'],.283)
                v['world']=g;v['field']=save(f'positive-outer-{k}-{j}.npz',**arr);write()
                if tau in opt['held']:
                    g2,arr=measures(S,n,wide,tau,r,opt['radial']+15,opt['angular']+24,.653)
                    v['held']=g2;v['held_field']=save(f'positive-outer-held-{k}-{j}.npz',**arr);write()
                else:g2=g
                if tau not in opt['material'] or min(g['smallest_offset_factor'],g2['smallest_offset_factor'])<=.018 or min(g['smallest_height_derivative'],g2['smallest_height_derivative'])<=.018:
                    continue
                v['material']=[]
                for l,(nr,na,offset) in enumerate(((29,41,.0),(37,51,.419))):
                    x=np.unique(np.r_[0.,(np.arange(nr)+.367)/nr,1.,.001,.007,.977,.995,.999])
                    xx,uu=np.meshgrid(x,PER*(np.arange(na)+offset)/na,indexing='ij')
                    try:
                        W,ch=finite.actual(S,lab,[w@b for b in first['labels']],[w@b for b in second['labels']],labels,xx,uu)
                        G=op.prior.base.earlier.gram(W);A=op.prior.area(W,xx);ell=S.body.L
                        row=dict(area=A,chart=ch,file=save(f'positive-registered-{k}-{j}-{l}.npz',W=W,G=G,x=xx,u=uu))
                        if tau==0.:initial[l]=(G,A)
                        if l in initial:row.update(relative=op.prior.base.earlier.relative(initial[l][0],W),area_ratio=A/initial[l][1])
                        f0=wide.raw(np.full_like(uu[0],wide.ta),uu[0]+S.body.beta)
                        f1=S.body.cap.upper(np.full_like(uu[0],ell),uu[0],ell)
                        conv=np.array([1,ell,1,ell*ell,ell,1])[:,None,None]
                        row['hard']=[np.max(abs(W[:,i]-v0*conv),axis=(1,2)).tolist() for i,v0 in ((0,f0),(-1,f1))]
                        v['material'].append(row)
                    except (ArithmeticError,ValueError) as exc:v['material'].append(dict(issue=repr(exc)))
                    write()
            T['status']='complete';write()
        doc['status']='complete';write()
    except BaseException as exc:doc.update(status='partial',issue=repr(exc));write();raise

PER=2*np.pi
if __name__=='__main__':main()

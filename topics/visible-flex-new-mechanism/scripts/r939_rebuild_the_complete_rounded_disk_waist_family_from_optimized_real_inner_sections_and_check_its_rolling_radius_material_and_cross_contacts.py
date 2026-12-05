"""Optimize genuine inward sections at five moving poses, then independently read all intermediate outer parallels and regular material charts."""
import argparse, hashlib, json, time
from pathlib import Path

import numpy as np
from scipy.spatial import ConvexHull
from scipy.spatial.distance import cdist
import r939_roll_the_new_rounded_receiver_and_native_waist_over_a_single_center_support_and_separate_its_negative_bending_before_comparing_the_outer_material_tensors as solve
import r939_measure_two_positive_control_net_families_on_both_grafts_and_the_entire_moving_polar_openings_after_imposing_global_initial_size as audit
op=solve.op
finite=solve.finite

def main():
    p=argparse.ArgumentParser()
    for k in ('config','input','out'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();cfg=json.loads(a.config.read_bytes());o=cfg['round_centers'];a.out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='begin',anchors=[],world=[],material=[])
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start;(a.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def save(name,**A):
        f=a.out/name;np.savez_compressed(f,**A);s=f.read_bytes()
        return dict(name=name,bytes=len(s),sha256=hashlib.sha256(s).hexdigest())
    def read(slot,key):return op.prior.before.read(a.input/slot,cfg[slot][key])
    try:
        n=read('native','samples');nets=[read('joint_return','net'+str(i)) for i in range(5)]
        amp=[read('moment_return','amp'+str(i))['amp'] for i in range(5)]
        F=op.physical.transport.Family(n,cfg['shifted']['ring'],nets,amp,cfg['moving_center_spectra'],.48,cfg['outer_transport'])
        old1=read('physical_return','controls');old2=read('finite_return','controls');L=finite.Labels()
        r=o['r'];wide=F.wide;left=solve.ports.Donor(wide,False,r)
        t=np.arange(2048)*2*np.pi/2048
        w0=wide.raw(np.full_like(t,wide.ta),t)
        N=np.cross(w0[2],w0[1]);N/=np.linalg.norm(N,axis=1)[:,None]
        lo=float(np.max(w0[0,:,2]-r*N[:,2])+.007)
        def make(t):
            raw,lab,_=F.field(t);S=solve.Body(raw.body,o,t,o['design'],left,lo,r)
            return S,lab
        def score(H,z,t,initial):
            v=solve.summary(H,z,t,r);pen=max(0.,-v['minimum_center_curvature']-1/(2*r))
            floor=max(0.,.045-v['smallest_height_derivative'])
            dim=0.
            if initial:
                dim=max(0.,float(np.max(H[0]-np.sqrt(np.maximum(0,1.199**2-z*z)))))
                weak=np.abs(t-np.pi/2)<1e-9
                if weak.any():dim+=max(0.,float(H[0,weak].max()-.4397))
            return [pen+18*floor+12*dim+35*max(0.,.008-v['center_radius_min']),v]
        C=[]
        for i in range(5):
            S,lab=make(i/4);z,t=solve.grid(S,o['radial'],o['angular'],.469)
            H0=S.base(z,t);D=S.P.rows(z,t)
            zh,th=solve.grid(S,o['radial']+13,o['angular']+9,.271)
            X0=S.base(zh,th);DH=S.P.rows(zh,th)
            row=dict(time=i/4,initial=score(H0,z,t,i==0),steps=[])
            doc['anchors'].append(row);write()
            for j in range(o['steps']):
                H=H0+np.einsum('kni,i->kn',D,S.C);Hold=X0+np.einsum('kni,i->kn',DH,S.C)
                old=score(H,z,t,i==0)[0]+score(Hold,zh,th,i==0)[0]
                ds,sl=solve.step(H,D,r,z,t,i==0,o['trust'][j],o['angles'])
                trials=[];win=None
                for alpha in (1.,.60,.32,.15,.065):
                    c=S.C+alpha*ds
                    a1=H0+np.einsum('kni,i->kn',D,c);a2=X0+np.einsum('kni,i->kn',DH,c)
                    g1=score(a1,z,t,i==0);g2=score(a2,zh,th,i==0)
                    trials.append([alpha,g1[0],g2[0],g2[1]['smallest_height_derivative'],g2[1]['minimum_center_curvature']])
                    merit=g1[0]+g2[0]
                    if min(g1[1]['center_radius_min'],g2[1]['center_radius_min'])>.002 and merit<old-1e-7 and (win is None or merit<win[0]):win=(merit,alpha,c)
                row['steps'].append(dict(slacks=sl,trials=trials,accepted=0. if win is None else win[1]));write()
                if win is None:break
                S.C=win[2]
            C.append(S.C.copy());row['last']=score(X0+np.einsum('kni,i->kn',DH,S.C),zh,th,i==0)
            row['coefficients']=save(f'rounded-center-anchor-{i}.npz',C=S.C,lo=np.array(S.zl),hi=np.array(S.zr))
            write()
        C=np.stack(C);initial={}
        for j,tau in enumerate(o['times']):
            w=audit.weights(tau);S,lab=make(tau);S.C=w@C
            z,t=solve.grid(S,o['radial']+19,o['full_angles'],.317,True)
            H=S.center(z,t);X0,N,K,_=op.physical.normal_data(H,z,t);X=X0+r*N
            factor=1+r*K;sg=np.sign(factor.prod(axis=1));Nout=N*sg[:,None]
            q=H[1]/np.hypot(1.,H[1]);outerz=z-r*q
            row=solve.summary(H,z,t,r);row.update(time=tau,z_limits=[S.zl,S.zr])
            Y,NN=audit.lower_rows(n,wide.ta,o['full_angles']);Y=Y[:-1]
            ph=2*np.pi*(np.arange(o['full_angles'])+.317)/o['full_angles']
            hh=S.right.section(np.full_like(ph,S.zr),ph);uz=S.zr-r*hh[1]/np.hypot(1.,hh[1])
            zcap=uz[None,:]+np.r_[0.,np.linspace(.02,.97,18),.994,.999][:,None]*(S.body.H-uz[None,:])
            uc=np.broadcast_to(ph,zcap.shape).ravel();zc=zcap.ravel()
            hcap=S.receiver.section(zc,uc);xc,nc,_,_=op.physical.normal_data(hcap,zc,uc)
            hh=S.left.section(np.full_like(ph,S.zl),ph);lz=S.zl-r*hh[1]/np.hypot(1.,hh[1])
            zz=.104+(lz[None,:]-.104)*np.linspace(0.,1.,11)[:,None]
            tt=np.broadcast_to(ph,zz.shape).ravel();zz=zz.ravel()
            hs=S.body.wide.section(zz,tt);xl,nl,_,_=op.physical.normal_data(hs,zz,tt)
            hard=(np.vstack((Y,xc,xl,[[0.,0.,S.body.H]])),np.vstack((NN,nc,nl,[[0.,0.,1.]])))
            allx=np.vstack((X,hard[0]));row['radius_sample']=float(np.linalg.norm(allx,axis=1).max());row['weak_sample']=float(abs(allx[:,1]).max())
            if tau==0.:
                v=np.vstack((allx,allx*[1,1,-1]));v=v[ConvexHull(v).vertices]
                row['diameter_sample']=float(max(cdist(v[k:k+256],v).max() for k in range(0,len(v),256)))
            row['contacts']=[]
            for sign,ii,jj,_,depth,count in op.contacts(X,Nout,hard,r):
                k=int(np.argmax(depth));ids=[int(ii[k]),int(jj[k])];P=[(allx[a%count]*([1,1,-1] if a>=count else [1,1,1])).tolist() for a in ids]
                row['contacts'].append(dict(sign=sign,depth=float(depth[k]),at=P,free=[a%count<len(X) for a in ids]))
            row['field']=save(f'rounded-rolling-world-{j}.npz',H=H,X=X,N=Nout,K=K/(1+r*K),z=z,u=t,outerz=outerz)
            doc['world'].append(row);write()
            if tau in o['materials'] and row['smallest_height_derivative']>.018 and row['smallest_offset_factor']>.015 and row['center_radius_min']>.002:
                feat=dict(time=tau,layouts=[]);doc['material'].append(feat)
                for v,(nx,nu,ph0) in enumerate(((30,41,.0),(38,49,.327))):
                    xx=np.unique(np.r_[0.,(np.arange(nx)+.411)/nx,1.,.001,.005,.991,.999])
                    x,u=np.meshgrid(xx,2*np.pi*(np.arange(nu)+ph0)/nu,indexing='ij')
                    try:
                        W,extra=finite.actual(S,lab,[w@a for a in old1['labels']],[w@a for a in old2['labels']],L,x,u)
                        G=op.prior.base.earlier.gram(W);ar=op.prior.area(W,x)
                        if tau==0.:initial[v]=(G,ar)
                        mat=dict(file=save(f'rounded-rolling-material-{j}-{v}.npz',W=W,G=G,x=x,u=u),area=ar,chart=extra)
                        if v in initial:
                            mat.update(relative=op.prior.base.earlier.relative(initial[v][0],W),area_ratio=ar/initial[v][1])
                        T=S.body;ell=T.L;uu=u[0];conv=np.array([1.,ell,1.,ell*ell,ell,1.])[:,None,None]
                        la=wide.raw(np.full_like(uu,wide.ta),uu+T.beta);rb=T.cap.upper(np.full_like(uu,ell),uu,ell)
                        mat['hard']=[np.max(abs(W[:,k]-V*conv),axis=(1,2)).tolist() for k,V in ((0,la),(-1,rb))]
                        feat['layouts'].append(mat)
                    except (ArithmeticError,ValueError) as exc:feat['layouts'].append(dict(issue=repr(exc)))
                write()
        doc.update(status='complete',scope='Actual offset locations are saved even for a failed regularity test; only positively oriented and height-regular rows enter the true outer material inversion. Finite center-height bounds and the actual exterior diameter/contacts are separately reported.');write()
    except BaseException as exc:doc.update(status='partial',issue=repr(exc));write();raise
if __name__=='__main__':main()

"""Joint movement of the complete spatial surfaces, their initial metric, and the registered longitudes."""
import json,time
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.spatial import cKDTree
import clarabel
import joint,register as reg,meridian as mer
from extreme import trace_inputs
from ambient_basis import WholeAmbientBasis,farthest_indices
from metric_kernel import BinaryLogMetric
from geometry_rows import RawGeometryInequalities
R=joint.R
NT=9
T=np.linspace(0,1,NT)
def adjust(p,b):
    return np.array([p[0]+b[0],p[1],p[2],p[3]+b[1],p[4]+b[2]])
def trip(M):
    return np.stack([.5*(M[:,0,0]+M[:,1,1]),.5*(M[:,0,0]-M[:,1,1]),M[:,0,1]],axis=1)
def inverse(t,x,p):
    a=x.copy()
    for _ in range(20):
        d=mer.mapping(t,a,p);r=d[:,0]-x
        if abs(r).max()<1e-12:break
        a-=np.linalg.solve(d[:,1:3].transpose(0,2,1),r[:,:,None])[:,:,0]
        a[:,0]=np.clip(a[:,0],0.,1.)
    if abs(mer.mapping(t,a,p)[:,0]-x).max()>2e-8:raise ArithmeticError('seam inverse')
    return a
class Problem:
    def __init__(self,archive):
        self.parent=reg.Body(archive);a=np.load(archive);self.p=a['parameters']
        pts=reg.grid(12,22,.27)
        sample=np.concatenate([self.parent.raw(t,pts)[:,0] for t in np.linspace(0,1,7)])
        self.hubs=sample[farthest_indices(sample,40)];self.org=sample.mean(0)
        self.shape=(5,len(self.hubs)+5,3);self.n=int(np.prod(self.shape));self.size=self.n+3
        self.foot=reg.grid(17,24,.1);self.validation=reg.grid(27,41,.565);self.held=reg.grid(33,53,.861);self.geo={}
        self.geopoints=np.concatenate([joint.grid(22,36,.61),joint.sections()]);self.geoids=None
    def basis(self,w):
        return WholeAmbientBasis(w,self.hubs,2.85,origin=self.org,linear_scale=4.,background=.005)
    def co(self,t,z):
        return np.einsum('j,jkc->kc',joint.TIME(t),z[:self.n].reshape(self.shape))
    def spatial(self,t,raw,z):
        b=self.basis(raw);return raw+b.eval(self.co(t,z)),b
    def surface(self,t,x,p,z):
        base=mer.world(self.parent,t,x,p)
        return self.spatial(t,base,z)
    def sites(self,t,p,pts,phase):
        return np.r_[pts,trace_inputs(0.,phase),inverse(t,trace_inputs(t,phase+.33),p)]
    def take(self,t,z,pts,phase,extra=None,active=0):
        p=adjust(self.p,z[-3:]);x=self.sites(t,p,pts,phase)
        if extra is not None:x=np.vstack([x,extra])
        a,ba=self.surface(t,x,p,z);b,bb=self.surface(0.,x,p,z)
        m=BinaryLogMetric(np.stack([a,b]));n0=len(pts);mx=np.max(abs(m.loge),axis=1)
        if active:
            ids=np.unique(np.r_[np.argsort(mx)[-active:],(np.arange(len(mx))*97+13)%len(mx)][:active+80])
            x=x[ids];a=a[ids];b=b[ids];ba=joint.sub(ba,ids);bb=joint.sub(bb,ids)
            m=BinaryLogMetric(np.stack([a,b]))
        return x,ba,bb,m
    def geo_at(self,t,ids=None):
        if float(t) not in self.geo:
            w=joint.source(t,self.geopoints)
            k=WholeAmbientBasis(w,self.parent.centers,3.1,origin=self.parent.origin,linear_scale=4.,background=.003)
            w=w+k.eval(np.einsum('j,jkc->kc',joint.TIME(t),self.parent.c));b=self.basis(w);self.geo[float(t)]=(w,b)
        w,b=self.geo[float(t)]
        if ids is None:return w,b
        return w[ids],joint.sub(b,ids)
    def geometry(self,z,ts):
        worst=0.;ds=[];data=[];extra=[]
        for t in ts:
            w,b=self.geo_at(t);q=w+b.eval(self.co(t,z));X=q[:,0]
            G,N,K,A=joint.metrics(q);dp,ip=cKDTree(X).query(X+R*N);dm,im=cKDTree(X).query(X-R*N);do,io=cKDTree(X-R*N).query(X+R*N)
            e=np.maximum.reduce((R*np.max(abs(K),axis=1)-1,1-dp/R,1-dm/R,1-do/(2*R)))
            peak=float(e.max());ix=int(e.argmax());j=[ix,int(ip[ix]),int(im[ix]),int(io[ix])];D=None
            if t==0 or t==1:
                D,di,dj=joint.far(X)
                if t==0:
                    DD,i,jj=joint.far(X-R*N);peak=max(peak,max(DD+2*R,D)/joint.DBAR-1);j.extend([di,dj,i,jj])
                ds.append(float(np.linalg.norm(X[-2]-X[-1])))
            if peak>1e-7:extra.append([float(t),j])
            data.append(dict(t=float(t),peak=peak,k=[float(K.min()),float(K.max())],diam=D))
            worst=max(worst,peak)
        delta=(ds[0]-ds[-1])/2;worst=max(worst,.3-delta/joint.DBAR)
        return dict(violation=worst,macro=delta,states=data,bad_sites=extra)
    def measure(self,z,pts,ts,phase):
        out=[]
        for t in ts:
            x,a,b,m=self.take(float(t),z,pts,phase);j,i=np.unravel_index(np.argmax(abs(m.loge)),m.loge.shape)
            out.append(dict(t=float(t),maxlog=float(abs(m.loge[j,i])),peak=float(abs(m.ce-1).max()),
                rms=float(np.sqrt(np.mean(m.loge[:len(pts)]**2))),point=x[j].tolist()))
        return dict(worst=max(p['maxlog'] for p in out),relative=max(p['peak'] for p in out),
            rms=float(np.sqrt(np.mean([p['rms']**2 for p in out]))),states=out)
class Work:
    def __init__(self,P,z,t,extra):
        self.P=P;self.z=z;self.t=t
        x,self.a,self.b,self.m=P.take(t,z,P.foot,.224,extra,active=215)
        pp=adjust(P.p,z[-3:]);self.mt=[]
        # The three material columns move the source foot and both material tangent derivatives.
        for idx in (0,3,4):
            inc=np.zeros(5);inc[idx]=2e-6
            plus=P.surface(t,x,pp+inc,z)[0];minus=P.surface(t,x,pp-inc,z)[0]
            self.mt.append((plus-minus)/(2*inc[idx]))
    def dw(self,d):
        a=self.a.eval(self.P.co(self.t,d));b=self.b.eval(self.P.co(0.,d))
        for i in range(3):a+=d[-3+i]*self.mt[i]
        return np.stack([a,b])
    def transpose(self,l):
        a,b=self.m.vjp(l);P=self.P
        grad=np.einsum('i,jk->ijk',joint.TIME(self.t),self.a.transpose(a))+np.einsum('i,jk->ijk',joint.TIME(0.),self.b.transpose(b))
        return np.r_[grad.ravel(),[np.sum(a*dq) for dq in self.mt]]
    def jac(self,d):
        z=self.m.jvp(self.dw(d))/self.m.sqrt_weight[:,None]
        return np.stack([.5*(z[:,0]+z[:,1]),.5*(z[:,0]-z[:,1]),z[:,2]/np.sqrt(2)],axis=1)
    def pointing(self,bulk):
        m=self.m;j=np.argmax(abs(m.loge),axis=1);rows=np.arange(len(j));v=m.cu[rows,:,j]
        e=m.loge[rows,j]
        wt=np.exp((abs(e)-abs(e).max())*(5. if bulk else 28.))*np.sign(e)
        l=np.stack([v[:,0]**2,v[:,1]**2,np.sqrt(2)*v[:,0]*v[:,1]],axis=1)*wt[:,None]
        return self.transpose(l)
def make_dir(P,z,works,ids,gts,trust,last):
    before=[];bulk=[]
    for w in works:before.append(w.pointing(False));bulk.append(w.pointing(True))
    dirs=before+bulk;gg=np.sum(before,axis=0)
    for i in range(5):
        for j in range(3):
            d=np.zeros(P.size);a=d[:P.n].reshape(P.shape);a[i,:,j]=gg[:P.n].reshape(P.shape)[i,:,j];dirs.append(d)
    for i in (-1,-2,-3):
        d=np.zeros(P.size);d[i]=1;dirs.append(d)
    if last is not None:dirs.append(last)
    nrm=np.maximum(np.linalg.norm(dirs,axis=1),1e-15)
    U,s,V=np.linalg.svd((np.asarray(dirs)/nrm[:,None]).T,full_matrices=False);U=U[:,s>1e-7*s[0]]
    n=U.shape[1];rows=[];rhs=[];cones=[]
    for w in works:
        h=trip(w.m.R);J=np.stack([w.jac(u) for u in U.T],axis=2)
        for sign in (1,-1):
            s=sign*h;A=sign*J.copy()
            q=np.zeros((len(s),3,1));q[:,0,0]=-1
            rows.append(sparse.csc_matrix(np.concatenate([A,q],axis=-1).reshape(-1,n+1)))
            rhs.append((-s).ravel());cones.extend([clarabel.SecondOrderConeT(3)]*len(h))
    M=[];bnd=[]
    geo_bases=[]
    for t in gts:
        q,b=P.geo_at(t,ids);co=P.co(t,z);w=q+b.eval(co)
        gr=RawGeometryInequalities(w,radius=R+.0008,diameter_limit=joint.DBAR if t==0 else None,neighbors=1,rank_floor=.0001)
        A=np.stack([gr.jvp(b.eval(P.co(t,d))) for d in U.T],axis=1);raw=gr.residual()
        nn=np.linalg.norm(A,axis=1);active=(nn>1e-10)&(raw+nn*trust*np.sqrt(n)>-1e-6)
        M.append(A[active]/nn[active,None]);bnd.append(-raw[active]*.90/nn[active])
        if t==0 or t==1:geo_bases.append((w,b,t))
    # The pole charts are last and present in ids.
    d_raw=[];chords=[]
    for w,b,t in geo_bases:
        dx=w[-1,0]-w[-2,0];chords.append(np.linalg.norm(dx));unit=dx/chords[-1]
        d_raw.append(np.array([unit@(v[-1,0]-v[-2,0]) for v in [b.eval(P.co(t,d)) for d in U.T]]))
    M.append((d_raw[1]-d_raw[0])[None]);bnd.append(np.array([chords[0]-chords[1]-.6*joint.DBAR-.006]))
    # Keep the actual global angular and longitudinal maps in their proven positive-speed parameter domain.
    pp=adjust(P.p,z[-3:]);D=U[-3:]
    M.extend([D[0:1],-D[0:1]]);bnd.extend([np.array([1-pp[0]]),np.array([pp[0]])])
    for a in (-1,1):
        for b in (-1,1):
            M.append((a*D[1]+2*b*D[2])[None]);bnd.append(np.array([.80-a*pp[3]-2*b*pp[4]]))
    M.extend([np.eye(n),-np.eye(n)]);bnd.extend([np.full(n,trust),np.full(n,trust)])
    M=np.concatenate(M,axis=0);bv=np.concatenate(bnd);rows.append(sparse.csc_matrix(np.column_stack([M,np.zeros(len(bv))])))
    rhs.append(bv);cones.append(clarabel.NonnegativeConeT(len(bv)))
    sett=clarabel.DefaultSettings();sett.verbose=False;sett.max_iter=100;sett.tol_gap_abs=5e-8;sett.tol_gap_rel=5e-8;sett.tol_feas=3e-8
    obj=np.r_[np.zeros(n),1.]
    out=clarabel.DefaultSolver(sparse.diags(np.r_[np.full(n,.02),0.],format='csc'),obj,sparse.vstack(rows,format='csc'),np.concatenate(rhs),cones,sett).solve()
    if out.x is None or str(out.status) not in ('Solved','AlmostSolved'):return None,dict(status=str(out.status))
    ans=np.asarray(out.x);d=U@ans[:-1];e=ans[-1];v=max(0.,float(np.max(M@ans[:-1]-bv)))
    for w in works:
        h=trip(w.m.R)+w.jac(d);v=max(v,float(np.max(abs(h[:,0])+np.linalg.norm(h[:,1:],axis=1)-e)))
    return d,dict(status=str(out.status),dimension=n,original_violation=v,predicted_peak=e)
def main():
    out=Path('result');out.mkdir(exist_ok=True);tic=time.monotonic()
    a=next(Path('prior').rglob('actual-fully-registered-bent-capsule-with-two-smooth-poles-and-matched-true-longitudes.npz'))
    P=Problem(a);z=np.zeros(P.size);held0=P.measure(z,P.held,np.linspace(0,1,33),.821);geom0=P.geometry(z,np.linspace(0,1,49))
    initial=P.measure(z,P.validation,np.linspace(0,1,17),.415);current=initial;curgeo=geom0
    w0,b=P.geo_at(0.);w1,b=P.geo_at(1.);ids=np.unique(np.r_[farthest_indices(w0[:,0],230),farthest_indices(w1[:,0],115),len(w0)-2,len(w0)-1])
    gts=set(T.tolist());last=None;records=[];trust=.28;extra={};uses=set(T[1:].tolist())
    for it in range(10):
        work=[Work(P,z,t,extra.get(t)) for t in sorted(uses)]
        d,qp=make_dir(P,z,work,ids,sorted(gts),trust,last);trials=[];good=False
        if d is None or qp['original_violation']>5e-6:records.append(dict(it=it,qp=qp));break
        old=(len(ids),len(gts),len(uses))
        for step in (1.,.65,.4,.22,.12,.06,.03,.012):
            zz=z+step*d
            m=P.measure(zz,P.validation,np.linspace(0,1,17),.415)
            if m['worst']>=current['worst']-7e-5 or m['relative']>=current['relative']-7e-5:
                trials.append([step,m['worst'],m['relative'],None])
                if step>=.4:
                    for row in sorted(m['states'],key=lambda d:-d['maxlog'])[:2]:
                        if row['t']>0:uses.add(row['t']);extra[row['t']]=row['point']
                continue
            g=P.geometry(zz,np.linspace(0,1,49));trials.append([step,m['worst'],m['relative'],g['violation']])
            if g['violation']<=1e-8:
                z=zz;last=step*d;current=m;curgeo=g;good=True;break
            for tt,bad in g['bad_sites']:
                gts.add(tt);ids=np.unique(np.r_[ids,bad])
        records.append(dict(it=it,accepted=good,qp=qp,trials=trials,goals=[current['worst'],current['relative'],current['rms']],
                            geom=curgeo['violation'],macro=curgeo['macro'],working=[len(ids),len(gts),len(uses)]))
        print('JOINT_SPATIAL_AND_MATERIAL_MAXIMUM_LOG',json.dumps(records[-1]),flush=True)
        if not good:
            trust*=.56
            if trust<.035 or len(ids)*len(gts)>42000:break
    held=P.measure(z,P.held,np.linspace(0,1,33),.821);geo=P.geometry(z,np.linspace(0,1,65))
    tmesh=np.linspace(0,1,17);xs=[];field=[];pp=adjust(P.p,z[-3:])
    for t in tmesh:
        x=P.sites(t,pp,P.held,.317);w,b=P.surface(t,x,pp,z);xs.append(x);field.append(w)
    s=dict(runtime=time.monotonic()-tic,initial=held0,final=held,geometry=geo,baseline_geometry=geom0,steps=records,
        params=pp.tolist(),physical_control_size=P.n,initial_coeff_norm=float(np.linalg.norm(z[:P.n].reshape(P.shape)[0])),
        scope='Unrestricted initial and positive-time spatial coefficient vectors, plus three true global longitude registration parameters; optimization uses an explicitly documented projected direction subspace. All validations are finite.')
    (out/'summary.json').write_text(json.dumps(s,indent=2)+'\n')
    np.savez_compressed(out/'complete-joint-variable-initial-physical-capsule-and-full-nonlinear-material-longitudes.npz',
        previous_coefficients=P.parent.c,previous_centers=P.parent.centers,previous_origin=P.parent.origin,
        new_centers=P.hubs,new_origin=P.org,new_coefficients=z[:P.n].reshape(P.shape),material_params=pp,
        registered_positions=np.stack(xs),time=tmesh,world_six=np.stack(field))
    print('WHOLE_CAPSULE_VARIABLE_INITIAL_JOINT_EXTREME',json.dumps(dict(runtime=s['runtime'],accepted=sum(int(r.get('accepted',False)) for r in records),
        initial=[held0['worst'],held0['relative'],held0['rms']],end=[held['worst'],held['relative'],held['rms']],
        geom=geo['violation'],macro=geo['macro'],initial_coeff=s['initial_coeff_norm'],params=pp.tolist())),flush=True)
if __name__=='__main__':main()

"""Change a single horizontal support and two material coordinates, then measure the same full worlds."""
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import solve
from scipy.spatial import cKDTree

import r939_recover_native_negative_shoulders_and_complete_spherical_spindles_on_true_horizontal_normal_angle_sections as section

PER=2*np.pi
def dot(a,b):return np.sum(a*b,axis=-1)
def convert(x):
    if isinstance(x,np.ndarray):return x.tolist()
    if isinstance(x,np.generic):return x.item()
    raise TypeError(type(x))

class Basis:
    def __init__(self,knots,modes,sine,lo,hi):
        k=np.r_[[0.]*6,knots,[1.]*6];n=len(k)-6
        self.b=BSpline(k,np.eye(n)[:,3:-3],5,extrapolate=False)
        self.k=np.array(modes);self.sine=sine;self.lo=lo;self.span=hi-lo
        self.n=(n-6)*len(modes)

    def values(self,x,u):
        t=(x-self.lo)/self.span;inside=(t>0)&(t<1);tc=np.clip(t,0,1)
        b=[self.b(tc,j)*inside[:,None]/self.span**j for j in range(3)]
        a=u[:,None]*abs(self.k)
        cos=np.where(self.k<0,np.sin(a),np.cos(a))
        sin=np.where(self.k<0,np.cos(a),-np.sin(a))
        ang=(cos,abs(self.k)*sin,-self.k**2*cos)
        def v(i,j):return (b[i][:,:,None]*ang[j][:,None,:]).reshape(len(x),self.n)
        h=v(0,0)
        return np.stack((h,v(1,0),v(2,0),v(0,1),v(1,1),h+v(0,2)))

class World:
    def __init__(self,data,tau,settings):
        self.sec=section.Sections(data,tau);self.tau=tau;self.settings=settings
        self.shape=Basis(settings['shape_knots'],settings['shape_modes'],False,self.sec.lo+.009,self.sec.hi-.014)
        self.labels=Basis(settings['material_knots'],settings['material_modes'],True,.025,.975)
        self.ns=self.shape.n;self.nl=self.labels.n;self.size=self.ns+2*self.nl
        self.c=np.zeros(self.size)
        x=data['hardX'];n=data['hardN'];m=x[:,2]<=self.sec.lo
        x=x[m];n=n[m]
        cap=self.sec.right
        zz=cap.cut+(cap.H-cap.cut)*np.linspace(0,.9998,22)
        z,u=np.meshgrid(zz,PER*np.arange(241)/241,indexing='ij');W=cap.raw(z.ravel(),u.ravel())
        D=np.cross(W[2],W[1]);D/=np.linalg.norm(D,axis=1)[:,None]
        self.hardX=np.vstack((x,W[0],[0,0,cap.H]));self.hardN=np.vstack((n,D,[0,0,1.]))

    def original(self,q,a,c,allshape=False):
        chart=self.sec.chart(q,a)
        z,u=chart[:,0]
        J=chart[:,1:].transpose(2,1,0)
        B=self.sec.base(z,u)
        S=self.shape.values(z,u)
        B=B+S@c[:self.ns]
        if min(B[5].min(),B[0].min(),np.linalg.det(J).min())<=1e-5:raise ArithmeticError('Loss of a positive support, radius or chart')
        X,N,T,I,II,K=section.geometry(B,z,u)
        return dict(B=B,X=X,N=N,T=T,I=I,II=II,K=K,J=J,A=J@I@J.transpose(0,2,1),S=S if allshape else None,u=u,z=z)

    def read(self,x,u,c=None,derivative=False):
        c=self.c if c is None else c
        u=u+self.tau*PER/4
        l=self.labels.values(x,u)
        q=x+l[0]@c[self.ns:self.ns+self.nl];a=u+l[0]@c[self.ns+self.nl:]
        D=np.empty((len(x),2,2))
        for k,row in enumerate((l[1],l[3])):
            D[:,k,0]=(k==0)+row@c[self.ns:self.ns+self.nl]
            D[:,k,1]=(k==1)+row@c[self.ns+self.nl:]
        if q.min()<-1e-9 or q.max()>1+1e-9 or np.linalg.det(D).min()<.05:raise ArithmeticError('Proposed material map crosses its true collar or folds')
        F=self.original(q,a,c,derivative);A=F['A'];F['g']=D@A@D.transpose(0,2,1)
        F['jac']=np.linalg.det(D);F['world_jac']=np.linalg.det(F['J']);F['material_frame']=D@F['J']@F['T']
        if not derivative:return F
        S=F['S'];B=F['B'];N=len(x)
        h,hz,hzz,hp,hzp,rho=B;den=np.hypot(1,hz)
        V=np.empty((N,2,2,self.ns))
        V[:,0,0]=2*(hz[:,None]*S[1]+hzp[:,None]*S[4])
        V[:,0,1]=V[:,1,0]=rho[:,None]*S[4]+hzp[:,None]*S[5];V[:,1,1]=2*rho[:,None]*S[5]
        cur=np.zeros_like(V)
        cur[:,0,0]=-S[2]/den[:,None]+(hzz*hz/den**3)[:,None]*S[1]
        cur[:,1,1]=S[5]/den[:,None]-(rho*hz/den**3)[:,None]*S[1]
        Li=np.linalg.inv(np.linalg.cholesky(F['I']));kv,vec=np.linalg.eigh(Li@F['II']@Li.transpose(0,2,1))
        w=Li.transpose(0,2,1)@vec
        F['dk']=np.einsum('nia,nijd,nja->nad',w,cur,w)-kv[:,:,None]*np.einsum('nia,nijd,nja->nad',w,V,w)
        C=D@F['J'];G=np.zeros((N,2,2,self.size))
        G[:,:,:,:self.ns]=np.einsum('nai,nijd,nbj->nabd',C,V,C)
        # Material position drifts act on the form pulled back to the unperturbed registered chart.
        # Central differences use two evaluations of exactly the same physical support, with the label slopes frozen.
        d=2e-6
        for j,(dq,da) in enumerate(((d,0),(0,d))):
            active=l[0].any(axis=1);A1=np.zeros_like(A)
            if np.any(active):
                A1[active]=(self.original(q[active]+dq,a[active]+da,c)['A']-self.original(q[active]-dq,a[active]-da,c)['A'])/(2*d)
            drift=D@A1@D.transpose(0,2,1)
            t=np.stack((l[1],l[3]),axis=1);p=(D@A)[:,:,j]
            G[:,:,:,self.ns+j*self.nl:self.ns+(j+1)*self.nl]=drift[:,:,:,None]*l[0][:,None,None,:]+p[:,:,None,None]*t[:,None,:,:]+t[:,:,None,:]*p[:,None,:,None]
        F['dg']=G
        return F

def layout(nx,nu,shift):
    x=(np.arange(nx)+shift)/nx;u=PER*(np.arange(nu)+.7*shift)/nu
    # Resolve the real open-height transitions independently of the uniform interior sample.
    x=np.unique(np.r_[0.,x,1.,np.linspace(.012,.095,11),1-np.linspace(.012,.109,12)])
    v,a=np.meshgrid(x,u,indexing='ij')
    return v.ravel(),a.ravel()

def metric(fields):
    A=np.mean([f['g'] for f in fields],axis=0)
    L=np.linalg.inv(np.linalg.cholesky(A));values=[];vectors=[]
    for f in fields:
        vals,q=np.linalg.eigh(L@f['g']@L.transpose(0,2,1));values.append(vals);vectors.append(L.transpose(0,2,1)@q)
    return A,np.array(values),vectors

def data_rows(fields,index,derivative):
    A,mu,V=metric(fields);r=[];J=[];F=fields[index]
    for k in range(len(fields)):
        v=V[k];log=np.log(mu[k])
        # Use a tail weight for each true eigenvalue branch as well as uniform samples.
        weight=(.24+np.minimum(2.,abs(log))**2)/np.sqrt(log.size)
        r.append((log*weight).ravel())
        if derivative:
            d=np.einsum('nia,nijd,nja->nad',v,F['dg'],v)
            d*=((1./mu[k] if k==index else np.zeros_like(mu[k]))-.2)[:,:,None]
            J.append((d*weight[:,:,None]).reshape(-1,d.shape[-1]))
    return r,J

def geometry_rows(F,world,derivative):
    B=F['B'];K=F['K'];S=F.get('S');lim=1/.36
    rows=[];jac=[]
    def add(v,der,cut,weight):
        mask=v>cut
        if not np.any(mask):return
        # Near a discrete maximum several adjacent angles may be identical by mirror symmetry.
        ids=np.flatnonzero(mask);ids=ids[np.argsort(v[ids])[-min(80,len(ids)):]]
        rows.append(weight*(v[ids]-cut)/np.sqrt(len(ids)))
        if derivative:
            D=np.zeros((len(ids),world.size));D[:,:world.ns]=weight*der[ids]/np.sqrt(len(ids));jac.append(D)
    for k in range(2):
        a=abs(K[:,k]);d=None if not derivative else np.sign(K[:,k,None])*F['dk'][:,k]
        add(a,d,lim-.07,.45)
    add(-B[5],None if not derivative else -S[5],-.33,3.)
    add(-B[0],None if not derivative else -S[0],-.38,5.)
    X=F['X'];norm=np.linalg.norm(X,axis=1);e=np.stack((np.cos(F['u']),np.sin(F['u'])),axis=1)
    t=np.stack((-e[:,1],e[:,0]),axis=1)
    if derivative:
        radial=(dot(X[:,:2],e)[:,None]*S[0]+dot(X[:,:2],t)[:,None]*S[3])/norm[:,None]
        dy=np.sign(X[:,1])[:,None]*(e[:,1,None]*S[0]+t[:,1,None]*S[3])
    add(norm,radial if derivative else None,1.797,15.)
    if world.tau==0:add(abs(X[:,1]),dy if derivative else None,.555,18.)
    return rows,jac

def geometry_cloud(world,F):
    v=np.vstack((F['X'],world.hardX));n=np.vstack((F['N'],world.hardN))
    reflection=np.array([1,1,-1]);v=np.vstack((v,v*reflection));n=np.vstack((n,n*reflection))
    tree=cKDTree(v);result=[]
    for sign in (-1.,1.):
        d,i=tree.query(v+sign*.36*n,k=7,workers=1);idx=np.arange(len(v))[:,None]
        same=(np.linalg.norm(v[i]-v[idx],axis=2)<.04)
        depth=.36-np.min(np.where(same,np.inf,d),axis=1)
        j=np.argmax(depth);result.append([float(depth[j]),int(j),int(i[j,np.argmin(np.where(same,np.inf,d)[j])])])
    # The intermediate and hard shapes have both vertical mirrors and the waist reflection.
    return dict(signed_depth=result,D=float(2*np.max(np.linalg.norm(v,axis=1))),width=float(np.max(abs(v[:,1]))),points=len(v))

def main():
    raw=json.loads(Path(sys.argv[1]).read_text());settings=raw['support_step'];out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();book=dict(stages=[],checkpoints=[],hard=[],status='started')
    def emit(key,val):
        print('TRUE_LEVEL_SPHERES',key,json.dumps(val,default=convert),flush=True)
    def flush():
        p=out/'tmp-summary.json';p.write_text(json.dumps(book,default=convert,allow_nan=False)+'\n');p.replace(out/'summary.json')
    def file(name,**values):
        p=out/name;np.savez_compressed(p,**values)
        with p.open('rb') as f:return dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.file_digest(f,'sha256').hexdigest())
    worlds=[]
    for i,meta in enumerate(raw['hard_inputs']):
        with np.load(Path(sys.argv[2])/meta['name']) as native:
            W=World(native,i/4,settings);worlds.append(W)
            # Validation against independently reassembled full angular primitive at constant stations.
            exact=section.native.Shoulder(native['u'],native['s'],native['source'],native['means'])
            u=PER*(np.arange(197)+.28)/197;error=np.zeros(6)
            for s in (.41947,.4478,.47119):
                Y=W.sec.left.raw(np.full_like(u,s),u)
                Y0=section.native.six(exact.traces(s),u)
                error=np.maximum(error,np.max(abs(Y-Y0),axis=(1,2)))
            if max(error)>2e-6:raise ArithmeticError('Paired native derivative check '+str(error))
            ends=[]
            for side in (0.,1.):
                x=np.full_like(u,side);f=W.read(x,u);v=u+W.tau*PER/4
                true=(W.sec.left.raw(np.full_like(u,.418),v) if side==0 else W.sec.right.intrinsic(np.zeros_like(u),v))
                T=np.stack((1.18*true[1],true[2]),axis=1)
                ends.append([np.max(abs(f['X']-true[0])),np.max(abs(f['material_frame']-T))])
            row=dict(time=W.tau,cut=W.sec.hi,paired_native_six=error,hard_registered_positions_and_tangents=ends)
            book['hard'].append(row);emit('hard',row);flush()
    layouts=[layout(*a) for a in settings['held']]
    working=layout(*settings['working']);x,u=working
    # Pure physical mesh stays fixed in the original chart while material variables change.
    def physics(w,x,u,c,der=False):return w.original(x,u+w.tau*PER/4,c,der)
    def selected_derivatives(w,x,u):
        F=w.read(x,u,derivative=True)
        return F
    def save(stage):
        defs=[file(f'support-world-{stage}-{i}.npz',coefficients=w.c,time=w.tau,shape_modes=settings['shape_modes'],material_modes=settings['material_modes']) for i,w in enumerate(worlds)]
        for num,(x,u) in enumerate(layouts):
            fs=[w.read(x,u) for w in worlds];A,vals,_=metric(fs)
            ar=file(f'common-full-tensor-{stage}-{num}.npz',x=x,u=u,G=A)
            for i,(F,w) in enumerate(zip(fs,worlds)):
                P=physics(w,x,u,w.c)
                cloud=geometry_cloud(w,P)
                h=dict(stage=stage,time=w.tau,layout=num,eigen=[vals[i].min(),vals[i].max()],gram=np.max(abs(vals[i]-1)),
                       peak_curvature=np.max(abs(P['K'])),min_support=P['B'][0].min(),min_rho=P['B'][5].min(),
                       chart_J=F['jac'].min(),physical_J=F['world_jac'].min(),cloud=cloud,reference=ar,
                       actual_field=file(f'true-section-held-{stage}-{num}-{i}.npz',x=x,u=u,B=F['B'],z=F['z'],normal_angle=F['u'],X=F['X'],N=F['N'],I=F['g'],principal=F['K'],registered_tangents=F['material_frame']))
                emit('held',h);book['stages'].append(h)
        book['checkpoints'].extend(defs);flush()
    save('initial')
    for step in range(settings['sweeps']):
        for idx in ((0,4,2,1,3) if step%2==0 else (3,1,2,4,0)):
            w=worlds[idx];fields=[v.read(x,u) for v in worlds];F=selected_derivatives(w,x,u);fields[idx]=F
            # Fixed physical sample locations have a zero derivative in the material columns.
            P=w.read(x,u,derivative=True) if not np.any(w.c[w.ns:]) else None
            if P is None:
                t=w.c.copy();t[w.ns:]=0.;P=w.read(x,u,t,derivative=True)
            res,J=data_rows(fields,idx,True);rg,Jg=geometry_rows(P,w,True)
            res=np.concatenate(res+rg);J=np.vstack(J+Jg)
            scale=np.maximum(np.linalg.norm(J,axis=0),.015)
            A=J/scale;step0=solve(A.T@A+settings['ridge']*np.eye(w.size),-(A.T@res),assume_a='pos')/scale
            step0*=min(1.,settings['trust']/max(np.max(abs(step0)),1e-12))
            finite=None
            if step==0:
                rng=np.random.default_rng(938+idx);d=rng.normal(size=w.size);d/=np.linalg.norm(d);j=min(170,len(x))
                frozen=F['dg'][:j]@d;v=2e-7
                act=(w.read(x[:j],u[:j],w.c+v*d)['g']-w.read(x[:j],u[:j],w.c-v*d)['g'])/(2*v)
                finite=float(np.max(abs(frozen-act)))
                if finite>6e-4:raise ArithmeticError('Common strain derivative '+str(finite))
            vals=[]
            old=float(res@res)
            for amp in settings['amplitudes']:
                cand=w.c+amp*step0
                try:
                    trial=w.read(x,u,cand);ff=fields.copy();ff[idx]=trial
                    rr,_=data_rows(ff,idx,False);GG=physics(w,x,u,cand);gr,_=geometry_rows(GG,w,False)
                    v=np.concatenate(rr+gr);score=float(v@v)
                    radius=float(np.max(np.linalg.norm(GG['X'],axis=1)));width=float(np.max(abs(GG['X'][:,1])))
                    ok=(score<old*(1-1e-7) and radius<1.8 and (w.tau>0 or width<.56) and GG['B'][0].min()>.36)
                    vals.append(dict(amp=amp,score=score,radius=radius,width=width,curvature=float(np.max(abs(GG['K']))),accepted=ok))
                    if ok:w.c=cand;break
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:vals.append(dict(amp=amp,rejected=str(ex)))
            row=dict(sweep=step,time=w.tau,base_loss=old,trials=vals,fd=finite,field=file(f'current-true-shape-and-labels-{idx}.npz',coefficients=w.c))
            book.setdefault('updates',[]).append(row);emit('update',row);flush()
    save('final');book.update(status='completed',inner_ns=time.perf_counter_ns()-start);flush();emit('complete',dict(inner_ns=book['inner_ns'],definitions=book['checkpoints'][-5:]))

if __name__=='__main__':main()

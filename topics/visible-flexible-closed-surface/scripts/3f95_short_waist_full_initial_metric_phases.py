"""Time-harmonic physical displacements at the exact nonaxisymmetric initial metric of a thick waist."""
import argparse,hashlib,importlib.util,json
from pathlib import Path
import numpy as np
from scipy.linalg import cholesky_banded,cho_solve_banded


def module(n):
    sp=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'));m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m


L=module('3f95_short_waist_low_band_positions');N=L.N
def inner(v,u):return np.einsum('...j,...j->...',v,u)


class Color(L.Directions):
    def __init__(self,S,active,odd):
        super().__init__(S,active);self.odd=odd
        if odd:
            self.desc=[z for z in self.desc if z[0]];self.n=len(self.desc)
    def angular(self,u,b):
        if not self.odd:return super().angular(u,b)
        a=np.zeros((len(u),self.n,3))
        for j,(k,t) in enumerate(self.desc):
            si=k**b*np.sin(k*u+b*np.pi/2);co=k**b*np.cos(k*u+b*np.pi/2)
            if t=='z':a[:,j,2]=si
            else:a[:,j,0]=-(1 if t=='+' else -1)*si;a[:,j,1]=co
        return a
    def pack(self,x):
        if not self.odd:return super().pack(x)
        S=self.S;a=np.zeros((S.nr,S.nu,3));m=len(S.ks)
        for j,(k,typ) in enumerate(self.desc):
            if typ=='z':a[:,m+k,2]=x[:,j]
            else:a[:,m+k,0]=(-1 if typ=='+' else 1)*x[:,j];a[:,k,1]=x[:,j]
        return a.reshape(-1,3)


class View:
    def __init__(self,S,c,rad,nu,off):
        self.g=g=L.J2.replace(N.A.Grid(S,rad,nu,off));N.D.install(g,c);self.nu=nu;self.c=c
        actual=[a+b@c for a,b in zip(g.init[1:3],g.B[1:3])]
        self.v=actual[0]*g.l[:,None];self.u=actual[1]*g.m[:,None]
        self.r0=np.column_stack([(inner(self.v,self.v)-1)/2,inner(self.v,self.u)/np.sqrt(2),(inner(self.u,self.u)-1)/2])
        self.target0=np.fft.rfft(self.r0.reshape(-1,nu,3),axis=1)/nu
        if nu<=4*max(S.ks):raise ValueError('full initial Gram must have no angular aliasing')
    def components(self,x):
        g=self.g;return [(g.B[1]@z*g.l[:,None],g.B[2]@z*g.m[:,None]) for z in x]
    def target(self,h):
        k=np.arange(self.target0.shape[1]);rank=np.exp(1j*k*h)[None,:,None]
        return np.fft.irfft(self.target0*rank*self.nu,n=self.nu,axis=1).reshape(-1,3)
    def target_modes(self,ks):
        # FFT coefficients include this sample lattice offset; continue from the same u_j.
        theta=2*np.pi*np.arange(self.nu)/self.nu
        waves=[2*self.target0[:,k,None,:]*np.exp(1j*k*theta)[None,:,None] for k in ks]
        return np.stack([v.reshape(-1,3) for W in waves for v in (W.real,-W.imag)],axis=2)
    def observe(self,comps,ks,phases):
        high=0.;worst=None;spatial=np.zeros(len(self.v))
        for h in phases:
            t=time_basis(ks,h);dv=sum(a*p[0] for a,p in zip(t,comps));du=sum(a*p[1] for a,p in zip(t,comps))
            a,b=self.v+dv,self.u+du;tar=self.target(h)
            e0=1+2*tar[:,0];f0=np.sqrt(2)*tar[:,1];g0=1+2*tar[:,2];det=e0*g0-f0*f0
            e=inner(a,a)-e0;f=inner(a,b)-f0;g=inner(b,b)-g0
            tr=(g0*e+e0*g-2*f0*f)/det;prod=(e*g-f*f)/det
            spec=(abs(tr)+np.sqrt(np.maximum(0.,tr*tr-4*prod)))/2
            spatial=np.maximum(spatial,spec)
            i=int(np.argmax(spec))
            if spec[i]>high:high=float(spec[i]);worst=[h,*self.g.labels[i]]
        return high,worst,spatial
    def rhs(self,x,ks):
        components=self.components(x);rhs=self.target_modes(ks)
        nt=4*max(ks)//3+3
        for j,(dv,du) in enumerate(components):
            rhs[:,:,j]-=np.column_stack([inner(self.v,dv),(inner(self.u,dv)+inner(self.v,du))/np.sqrt(2),inner(self.u,du)])
        quad=np.zeros_like(rhs)
        for h in 2*np.pi*np.arange(nt)/(3*nt):
            co=time_basis(ks,h);dv=sum(a*p[0] for a,p in zip(co,components));du=sum(a*p[1] for a,p in zip(co,components))
            v=np.stack([inner(dv,dv)/2,inner(dv,du)/np.sqrt(2),inner(du,du)/2],axis=1)
            f=np.ravel(np.array([np.cos(ks*h),np.sin(ks*h)]).T)
            quad+=v[:,:,None]*((2/nt)*f)
        return rhs-quad


def time_basis(ks,h):
    return np.ravel(np.stack([np.cos(ks*h)-1,np.sin(ks*h)],axis=1))


def equations(view,col,rhs,w):
    g=view.g;U,V=view.u,view.v;nu=view.nu;an=col.angular(g.u,0);au=col.angular(g.u,1)
    nn=col.n*col.S.nr;H=np.zeros((6*col.n,nn));G=np.zeros((nn,rhs.shape[2]));start=0
    for (r,_),(v,_) in zip(g.B[0].factors,g.B[1].factors):
        r,v=r.toarray(),v.toarray()
        for j in range(len(r)):
            sl=slice(start,start+nu);start+=nu
            ids=np.flatnonzero((v[j]!=0)|(r[j]!=0))
            if not len(ids):continue
            def cl(x,a,rr,scale):
                p=np.einsum('uc,ukc->uk',x,a)
                return (p[:,None,:]*(scale[:,None]*rr[j,ids][None,:])[:,:,None]).reshape(nu,-1)
            e=cl(V[sl],an,v,g.l[sl]);h=cl(U[sl],au,r,g.m[sl])
            f=(cl(V[sl],au,r,g.m[sl])+cl(U[sl],an,v,g.l[sl]))/np.sqrt(2)
            sw=np.sqrt(w[sl]);J=(np.stack([e,f,h],axis=1)*sw[:,None,None]).reshape(3*nu,-1)
            b=(rhs[sl]*sw[:,None,None]).reshape(3*nu,-1)
            idx=(ids[:,None]*col.n+np.arange(col.n)).ravel();ii,kk=np.tril_indices(len(idx))
            H[idx[ii]-idx[kk],idx[kk]]+=(J.T@J)[ii,kk];G[idx]+=J.T@b
    return H,G


def solve(H,G,col,mu):
    d=np.sqrt(np.maximum(H[0],1e-15));h=H.copy();h[0]=h[0]/(d*d)+mu
    for i in range(1,len(h)):h[i,:-i]/=d[i:]*d[:-i]
    z=cho_solve_banded((cholesky_banded(h,lower=True),True),G/d[:,None])/d[:,None]
    return [col.pack(v.reshape(col.S.nr,col.n)) for v in z.T]


def fixture():
    model=N.A.O.Outer();S=N.Eq.space(N.A,model,8,np.arange(1,11),3);rng=np.random.default_rng(858)
    colors=[Color(S,10,j) for j in (0,1)];c=colors[0].pack(2e-6*rng.normal(size=(S.nr,colors[0].n)))
    vw=View(S,c,9,60,.317);g=vw.g;ks=np.array([3,6,9])
    xs=np.array([colors[i%2].pack(1e-6*rng.normal(size=(S.nr,colors[i%2].n))) for i in range(6)])
    comp=vw.components(xs);rhs=vw.rhs(xs,ks);direct=np.zeros_like(rhs)
    for h in 2*np.pi*np.arange(37)/(3*37):
        t=time_basis(ks,h);dy=sum(a*b[0] for a,b in zip(t,comp));du=sum(a*b[1] for a,b in zip(t,comp))
        v=vw.v+dy;u=vw.u+du
        cr=np.column_stack([(inner(v,v)-1)/2,inner(v,u)/np.sqrt(2),(inner(u,u)-1)/2])
        wave=np.ravel(np.stack([np.cos(ks*h),np.sin(ks*h)],axis=1))
        direct+=(vw.target(h)-cr)[:,:,None]*((2/37)*wave)
    errors=[float(np.max(abs(direct-rhs)))]
    w=.6+rng.random(len(vw.v))
    for i,col in enumerate(colors):
        H,G=equations(vw,col,rhs[:,:,i::2],w);z=rng.normal(size=(S.nr,col.n))*2e-3
        der=vw.components([col.pack(z)])[0];dv,du=der
        jac=np.column_stack([inner(vw.v,dv),(inner(vw.u,dv)+inner(vw.v,du))/np.sqrt(2),inner(vw.u,du)])
        val=(w[:,None]*jac*jac).sum();v=z.ravel()
        band=np.sum(H[0]*v*v)+2*sum(np.dot(H[d,:-d],v[d:]*v[:-d]) for d in range(1,len(H)))
        errors.append(abs(val-band)/max(val,1e-12))
        act=v@G;expected=(jac[:,:,None]*w[:,None,None]*rhs[:,:,i::2]).sum(axis=(0,1))
        errors.append(float(np.max(abs(act-expected))))
    sh=2*np.pi/vw.nu;step=vw.target(sh).reshape(-1,vw.nu,3);true=np.roll(vw.r0.reshape(-1,vw.nu,3),-1,axis=1)
    errors.append(float(np.max(abs(step-true))))
    if max(errors)>1e-10:raise ArithmeticError(('full initial angular phase/normal operator',errors))
    print('full initial metric fixture',errors,flush=True)


def main():
    p=argparse.ArgumentParser();p.add_argument('parent',type=Path,nargs='?');p.add_argument('out',type=Path,nargs='?');p.add_argument('--fixture',action='store_true')
    p.add_argument('--active',type=int,default=25);p.add_argument('--time-order',type=int,default=4);p.add_argument('--steps',type=int,default=4)
    p.add_argument('--rad',type=int,default=70);p.add_argument('--angles',type=int,default=240);p.add_argument('--warm',type=Path)
    o=p.parse_args()
    if o.fixture:fixture();return
    if o.parent is None or o.out is None:p.error('a true parent and output path are required')
    o.out.mkdir(parents=True,exist_ok=True);raw=np.load(o.parent);mult=int(raw['equator_multiplicity']) if 'equator_multiplicity' in raw else 1
    S=N.Eq.space(N.A,N.A.O.Outer(),int(raw['spans']),raw['ks'],mult);c=N.Eq.load(o.parent,S);cc=L.sha(c)
    ks=3*np.arange(1,o.time_order+1)
    colors=[Color(S,o.active,j) for j in (0,1)];x=np.zeros((2*len(ks),*c.shape))
    if o.warm:
        f=np.load(o.warm)
        if str(f['parent'])!=cc or not np.array_equal(ks[:len(f['time_modes'])],f['time_modes']):raise ValueError('foreign initial metric')
        x[:len(f['x'])]=f['x']
    views=[View(S,c,o.rad+d,o.angles+a,b) for d,a,b in [(0,0,.28),(9,12,.71),(4,24,0.)]]
    phases=[np.unique(np.r_[0,np.pi/3,np.pi*(np.arange(12+n)+b)/(3*(12+n))]) for n,b in [(0,.19),(4,.72),(3,.43)]]
    def obs(y):
        return [v.observe(v.components(y),ks,hh) for v,hh in zip(views,phases)]
    def check(y,view):
        k=0.;rad=0.;disp=0.
        for h in np.linspace(0,np.pi/3,11):
            z=np.einsum('k,kij->ij',time_basis(ks,h),y);a=view.g.evaluate(c+z);k=max(k,a['K']);rad=max(rad,a['rmax'])
            disp=max(disp,float(np.linalg.norm(view.g.B[0]@z,axis=1).max()))
        return dict(K=k,rmax=rad,extra_position=disp)
    history=[];st=obs(x);oldx=x.copy();select=[a[:2] for a in st];initial=select[:]
    print('full true starting field',cc,L.sha(x),initial,flush=True)
    for it in range(o.steps):
        st=obs(x);vw=views[it%len(views)];pk,worst,weight=st[it%len(views)];w=1+12*(weight/(pk+1e-20))**2;w/=w.mean()
        rhs=vw.rhs(x,ks);matrix=[equations(vw,col,rhs[:,:,i::2],w) for i,col in enumerate(colors)]
        win=None;tried=[]
        for mu in (1e-6,.0001,.004,.07,1e-8):
            yy=[solve(h,b,col,mu) for (h,b),col in zip(matrix,colors)]
            dx=np.array([v for pair in zip(*yy) for v in pair]);base=vw.components(x)
            for scale in (1.,.65,.37,.16,.065,.025):
                z=x+scale*dx;val=obs(z);peaks=[a[0] for a in val];hi=max(peaks);tried.append((hi,mu,scale))
                if win is not None and hi>=win[0]:continue
                if not all(a[0]<b[0] for a,b in zip(val,st)):continue
                geo=check(z,views[-1])
                if geo['K']>2.697 or geo['rmax']>1.849 or geo['extra_position']>.006:continue
                win=(hi,z,[a[:2] for a in val],dict(mu=mu,scale=scale,geometry=geo))
            if win is not None and win[0]<.78*max(z[0] for z in st):break
        if not win:
            print('no true spacetime candidate',it,min(tried),[a[:2] for a in st],flush=True);break
        hi,x,actual,meta=win;history.append(dict(actual=actual,**meta));select=actual
        np.savez(o.out/'field.npz',x=x,parent=cc,time_modes=ks)
        print('actual full initial metric',it+1,hi,L.sha(x),meta,actual,flush=True)
    np.savez(o.out/'field.npz',x=x,parent=cc,time_modes=ks)
    a=dict(parent=cc,parent_archive=hashlib.sha256(o.parent.read_bytes()).hexdigest(),temporal_parent=L.sha(oldx),target='complete true nonaxisymmetric initial first fundamental form of literal parent, static annulus unchanged',field=L.sha(x),accepted=len(history),initial=initial,history=history,final=select)
    (o.out/'actual.json').write_text(json.dumps(a,default=float));print('final',json.dumps(a,default=float),flush=True)


if __name__=='__main__':main()

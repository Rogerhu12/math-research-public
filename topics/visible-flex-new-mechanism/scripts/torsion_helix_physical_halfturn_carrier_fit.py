"""Free physical half-turn torus fit anchored to the exact ribbon and initialized from actual weighted skin rays."""
import os
for name in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[name]=os.environ.get('TORUS_BLAS_THREADS','1')
import argparse
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import time
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize,LinearConstraint
from torsion_full_torus_periodic_fit import mesh_contacts,relative_eigen_error
TAU=2*np.pi
FINITE='b1da22b8cc8747063059ee777dc1387c3908cb785eaa23c1fdc400abe695556f'
DERS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def sha(p):return sha256(Path(p).read_bytes()).hexdigest()
def dot(x,y):return np.sum(x*y,axis=-1)
def cyc(s):return (s+np.pi)%TAU-np.pi


class Core:
    def __init__(self,o):
        self.sup=json.loads(Path(o.support_return).read_text());self.mat=json.loads(Path(o.material_return).read_text())
        self.root=json.loads(Path(o.core_return).read_text())
        if sha(o.spec)!=self.root['spec_NPZ_sha256'] or sha(o.finite_archive)!=FINITE:raise ArithmeticError('Incorrect true core or finite archive')
        if self.mat['cloud_sha256']!=sha(o.cloud) or self.mat['support_return_sha256']!=sha(o.support_return):
            raise ArithmeticError('Material certificate addresses another cloud')
        with np.load(o.cloud,allow_pickle=False) as g:
            n=int(g['ns']);v=int(g['nu']);S=int(g['grid_denominator']);self.w=float(Q(*map(int,g['halfwidth_fraction'])))
            self.r=float(g['support_radius']);self.h=float(g['quarter_length']);self.L=4*self.h;self.D=float(Q(self.sup['exact_D_upper']))
            c=g['centers_grid'].reshape(n,v,3)/S;N=g['normals_grid'].reshape(n,v,3)/S
            pos=c+self.r*N;gam=(pos[:,0]+pos[:,-1])/2;B=(pos[:,-1]-pos[:,0])/(2*self.w)
            T=(N[:,-1]-N[:,0])*np.sqrt(1+self.w**2)/(2*self.w);NN=(N[:,-1]+N[:,0])*np.sqrt(1+self.w**2)/2
            arr=np.stack((gam,T,NN,B),axis=1)
            self.rawframe=CubicSpline(np.arange(n+1)*self.L/n,np.concatenate((arr,arr[:1])),axis=0,bc_type='periodic')
            if str(g['core_spec_sha256'])!=sha(o.spec) or str(g['core_summary_sha256'])!=sha(o.core_return) or str(g['finite_input_sha256'])!=FINITE:
                raise ArithmeticError('Actual Frenet address mismatch')
        with np.load(o.spec,allow_pickle=False) as d:
            val=d['values'];sl=d['slopes'];self.kn=int(d['knots_denominator'])
        self.cols=self.root['corrector_columns'];q=np.array(self.root['root']['centers'])
        self.val=val[:,0]+val[:,np.asarray(self.cols)+1]@q
        self.der=sl[:,0]+sl[:,np.asarray(self.cols)+1]@q
        self.phase=float(Q(self.mat['best']['negative']['phase']));self.matlow=float(Q(self.mat['actual_O3_lower']))
        self.Dlimit=self.matlow/.3;self.rho=.1*self.Dlimit
        with np.load(o.finite_archive,allow_pickle=False) as d:
            self.fsites=d['centers'];self.q=d['squared_radii'].copy()
        caps=sorted(self.sup['auxiliary_caps'],key=lambda t:t['site'])
        for j in range(0,12,4):
            self.q[840+j:844+j]=min([float(Q(a['certified_q2_floor'])) for a in caps[j:j+4]]+list(self.q[840+j:844+j]))
        self.addr=dict(cloud=sha(o.cloud),finite=FINITE,spec=sha(o.spec),core=sha(o.core_return),material=sha(o.material_return),support=sha(o.support_return))
    def frames(self,s):
        f=self.rawframe(s);p=f[:,0];T=f[:,1];T=T/np.linalg.norm(T,axis=1)[:,None]
        N=f[:,2]-dot(f[:,2],T)[:,None]*T;N=N/np.linalg.norm(N,axis=1)[:,None];B=np.cross(T,N)
        return p,np.stack((T,N,B),axis=-1)
    def curvature(self,s):
        f=(s/self.h)%4;k=np.floor(f).astype(int);t=f-k;sg=np.where(k%2,-1.,1.);t=np.where(k%2,1-t,t)
        j=np.minimum((t*self.kn).astype(int),self.kn-1);u=t*self.kn-j
        a=self.val[j];b=self.der[j]/self.kn;c=3*(self.val[j+1]-a)-2*b-self.der[j+1]/self.kn
        d=2*(a-self.val[j+1])+b+self.der[j+1]/self.kn
        return a+u*(b+u*(c+u*d)),(b+u*(2*c+3*u*d))*self.kn/self.h*sg


def rays(o,core,ns,nv,folder):
    s=np.arange(ns)*core.L/ns;v=np.arange(nv)*TAU/nv;p,F=core.frames(s);N=F[:,:,1];B=F[:,:,2]
    center=p-core.r*N;dirs=np.cos(v)[None,:,None]*N[:,None]+np.sin(v)[None,:,None]*B[:,None]
    src=folder/'halfturn_rays_input.txt';dst=folder/'halfturn_rays_output.txt'
    with src.open('w') as f:
        print(len(core.q),ns*nv,o.ray_step,3.,file=f)
        np.savetxt(f,np.column_stack((core.fsites,core.q)),fmt='%.17g')
        np.savetxt(f,np.column_stack((np.repeat(center,nv,axis=0),dirs.reshape(-1,3))),fmt='%.17g')
    subprocess.run([o.ray_helper,str(src),str(dst)],check=True)
    ret=np.loadtxt(dst).reshape(ns,nv,6);rad=ret[:,:,:2].mean(axis=2)
    inv=rad[(-np.arange(ns))%ns][:,(-np.arange(nv))%nv]
    info=dict(radius_min=float(rad.min()),radius_max=float(rad.max()),raw_halfturn_radius_difference=float(abs(rad-inv).max()),
              maximum_convex_program_gap=float(ret[:,:,2].max()),maximum_root_bracket=float((ret[:,:,1]-ret[:,:,0]).max()),
              max_hull_iterations=int(ret[:,:,4].max()),ray_evaluations=int(ret[:,:,3].sum()))
    return (rad+inv)/2,info


def cutoff(v,r,w):
    # A real open protected collar of width greater than the two archived marked edges.
    b=np.arcsin(w/r)+.003;end=.28;t=(abs(cyc(v))-b)/(end-b);inside=(t>0)&(t<1);q=np.clip(t,0,1)
    f=q**4*(35-84*q+70*q*q-20*q**3)
    g=np.where(inside,140*q**3*(1-q)**3*np.sign(cyc(v))/(end-b),0.)
    h=np.where(inside,420*q**2*(1-q)**2*(1-2*q)/(end-b)**2,0.)
    return (f,g,h)


class Base:
    def __init__(self,core,rad,blur):
        self.core=core;ns,nv=rad.shape;v=np.arange(nv)*TAU/nv
        self.m=np.fft.fftfreq(ns,1/ns);self.n=np.fft.fftfreq(nv,1/nv)
        # A positive heat convolution precedes all normal-plane interpolation.
        heat=np.exp(-.5*blur**2*(self.m[:,None]**2+self.n[None,:]**2))
        heat[abs(self.m)==ns/2,:]=0;heat[:,abs(self.n)==nv/2]=0
        self.co=[np.fft.fft2(a)*heat/(ns*nv) for a in (rad*np.cos(v)-core.r,(rad-core.r)*np.sin(v))]
    def eval(self,s,v):
        k=self.m*TAU/self.core.L;m=self.n
        e=np.exp(1j*s[:,None]*k);vphase=np.exp(1j*v[:,None]*m)
        cut=cutoff(v,self.core.r,self.core.w);sg=.48
        pv=np.exp((np.cos(v)-1)/sg**2)
        pd=[pv,-np.sin(v)*pv/sg**2,pv*(np.sin(v)**2/sg**4-np.cos(v)/sg**2)]
        J=[np.array([np.ones_like(v),np.sin(v),1-np.cos(v)]),
           np.array([np.zeros_like(v),np.cos(v),np.sin(v)]),np.array([np.zeros_like(v),-np.sin(v),np.cos(v)])]
        cols=[]
        for coef in self.co:
            out={}
            for i in (0,1,2):
                A=(e*(1j*k)**i)@coef
                vals=[((A*(1j*m)**j)@vphase.T).real for j in (0,1,2)]
                lim=[(A*(1j*m)**j).sum(axis=1).real for j in (0,1,2)]
                B=np.stack((lim[0],lim[1],lim[2]+lim[0]/sg**2),axis=1)
                pol=[B@J[j] for j in (0,1,2)]
                Z=[vals[0]-pd[0]*pol[0],vals[1]-pd[1]*pol[0]-pd[0]*pol[1],
                   vals[2]-pd[2]*pol[0]-2*pd[1]*pol[1]-pd[0]*pol[2]]
                for j in range(3-i):
                    out[i,j]=(cut[0]*Z[j]+(j*cut[1]*Z[j-1] if j else 0)+(cut[2]*Z[0] if j==2 else 0)).ravel()
            cols.append(out)
        out={}
        for der in DERS:
            i,j=der;bb=cols[1][der].copy()
            if i==0:bb+=np.tile(self.core.r*np.sin(v+j*np.pi/2),len(s))
            out[der]=np.stack((np.zeros_like(bb),cols[0][der],bb),axis=-1)
        return out


class Chart:
    def __init__(self,core,base,ns,nv,ms,mv,shift=0.):
        self.core=core;self.ns=ns;self.nv=nv;s=np.arange(ns)*core.L/ns+shift;v=np.arange(nv)*TAU/nv
        self.s=s;self.v=v;self.initial=base.eval(s,v)
        p,f=core.frames(s);self.p=np.repeat(p,nv,axis=0);self.F=np.repeat(f,nv,axis=0)
        k,dk=core.curvature(s);self.k=np.repeat(k,nv);self.dk=np.repeat(dk,nv)
        modes=[(0,j) for j in range(1,mv+1)]+[(i,j) for i in range(1,ms+1) for j in range(-mv,mv+1)]
        cuts=cutoff(v,core.r,core.w);W=(1-np.cos(v))**2/4;Wp=(1-np.cos(v))*np.sin(v)/2
        Wpp=(np.sin(v)**2+(1-np.cos(v))*np.cos(v))/2
        mask=[cuts[0]*W,cuts[1]*W+cuts[0]*Wp,cuts[2]*W+2*cuts[1]*Wp+cuts[0]*Wpp]
        self.B=[];self.sz=[]
        for kind in (1,0,1):
            mod=modes if kind else [(0,0)]+modes
            a,b=np.array(mod).T;freq=a*TAU/core.L;scale=1/np.sqrt(1+a*a+b*b)
            ph=s[:,None,None]*freq[None,None,:]+v[None,:,None]*b[None,None,:]-(kind*np.pi/2)
            dd={}
            for i,j in DERS:
                def trig(q):return np.cos(ph+(i+q)*np.pi/2)*freq**i*b**q
                ar=mask[0][None,:,None]*trig(j)
                if j:ar+=j*mask[1][None,:,None]*trig(j-1)
                if j==2:ar+=mask[2][None,:,None]*trig(0)
                dd[i,j]=(ar*scale).reshape(ns*nv,len(mod))
            self.B.append(dd);self.sz.append(len(mod))
        self.splits=np.cumsum(self.sz)[:-1];self.nd=sum(self.sz)
    def vel(self,h):
        a=np.split(h,self.splits)
        return {k:np.stack([self.B[i][k]@a[i] for i in range(3)],axis=-1) for k in DERS}
    def omega(self,V):
        return np.stack((-self.k*V[:,1],self.k*V[:,0]-V[:,2],V[:,1]),axis=1)
    def components(self,x):
        V=self.vel(x)
        for k in DERS:V[k]+=self.initial[k]
        Z=V[0,0];s=V[1,0]+self.omega(Z);s[:,0]+=1;v=V[0,1]
        pp=V[2,0]+2*self.omega(V[1,0])+self.omega(self.omega(Z))
        pp[:,0]-=self.dk*Z[:,1];pp[:,1]+=self.k+self.dk*Z[:,0]
        sv=V[1,1]+self.omega(v)
        cr=np.cross(s,v);area=np.sqrt(dot(cr,cr));n=cr/np.maximum(area,1.e-30)[:,None]
        y=self.p+np.einsum('nij,nj->ni',self.F,Z);normal=np.einsum('nij,nj->ni',self.F,n)
        g=np.stack((dot(s,s),dot(s,v),dot(v,v)),axis=1)
        II=np.stack((dot(pp,n),dot(sv,n),dot(V[0,2],n)),axis=1)
        return dict(y=y,n=normal,g=g,II=II,area=area)
    def resid(self,g,scale):
        a=g.reshape(self.ns,self.nv,3);return ((a-a.mean(axis=0))*scale).ravel()

def physical_positions(core,base,s,v,x,ms,mv):
    # Independent evaluation of the actual world positions used for the
    # directional Gram audit. No Frenet spatial-derivative identity is used.
    q=base.eval(s,v)[0,0].reshape(len(s),len(v),3).copy()
    mask=cutoff(v,core.r,core.w)[0]*(1-np.cos(v))**2/4
    modes=[(0,j) for j in range(1,mv+1)]+[(i,j) for i in range(1,ms+1) for j in range(-mv,mv+1)]
    offset=0
    for k,parity in enumerate((1,0,1)):
        seq=modes if parity else [(0,0)]+modes
        a,b=np.array(seq).T;z=x[offset:offset+len(seq)]/np.sqrt(1+a*a+b*b);offset+=len(seq)
        phi=s[:,None,None]*(TAU*a/core.L)+v[None,:,None]*b-parity*np.pi/2
        q[:,:,k]+=np.einsum('ijk,k->ij',np.cos(phi),z)*mask
    p,F=core.frames(s)
    return (p[:,None,:]+np.einsum('sij,svj->svi',F,q)).reshape(-1,3)


def physical_gram_audit(core,base,x,model,main,shifted,ms,mv):
    v=model.v;s=model.s
    def pos(ss,vv):return physical_positions(core,base,ss,vv,x,ms,mv)
    centers=[float(abs(pos(ss,v)-bb['y']).max()) for ss,bb in ((s,main),(s+core.phase,shifted))]
    reads=[]
    for factor in (8,16):
        hs=core.L/(model.ns*factor);hv=TAU/(model.nv*factor);g=[];matches=[]
        for ss,bb in ((s,main),(s+core.phase,shifted)):
            ds=(pos(ss+hs,v)-pos(ss-hs,v))/(2*hs)
            dv=(pos(ss,v+hv)-pos(ss,v-hv))/(2*hv)
            gg=np.stack((dot(ds,ds),dot(ds,dv),dot(dv,dv)),axis=1)
            matches.append(dict(absolute_entry_maximum=abs(gg-bb['g']).max(axis=0).tolist(),
                        full_relative_analytic_vs_world_FD=relative_eigen_error(bb['g'],gg)))
            g.append(gg)
        reads.append(dict(physical_s_step=hs,physical_v_step=hv,at_initial_and_translated_labels=matches,
                          full_actual_world_FD_phase_Gram=relative_eigen_error(g[0],g[1])))
    return dict(same_position_evaluation_max_coordinate_difference=centers,two_step_Gram=reads)


def symmat(t):
    a=np.empty((len(t),2,2),dtype=t.dtype);a[:,0,0]=t[:,0];a[:,0,1]=a[:,1,0]=t[:,1];a[:,1,1]=t[:,2];return a


class Guards:
    def __init__(self,model,b,k=14):
        g=b['g'];II=b['II'];self.rho=model.core.rho;self.cap=model.core.Dlimit;self.af=.16*model.core.r
        gv,gg=np.linalg.eigh(symmat(g));self.min_metric_eigen=float(gv.min());self.singular=int(np.count_nonzero(gv[:,0]<=1.e-12))
        # Only selection of working-set directions uses this positive floor.
        # The original physical area and all rank failures are reported.
        inv=(gg*(1/np.sqrt(np.maximum(gv,1.e-12)))[:,None,:])@gg.transpose(0,2,1)
        vals,vec=np.linalg.eigh(inv@symmat(II)@inv.transpose(0,2,1));z=inv.transpose(0,2,1)@vec
        ids=np.argsort(abs(vals).ravel())[-k:];ii,jj=np.unravel_index(ids,vals.shape)
        self.ci=ii;self.sg=np.sign(vals[ii,jj]);dire=z[ii,:,jj]
        self.qu=np.stack((dire[:,0]**2,2*dire[:,0]*dire[:,1],dire[:,1]**2),axis=1)
        self.ai=np.argsort(b['area'])[:k]
        yl=b['y'];no=b['n'];DI=[];NE=[]
        for st in range(0,len(yl),48):
            p=yl[st:st+48];ds=yl[None]-p[:,None];d2=dot(ds,ds);ids=np.argpartition(d2.ravel(),-k)[-k:]
            I,J=np.unravel_index(ids,d2.shape);DI.extend((float(d2[i,j]),st+int(i),int(j)) for i,j in zip(I,J))
            pr=np.einsum('ijk,ik->ij',ds,no[st:st+len(p)]);ratio=2*self.rho*abs(pr)/np.maximum(d2,1.e-28)
            ratio[np.arange(len(p)),st+np.arange(len(p))]=-np.inf
            ids=np.argpartition(ratio.ravel(),-k)[-k:];I,J=np.unravel_index(ids,d2.shape)
            NE.extend((float(ratio[i,j]),st+int(i),int(j),float(np.sign(pr[i,j]))) for i,j in zip(I,J))
        self.di=np.array([x[1:3] for x in sorted(DI,reverse=True)[:k]],int).T
        bne=sorted(NE,reverse=True)[:k];self.ne=np.array([x[1:3] for x in bne],int).T;self.ns=np.array([x[3] for x in bne])
        self.maxk=float(abs(vals).max());self.D=np.sqrt(max(x[0] for x in DI));self.normal=self.rho/max(x[0] for x in NE)
    def values(self,b):
        i,j=self.di;d=b['y'][j]-b['y'][i];D=1-dot(d,d)/self.cap**2
        i,j=self.ne;d=b['y'][j]-b['y'][i];q=dot(d,d);c=1-2*self.rho*self.ns*dot(b['n'][i],d)/q
        cv=dot(self.qu,b['g'][self.ci]-self.rho*self.sg[:,None]*b['II'][self.ci])
        area=b['area'][self.ai]/self.af-1
        return np.r_[D,c,cv,area]
    def report(self,b):
        return dict(D=float(self.D),local_radius=float(1/max(self.maxk,1.e-30)),sampled_normal_radius=float(self.normal),
            sampled_radius_to_D=float(min(1/max(self.maxk,1.e-30),self.normal)/self.D),min_area=float(b['area'].min()),
            singular_metric_nodes=self.singular,min_metric_eigenvalue=self.min_metric_eigen,
            material_lower_to_sampled_D=float(self.cap*.3/self.D),dimensionless_worst_guard=float(self.values(b).min()))


def linearize(model,x,scale,guard):
    base=model.components(x);N=len(base['y']);K=model.nd
    sl=np.cumsum([0]+model.sz)
    ZZ={}
    for der in DERS:
        d=np.zeros((N,K,3))
        for ix in range(3):d[:,sl[ix]:sl[ix+1],ix]=model.B[ix][der]
        ZZ[der]=d
    def om(a):
        return np.stack((-model.k[:,None]*a[:,:,1],model.k[:,None]*a[:,:,0]-a[:,:,2],a[:,:,1]),axis=-1)
    dz=ZZ[0,0];ds=ZZ[1,0]+om(dz);dv=ZZ[0,1];dss=ZZ[2,0]+2*om(ZZ[1,0])+om(om(dz))
    dss[:,:,0]-=model.dk[:,None]*dz[:,:,1];dss[:,:,1]+=model.dk[:,None]*dz[:,:,0]
    dsv=ZZ[1,1]+om(dv);dvv=ZZ[0,2]
    VV=model.vel(x)
    for k in DERS:VV[k]+=model.initial[k]
    z=VV[0,0];s=VV[1,0]+model.omega(z);s[:,0]+=1;v=VV[0,1]
    ss=VV[2,0]+2*model.omega(VV[1,0])+model.omega(model.omega(z))
    ss[:,0]-=model.dk*z[:,1];ss[:,1]+=model.k+model.dk*z[:,0]
    sv=VV[1,1]+model.omega(v);vv=VV[0,2]
    n=np.cross(s,v)/base['area'][:,None]
    def inn(a,b):return np.einsum('nki,ni->nk',a,b)
    def world(a):return np.einsum('nij,nkj->nki',model.F,a)
    dc=np.cross(ds,v[:,None,:])+np.cross(s[:,None,:],dv);da=inn(dc,n)
    dn=(dc-da[:,:,None]*n[:,None,:])/base['area'][:,None,None]
    dg=np.stack((2*inn(ds,s),inn(ds,v)+inn(dv,s),2*inn(dv,v)),axis=1)
    dii=np.stack((inn(dss,n)+inn(dn,ss),inn(dsv,n)+inn(dn,sv),inn(dvv,n)+inn(dn,vv)),axis=1)
    dw=world(dz);dnw=world(dn);y=base['y'];nw=base['n']
    i,j=guard.di;d=y[j]-y[i];jd=-2*inn(dw[j]-dw[i],d)/guard.cap**2
    i,j=guard.ne;d=y[j]-y[i];dd=dw[j]-dw[i];q=dot(d,d);pr=dot(nw[i],d)
    jp=inn(dd,nw[i])+inn(dnw[i],d);jq=2*inn(dd,d)
    jr=(-2*guard.rho*guard.ns/q)[:,None]*(jp-(pr/q)[:,None]*jq)
    jc=np.einsum('ni,nik->nk',guard.qu,dg[guard.ci]-guard.rho*guard.sg[:,None,None]*dii[guard.ci])
    ja=da[guard.ai]/guard.af
    dg=dg.reshape(model.ns,model.nv,3,K);jac=((dg-dg.mean(axis=0))*scale[None,:,:,None]).reshape(-1,K)
    return jac,np.vstack((jd,jr,jc,ja))


def diagnose(model,x,scale,with_contacts=False):
    b=model.components(x);gs=Guards(model,b);rep=gs.report(b)
    r=model.resid(b['g'],scale)
    rep.update(metric_rms=float(np.sqrt(np.mean(r*r))),metric_linf=float(abs(r).max()))
    gm=b['g'].reshape(model.ns,model.nv,3);mean=np.broadcast_to(gm.mean(axis=0),gm.shape)
    rep['full_marked_mean_relative_Gram']=relative_eigen_error(mean.reshape(-1,3),b['g'])
    if with_contacts:rep['sampled_triangle_contacts']=mesh_contacts(b['y'],model.ns,model.nv)
    return b,gs,rep


def scales(model,x):
    b=model.components(x);mean=b['g'].reshape(model.ns,model.nv,3).mean(axis=0)
    e=np.maximum(mean[:,0],.25);g=np.maximum(mean[:,2],(.35*model.core.r)**2)
    return np.stack((1/e,np.sqrt(2/(e*g)),1/g),axis=1)


def train(model,x,stages,save):
    scale=scales(model,x);history=[];rho=model.core.rho
    for st in range(stages):
        b,guard,rep=diagnose(model,x,scale);r=model.resid(b['g'],scale);g=guard.values(b)
        if guard.singular:
            history.append(dict(stage=st,base=rep,status='singular_physical_gram_before_linearization'));save(x,history);break
        J,A=linearize(model,x,scale,guard);K=model.nd
        if st==0:
            d=np.sin(np.arange(K)+.26);d/=np.linalg.norm(d);h=2.e-6
            pp=model.components(x+h*d);mm=model.components(x-h*d)
            dj=(model.resid(pp['g'],scale)-model.resid(mm['g'],scale))/(2*h)
            da=(guard.values(pp)-guard.values(mm))/(2*h)
            rep['metric_directional_jacobian_error']=float(np.max(abs(dj-J@d)))
            rep['guard_directional_jacobian_error']=float(np.max(abs(da-A@d)))
        violation=max(0.,-float(g.min()))
        weight=4.;ridge=.003;H=J.T@J/len(r)+ridge*np.eye(K);q=J.T@r/len(r)
        def obj(z):
            az=z[:-1];t=z[-1];return .5*(az@H@az)+q@az+weight*(t+t*t*.5),np.r_[H@az+q,weight*(1+t)]
        B=np.column_stack((A,np.ones(len(g))));trust=.085
        sol=minimize(obj,np.r_[np.zeros(K),violation+.00001],method='SLSQP',jac=True,
                  bounds=[(-trust,trust)]*K+[(0,max(2.,2*violation+1))],constraints=[LinearConstraint(B,-g,np.inf)],
                  options=dict(ftol=2.e-9,maxiter=90,disp=False))
        attempts=[];accepted=False;cost0=.5*np.mean(r*r)+weight*(violation+.5*violation**2)
        for frac in (1.,.5,.25,.125,.0625):
            cand=x+frac*sol.x[:-1];bb,bg,rp=diagnose(model,cand,scale)
            vv=max(0.,-rp['dimensionless_worst_guard']);cost=.5*rp['metric_rms']**2+weight*(vv+.5*vv**2)
            # The complete coarse normal-pair, local curvature, area and
            # diameter guards are recomputed at every trial, including new active labels.
            ok=bg.singular==0 and cost<cost0-1.e-9 and vv<=violation+1.e-8
            attempts.append(dict(step=frac,guards=rp['dimensionless_worst_guard'],metric=rp['metric_rms'],accepted=bool(ok)))
            if ok:x=cand;accepted=True;break
        row=dict(stage=st,base=rep,qp_success=bool(sol.success),qp_message=str(sol.message),qp_slack=float(sol.x[-1]),trials=attempts)
        history.append(row);save(x,history)
        print('REAL_HALF_CARRIER_STAGE '+json.dumps(row,allow_nan=False),flush=True)
        if not accepted:break
    return x,history


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('cloud','finite-archive','core-return','spec','support-return','material-return','output'):
        ap.add_argument('--'+k,required=True)
    ap.add_argument('--ray-helper');ap.add_argument('--resume-state');ap.add_argument('--raw-ns',type=int,default=72)
    ap.add_argument('--raw-nv',type=int,default=72);ap.add_argument('--ray-step',type=float,default=.035)
    ap.add_argument('--blur',type=float,default=.07);ap.add_argument('--s-order',type=int,default=4)
    ap.add_argument('--v-order',type=int,default=4);ap.add_argument('--ns',type=int,default=32);ap.add_argument('--nv',type=int,default=40)
    ap.add_argument('--fine-ns',type=int,default=64);ap.add_argument('--fine-nv',type=int,default=72)
    ap.add_argument('--stages',type=int,default=4)
    o=ap.parse_args();start=time.perf_counter_ns();dest=Path(o.output);dest.mkdir(parents=True,exist_ok=True)
    try:
        core=Core(o);prev=None
        if o.resume_state:
            with np.load(o.resume_state,allow_pickle=False) as d:
                if json.loads(str(d['source_hashes']))!=core.addr:raise ArithmeticError('Saved physical carrier belongs to another geometry')
                rad=d['radii'];prev=d['coefficients'];ri=json.loads(str(d['ray_report']))
                if (int(d['s_order']),int(d['v_order']),float(d['blur']))!=(o.s_order,o.v_order,o.blur):
                    raise ArithmeticError('Resume requires the same physical parameterization/order')
        else:
            if not o.ray_helper:raise ValueError('The initial physical-ray solve requires --ray-helper')
            rad,ri=rays(o,core,o.raw_ns,o.raw_nv,dest)
        base=Base(core,rad,o.blur);chart=Chart(core,base,o.ns,o.nv,o.s_order,o.v_order)
        x=np.zeros(chart.nd) if prev is None else prev.copy()
        def save(y,history):
            np.savez_compressed(dest/'actual_halfturn_carrier.npz',radii=rad,coefficients=y,source_hashes=json.dumps(core.addr),
                ray_report=json.dumps(ri),history=json.dumps(history),s_order=o.s_order,v_order=o.v_order,blur=o.blur)
        save(x,[])
        print('REAL_HALF_CARRIER_RAYS '+json.dumps(ri,allow_nan=False),flush=True)
        _,_,init=diagnose(chart,x,scales(chart,x),True)
        print('REAL_HALF_CARRIER_INITIAL '+json.dumps(init,allow_nan=False),flush=True)
        x,hist=train(chart,x,o.stages,save)
        fine=Chart(core,base,o.fine_ns,o.fine_nv,o.s_order,o.v_order)
        bf,_,rf=diagnose(fine,x,scales(fine,x),True)
        # Same spectral coefficients and profile at the actual physical rephased
        # labels. No nearest grid shift enters this all-three-Gram comparison.
        shifted=Chart(core,base,o.fine_ns,o.fine_nv,o.s_order,o.v_order,shift=core.phase)
        bs=shifted.components(x)
        rf['actual_material_phase_Gram_error']=relative_eigen_error(bf['g'],bs['g'])
        rf['independent_physical_positions_Gram_audit']=physical_gram_audit(core,base,x,fine,bf,bs,o.s_order,o.v_order)
        # Independent joint reversal check and full second terminal curve curvature.
        yn=bf['y'].reshape(o.fine_ns,o.fine_nv,3);rev=yn[(-np.arange(o.fine_ns))%o.fine_ns][:,(-np.arange(o.fine_nv))%o.fine_nv]
        rf['proper_halfturn_position_error']=float(np.linalg.norm(rev-yn*np.array([-1.,1.,-1.]),axis=2).max())
        if o.fine_nv%2==0:
            rim=yn[:,o.fine_nv//2];ds=core.L/o.fine_ns
            v=(np.roll(rim,-1,axis=0)-np.roll(rim,1,axis=0))/(2*ds)
            a=(np.roll(rim,-1,axis=0)+np.roll(rim,1,axis=0)-2*rim)/(ds*ds)
            rf['terminal_curve_min_sampled_curvature']=float((np.linalg.norm(np.cross(v,a),axis=1)/np.linalg.norm(v,axis=1)**3).min())
        result=dict(source_hashes=core.addr,ray_reading=ri,initial=init,history=hist,fixed_shape_fine=rf,
            actual_state_sha256=sha(dest/'actual_halfturn_carrier.npz'),variable_count=chart.nd,
            sampled_grids=[[o.ns,o.nv],[o.fine_ns,o.fine_nv]],material_phase=core.phase,material_lower=core.matlow,
            whole_diameter_ceiling_by_material=core.Dlimit,hard_normal_curvature_target=core.rho,
            science_ns=time.perf_counter_ns()-start,
            scope='An embedded carrier, common metric and strict reach require continuum verification. The smooth double is a new physical shape initialized from sampled finite power rays; it does not inherit the skin certificate.')
        (dest/'return.json').write_text(json.dumps(result,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n')
        print('REAL_HALF_CARRIER_RETURN '+json.dumps(result,sort_keys=True,allow_nan=False),flush=True)
    finally:print('REAL_HALF_CARRIER_SCIENCE_NS',time.perf_counter_ns()-start,flush=True)


if __name__=='__main__':main()

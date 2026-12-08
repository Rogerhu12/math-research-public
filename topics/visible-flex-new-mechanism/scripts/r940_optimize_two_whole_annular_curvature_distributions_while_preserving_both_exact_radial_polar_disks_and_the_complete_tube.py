"""A closed carrier with a real transverse excursion, a two-sided tube, and matched mirror meridians."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from scipy.spatial import Delaunay
from rounded_disk_source import RoundedReleasedDisk, const, lift, mul, smooth
from complete_green_ranges import solve,integrate

H=1.081
R=.940
B=.530
eta=.35
delta=.04
window=.04
D=1-delta/2


def positive_integral(x):
    u=np.clip(x,0.,1.)
    return 2.5*u**4-3*u**5+u**6+np.maximum(x-1.,0.)


def meridian(t,L):
    a=1-delta*positive_integral(t/delta)/D
    y=H+L*delta*(positive_integral(np.array(1/delta))-positive_integral((1-t)/delta))/D
    g,h,k=smooth(t/delta);p,q,j=smooth((1-t)/delta)
    return (a,-g/D,-h/(D*delta),-k/(D*delta**2)),(y,L*p/D,-L*q/(D*delta),L*j/(D*delta**2))


def expansion(y):
    d=np.maximum(y-H,0);u=np.minimum(1,d/window);tail=np.maximum(d-window,0)
    p,dp,_=smooth(d/window)
    w=B*(window**2*(.5*u**5-.5*u**6+u**7/7)+window*.5*tail+.5*tail**2)
    w1=B*window*positive_integral(d/window)
    return w,w1,B*p,B*dp/window


def one_dimensional(t,L,A,b):
    (a,ad,_,_),(y,yd,_,_)=meridian(t,L)
    w,wp,_,_=expansion(y)
    vx=np.hypot((A-R)*ad+eta*wp*yd,yd)
    vz=np.hypot((b-R)*ad+wp*yd,yd)
    box=np.sqrt(y*y+((A-R)*a+eta*w)**2+((b-R)*a+w)**2)
    return vx,vz,box


def lengths(L,A,b,order=64):
    from numpy.polynomial.legendre import leggauss
    split=[0.,delta,1-delta,1.]
    split.append(brentq(lambda t:meridian(t,L)[1][0]-H-window,0,1))
    k,v=leggauss(order);sums=np.zeros(2)
    for l,r in zip(sorted(split),sorted(split)[1:]):
        x,z,_=one_dimensional((l+r)/2+(r-l)/2*k,L,A,b)
        sums+=(r-l)/2*np.array([v@x,v@z])
    width=expansion(H+L)[0]
    return H+sums+np.array([eta,1])*width+R*np.pi/2


def row(z,i=2):
    out=const(z[0],len(z[0]));out[:,i]=z[1];out[:,5 if i==2 else 3]=z[2]
    return out


def inverse_sqrt(x):
    v=x[:,0]
    if np.min(v)<=0:raise ArithmeticError('singular regular material chart')
    return lift(x,v**-.5,-.5*v**-1.5,.75*v**-2.5)


def jet_power(a,power):
    b=a[:,0]
    return lift(a,b**power,power*b**(power-1),power*(power-1)*b**(power-2))


def support_jet(n,control):
    x,z=n.real,n.imag
    def ellipse(small):
        h2=small**2*mul(x,x)+mul(z,z);inv=inverse_sqrt(h2)
        return mul(h2,inv),small**2*mul(x,inv)+1j*mul(z,inv)
    h,v=ellipse(eta)
    if control>=0:
        h0,v0=ellipse(.03);q=(eta-.03)/.97
        qh=const(q,len(n))+(1-q)*h0;qv=q*n+(1-q)*v0
    else:
        x2=mul(x,x);z2=mul(z,z);q4=eta**4*mul(x2,x2)+mul(z2,z2)
        qh=jet_power(q4,.25);qv=mul(eta**4*mul(x2,x)+1j*mul(z2,z),jet_power(q4,-.75))
    k=abs(control)
    return (1-k)*h+k*qh,(1-k)*v+k*qv


def support_values(n,control):
    x,z=n.real,n.imag
    def ellipse(small):
        h=np.hypot(small*x,z)
        return h,(small**2*x+1j*z)/h
    h,v=ellipse(eta)
    if control>=0:
        hs,vs=ellipse(.03);q=(eta-.03)/.97
        hs=q+(1-q)*hs;vs=q*n+(1-q)*vs
    else:
        hs=((eta*x)**4+z**4)**.25;vs=(eta**4*x**3+1j*z**3)/hs**3
    k=abs(control)
    return (1-k)*h+k*hs,(1-k)*v+k*vs


class BroadCarrier:
    def __init__(self,waist,L,controls):
        self.waist=waist;self.L=L;self.controls=controls

    def field(self,s,t):
        u,idx=np.unique(s,return_inverse=True)
        z,n=self.waist.waist_complex(u);z=z[idx];n=n[idx]
        core=z-R*n
        support=mul(core.real,n.real)+mul(core.imag,n.imag)
        a,y=meridian(t,self.L);aa=row(a);yy=row(y);ap=row(a[1:]);yp=row(y[1:])
        w=np.asarray(expansion(y[0]));late=np.asarray(expansion(y[0]-.42*self.L))
        c=mul(aa,core);h1=const(0.,len(s))
        for coeff,kern in zip(self.controls,(w-late,late)):
            he,e=support_jet(n,coeff);val,wp,wpp,wppp=kern
            ww=lift(yy,val,wp,wpp);w1=lift(yy,wp,wpp,wppp)
            c+=mul(ww,e);h1+=mul(w1,he)
        horiz=mul(yp,n)
        ny=-mul(ap,support)-mul(yp,h1)
        fix=inverse_sqrt(mul(horiz.real,horiz.real)+mul(horiz.imag,horiz.imag)+mul(ny,ny))
        nz=mul(horiz,fix);nv=mul(ny,fix)
        world=np.stack(((c+R*nz).real,yy+R*nv,(c+R*nz).imag),-1)
        normal=np.stack((nz[:,0].real,nv[:,0],nz[:,0].imag),axis=-1)
        return world,normal

    def compute(self,na,nr,out,slot,save=True):
        s=np.arange(na)*self.waist.period/na
        z,n=self.waist.waist_complex(s)
        yh=np.linspace(0,H,max(12,nr//3)+1)[:-1]
        vs=np.broadcast_to(z[:,0],(len(yh),na))
        cyl=np.stack((vs.real,np.broadcast_to(yh[:,None],vs.shape),vs.imag),axis=-1)
        tt=np.unique(np.r_[np.linspace(0,1,nr+1),np.linspace(0,delta,nr//4+1),np.linspace(1-delta,1,nr//4+1)])
        tt=tt[np.r_[True,np.diff(tt)>1e-11]]
        # Sample each actual ring at equal world arclength. The original s is retained at every node.
        nref=max(24576,64*na);sr=np.linspace(0,self.waist.period,nref+1)
        Zg,Ng=self.waist.waist_complex(sr);nn=Ng[:,0];base=Zg[:,0]-R*nn
        section=[support_values(nn,q) for q in self.controls]
        sf=base.real*nn.real+base.imag*nn.imag
        blocks=[];nodes=[];registered=[]
        for tv in tt:
            av,yv=meridian(np.asarray(tv),self.L);w0=np.asarray(expansion(yv[0]));w1=np.asarray(expansion(yv[0]-.42*self.L))
            base_ring=av[0]*base
            h1=np.zeros_like(sf)
            for (hs,es),ker in zip(section,(w0-w1,w1)):
                base_ring=base_ring+ker[0]*es
                h1+=ker[1]*hs
            hh=yv[1]*nn;ny=-av[1]*sf-yv[1]*h1
            length=np.hypot(abs(hh),ny)
            hh=base_ring+R*hh/length;yy=yv[0]+R*ny/length
            edge=np.hypot(abs(np.diff(hh)),np.diff(yy));arc=np.r_[0.,np.cumsum(edge)]
            st=np.interp(np.arange(na)/na*arc[-1],arc,sr)
            w,no=self.field(st,np.full(na,tv));blocks.append(w);nodes.append(no);registered.append(st)
        W=np.stack(blocks);N=np.stack(nodes)
        P=W[:,:,0];rings=np.concatenate((cyl,P));w=expansion(H+self.L)[0];rim=P[-1][:,[0,2]]
        # A concentric planar annulus uses every inherited material boundary node exactly once.
        caprows=max(30,na//12);fractions=np.arange(caprows-1,0,-1)/caprows
        xx=fractions[:,None]*rim[None,:,0];zz=fractions[:,None]*rim[None,:,1]
        yy=np.full_like(xx,H+self.L+R);inside=np.stack((xx,yy,zz),axis=-1)
        top_six=top_graph(inside.reshape(-1,3)[:,[0,2]],H+self.L+R)
        inside=top_six[:,0].reshape(inside.shape)
        rings=np.concatenate((rings,inside))
        ix=np.arange(rings.shape[0]*na).reshape(-1,na)
        a=ix[:-1];b=np.roll(a,-1,axis=1);d=ix[1:];c=np.roll(d,-1,axis=1)
        faces=[np.stack((a,b,c),-1).reshape(-1,3),np.stack((a,c,d),-1).reshape(-1,3),
               np.stack((ix[-1],np.roll(ix[-1],-1),np.full(na,rings.shape[0]*na)),axis=-1)]
        pole_six=top_graph(np.zeros((1,2)),H+self.L+R)[0];pole=pole_six[0];top=np.vstack((inside.reshape(-1,3),pole))
        V=np.vstack((rings.reshape(-1,3),pole));F=np.concatenate(faces)
        if len(F)!=2*len(V)-2-na:raise ArithmeticError('hemisphere Euler count')
        u,gn,ar,rep=solve(V,F,na);levels,left,right,price=integrate(V,F,u,gn,ar);rep.update(price)
        if abs(rep['outer_flux']-2*np.pi)>1e-5 or rep['linear_residual']>1e-5:raise ArithmeticError(('unreliable physical Green field',rep))
        T=W[:,:,1:3];G=T@T.swapaxes(-1,-2);K=np.empty_like(G)
        for j,(i,k) in enumerate(((0,0),(0,1),(1,1))):
            K[:,:,i,k]=K[:,:,k,i]=np.sum(W[:,:,3+j]*N,axis=-1)
        Linv=np.linalg.inv(np.linalg.cholesky(G));curv=np.linalg.eigvalsh(Linv@K@Linv.swapaxes(-1,-2))
        rep.update(controls=list(self.controls),L=self.L,na=na,nr=nr,top_core_halfwidth=float(w),sample_D=float(2*np.linalg.norm(V,axis=1).max()),
          min_rank=float(np.linalg.eigvalsh(G).min()),max_kappa=float(abs(curv).max()),min_K=float(curv.prod(axis=-1).min()),
          max_K=float(curv.prod(axis=-1).max()),endpoint_tangent_six_error=float(abs(W[0,:,0]-np.column_stack((z[:,0].real,np.full(na,H),z[:,0].imag))).max()))
        print('BROAD_TRUE_COMPLETE_HEMISPHERE',json.dumps(rep,allow_nan=False),flush=True)
        if not save:return rep
        np.savez_compressed(out/f'broad-enneper-physical-Green-and-both-caps-{slot}.npz',V=V,F=F,green=u,levels=levels,
             coarea_left=left,coarea_right=right,s=s,t=tt,wall_y=yh,wall_waist_six=z,ring_six=W,
             material_s_on_each_ring=np.stack(registered),outward=N,upper_plane_cartesian_vertices=top,top_graph_cartesian_six=top_six,regular_pole_six=pole_six,
             lower_reflection=np.array([1.,-1.,1.]),report=json.dumps(rep))
        return rep


ALPHA=.02
CC=1/7500
AA=.10
BB=.24
MM=.00130


def top_graph(p,height):
    p=np.asarray(p);n=len(p);six=np.zeros((n,6,3))
    six[:,0,0]=p[:,0];six[:,0,1]=height;six[:,0,2]=p[:,1]
    six[:,1,0]=1;six[:,2,2]=1
    ix=np.flatnonzero(np.hypot(p[:,0],p[:,1])<.25)
    if not len(ix):return six
    z=p[ix,0]+1j*p[ix,1];q=z.copy()
    for _ in range(8):q=z+CC*np.conj(q)**3
    if np.max(abs(q-CC*np.conj(q)**3-z))>2e-15:raise ArithmeticError('horizontal inverse')
    u=q.real;v=q.imag;r=abs(q);L=len(q)
    T=np.stack((u,-v),-1);unit=np.column_stack((u,v))/np.maximum(r,1e-30)[:,None]
    s,sd,sdd=smooth((r-AA)/(BB-AA));c=1-s;cd=-sd/(BB-AA);cdd=-sdd/(BB-AA)**2
    val=-MM+ALPHA*(u*u-v*v)
    I=np.broadcast_to(np.eye(2),(L,2,2))
    c1=cd[:,None]*unit;outer=unit[:,:,None]*unit[:,None,:]
    c2=cdd[:,None,None]*outer+(cd/np.maximum(r,1e-30))[:,None,None]*(I-outer)
    du=2*ALPHA*T;gq=c[:,None]*du+val[:,None]*c1
    hq=c[:,None,None]*(2*ALPHA*np.diag([1.,-1.]))+val[:,None,None]*c2+c1[:,:,None]*du[:,None,:]+du[:,:,None]*c1[:,None,:]
    J=np.empty((L,2,2));J[:,0,0]=1-3*CC*(u*u-v*v);J[:,1,1]=1+3*CC*(u*u-v*v);J[:,0,1]=J[:,1,0]=6*CC*u*v
    IJ=np.linalg.inv(J);g=np.einsum('ni,nij->nj',gq,IJ)
    hq[:,0,0]-=6*CC*(-g[:,0]*u+g[:,1]*v)
    hq[:,1,1]-=6*CC*(g[:,0]*u-g[:,1]*v)
    hq[:,0,1]-=6*CC*(g[:,0]*v+g[:,1]*u);hq[:,1,0]=hq[:,0,1]
    h=IJ.swapaxes(-1,-2)@hq@IJ
    six[ix,0,1]+=c*val;six[ix,1:3,1]=g
    six[ix,3:,1]=np.stack((h[:,0,0],h[:,0,1],h[:,1,1]),axis=-1)
    return six


def cap_extras():
    from numpy.polynomial.legendre import leggauss
    k,wt=leggauss(96);out=np.zeros(2)
    for lo,hi in ((0.,AA),(AA,BB)):
        t=(hi+lo)/2+(hi-lo)*k/2;x=t-CC*t**3;xp=1-3*CC*t**2
        for j in (0,1):
            p=np.zeros((len(t),2));p[:,j]=x;g=top_graph(p,0)[:,1+j,1]
            out[j]+=(hi-lo)/2*np.dot(wt,xp*(np.sqrt(1+g*g)-1))
    return out


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    with np.load(next(root.rglob(cfg['parent_member']))) as z:P=float(z['period'])
    waist=RoundedReleasedDisk(root,P,cfg);x,_,_=waist.gamma(np.array([0.,P/4]));A=x[0,0];b=x[1,2]
    extras=cap_extras();f=lambda L:np.diff(lengths(L,A,b)+extras)[0]
    L=brentq(f,2.1,2.32,xtol=1e-14)
    ax=lengths(L,A,b,100)+extras;k=np.linspace(0,1,40001);box=one_dimensional(k,L,A,b)[2]
    print('BROAD_ACTUAL_MERIDIAN_ROOT',json.dumps(dict(A=A,b=b,L=L,lengths=ax.tolist(),bracket=[f(2.1),f(2.32)],
            sample_corebox_D=2*(R+box.max()),weak_core_side=expansion(H+L)[0],R=R,cap_extras=extras.tolist(),C=CC,exact_radial_disk=AA)),flush=True)
    ob=BroadCarrier(waist,L,(0.,0.))
    ts=np.array([.012,.06,.19,.47,.83,.963,.988]);ss=P*np.linspace(.013,.412,len(ts));jets,_=ob.field(ss,ts)
    err=0.
    for d in range(2):
        h=1e-7;q=np.zeros_like(ss);q[:]=h;ds=q if d==0 else 0;dt=q if d==1 else 0
        fd=(ob.field(ss+ds,ts+dt)[0]-ob.field(ss-ds,ts-dt)[0])/(2*h)
        for j,k in enumerate((1+d,3+d,4+d)):
            err=max(err,float(np.max(abs(fd[:,j]-jets[:,k])/(1+abs(jets[:,k])))))
    print('BROAD_WORLD_SIX_DIFFERENCE',err,flush=True)
    if err>.003:raise ArithmeticError('world two-jet difference')
    qs=(np.linspace(0,AA,31)[:,None]*np.exp(2j*np.pi*np.arange(168)/168)).ravel()
    pt=qs-CC*np.conj(qs)**3;qp=np.stack((pt.real,pt.imag),axis=-1)
    wr=top_graph(qp,H+L+R);tt=wr[:,1:3];g=tt@tt.swapaxes(-1,-2)
    J=np.empty_like(g);J[:,0,0]=1-3*CC*(qs**2).real;J[:,1,1]=1+3*CC*(qs**2).real
    J[:,0,1]=J[:,1,0]=3*CC*(qs**2).imag
    dg=J.swapaxes(-1,-2)@g@J-(1+3*CC*abs(qs)**2)[:,None,None]**2*np.eye(2)
    test=np.column_stack((np.linspace(.035,.230,27),np.linspace(.031,.121,27)))
    ds=top_graph(test,0.);ee=[]
    for j in range(2):
        step=np.eye(2)[j]*1e-6;dv=(top_graph(test+step,0.)-top_graph(test-step,0.))/(2e-6)
        for ix,col in enumerate((1+j,3+j,4+j)):ee.append(float(np.max(abs(dv[:,ix]-ds[:,col]))))
    print('EXACT_ENNEPER_BOTH_CAPS_AND_TRUE_GRAPH_CONNECTOR',json.dumps(dict(stations=len(qs),Gram=float(abs(dg).max()),cap_jets=max(ee),axis_extra=extras.tolist())),flush=True)
    if np.max(abs(dg))>1e-12 or max(ee)>2e-7:raise ArithmeticError('actual cap g or connector second jets')
    old=list(root.rglob('broad-enneper-physical-Green-and-both-caps-2.npz'))
    if len(old)!=1:raise ArithmeticError('missing original complete Enneper baseline')
    base=[]
    for j in range(3):
        with np.load(old[0].with_name(f'broad-enneper-physical-Green-and-both-caps-{j}.npz')) as f:
            base.append(json.loads(str(f['report'])))
    trials=[];first=cfg['grids'][0]
    for k,controls in enumerate(cfg['controls']):
        ob=BroadCarrier(waist,L,tuple(controls));rep=ob.compute(*first,out,f'screen-{k}',False)
        trials.append(rep)
        (out/'all-coarse-global-annulus-shapes.json').write_text(json.dumps(trials,indent=2)+'\\n')
    best=sorted(trials,key=lambda z:z['exact_PL_positive_price'])[:2]
    good=[]
    for k,rep in enumerate(best):
        ctr=rep['controls'];ob=BroadCarrier(waist,L,ctr);ans=[rep]
        for i,(na,nr) in enumerate(cfg['grids'][1:],1):
            ans.append(ob.compute(na,nr,out,f'final-{k}-{i}',True))
        targets=[r['exact_PL_positive_price'] for r in ans]
        improvement=all(v<b['exact_PL_positive_price'] for v,b in zip(targets,base))
        good.append(dict(controls=ctr,positive=targets,raw=[r['exact_PL_raw_price'] for r in ans],
             improves_all_three_positive_prices=improvement,baseline=[r['exact_PL_positive_price'] for r in base]))
        print('ACTUAL_INDEPENDENT_GLOBAL_ANNULUS_CONTROLS',json.dumps(good[-1]),flush=True)
        (out/'whole-annulus-refined-results.json').write_text(json.dumps(good,indent=2)+'\\n')


if __name__=='__main__':main()

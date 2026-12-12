"""Glue actual Hu material disks through a continuous path of positive planar Grams and normal curvature tensors."""
import json
import sys
from pathlib import Path

import numpy as np
import r940_select_continuous_rigid_poses_and_transition_profiles_for_the_returned_shared_hu_material_disks as pose

disks=pose.disks
mul=disks.actual.mul
unary=disks.actual.unary


def constant(v,z):
    ans=np.zeros_like(z);ans[0]=v
    return ans


def root(q):
    if np.min(q[0])<=0.:raise ValueError('nonpositive local Gram factor')
    v=np.sqrt(q[0])
    return unary(q,v,.5/v,-.25/v**3)


def inv(q):
    v=1/q[0]
    return unary(q,v,-v*v,2*v**3)


def quad(a,b,H):
    return H[0,0]*mul(a,a)+2*H[0,1]*mul(a,b)+H[1,1]*mul(b,b)


def bil(a,b,u,v,H):
    return H[0,0]*mul(a,u)+H[0,1]*(mul(a,v)+mul(b,u))+H[1,1]*mul(b,v)


def local_chart(z,i,ids):
    frame=disks.tangent_frame(z,i)
    f=z[:,ids]@frame.T;f[0]-=z[0,i]@frame.T
    A=(z[1:3,i]@frame.T)[:,:2].T
    if max(abs(A[1,0]),-min(A[0,0],A[1,1]))>2e-12:raise ArithmeticError('triangle frame orientation')
    A[1,0]=0.
    b=(z[[3,4,4,5],i]@frame[2]).reshape(2,2)
    I=np.linalg.inv(A)
    return frame,f,A,b,I.T@b@I


def saturate(p):
    # A single radial C2 function in the true moving orthonormal frame.
    u2=sum(mul(p[:,:,j],p[:,:,j]) for j in range(3));mask=u2[0]>.185**2
    if not np.any(mask):return p,0
    U=root(u2[:,mask]);u=U[0];h=.030;s=(u-.185)/h
    den=1+s**3
    f=.185+(u-.185)/np.cbrt(den);fp=den**(-4/3);fpp=-4*s*s/h*den**(-7/3)
    w=unary(U,f/u,fp/u-f/u**2,fpp/u-2*fp/u**2+2*f/u**3)
    out=p.copy()
    for j in range(3):out[:,mask,j]=mul(w,p[:,mask,j])
    return out,int(mask.sum())


def slow(q,L):
    lo=np.exp(-2*L);v=np.clip(q[0],lo,1.);s=np.clip(-np.log(v)/(2*L),0.,1.)
    h=s**3*(10-15*s+6*s*s)
    dh=30*s*s*(1-s)**2
    ddh=60*s*(1-s)*(1-2*s)
    j=unary(q,h,-dh/(2*L*v),(ddh/(4*L*L)+dh/(2*L))/(v*v))
    j[:,q[0]<=lo]=0.;j[0,q[0]<=lo]=1.
    j[:,q[0]>=1.]=0.
    return j


def install(z,last,rr,nu,tags,L,cap,diagnostics=False):
    acoords=2*np.pi*np.arange(nu)/nu;R,TH=np.meshgrid(rr,acoords,indexing='ij')
    R=R.ravel();TH=TH.ravel();y=z.copy();core=np.zeros(len(R),bool);sat=0;direct_error=0.
    for r,ang,h,k,phase,_ in tags:
        i=int(np.argmin(abs(rr-r)))*nu+int(round(nu*phase))%nu
        turn=np.angle(np.exp(1j*(TH-ang)))
        ids=np.flatnonzero(((R-r)/h)**2+(turn/k)**2<1.)
        if not len(ids):raise ArithmeticError('missing actual material template center')
        frame,T,A,b,S=local_chart(z,i,ids);_,V,B,b1,S1=local_chart(last,i,ids)
        x=np.zeros((6,len(ids)));v=x.copy();x[0]=R[ids]-r;v[0]=turn[ids];x[1]=1.;v[2]=1.
        # A common, smooth chart cutoff. A nonzero weight implies |Z-Z_i|<cap.
        q=mul(x,x)/h**2+mul(v,v)/k**2+sum(mul(V[:,:,j],V[:,:,j]) for j in range(3))/cap**2
        c=slow(q,L);core[ids]|=c[0]==1.
        g=A.T@A;dg=B.T@B-g
        c11=root(constant(g[0,0],c)+dg[0,0]*c)
        c12=mul(constant(g[0,1],c)+dg[0,1]*c,inv(c11))
        c22=root(constant(g[1,1],c)+dg[1,1]*c-mul(c12,c12))
        # K=(C-A)/c, with algebraic divided differences valid even at c=0.
        d11=dg[0,0]*inv(c11+constant(A[0,0],c))
        d12=mul(constant(dg[0,1],c)-A[0,1]*d11,inv(c11))
        d22=mul(constant(dg[1,1],c)-mul(d12,c12+constant(A[0,1],c)),inv(c22+constant(A[1,1],c)))
        w=mul(c11,x)+mul(c12,v);u=mul(c22,v)
        dx=mul(d11,x)+mul(d12,v);dv=mul(d22,v)
        ax=A[0,0]*x+A[0,1]*v;av=A[1,1]*v
        P=V.copy()
        P[:,:,0]+=dx-(B[0,0]-A[0,0])*x-(B[0,1]-A[0,1])*v
        P[:,:,1]+=dv-(B[1,1]-A[1,1])*v
        Hdiv=2*bil(dx,dv,ax,av,S)+mul(c,quad(dx,dv,S))+quad(w,u,S1-S)
        P[:,:,2]+=.5*(Hdiv-quad(x,v,b1-b))
        if diagnostics:
            sc=(1-c[0])[:,None,None]*S+c[0,:,None,None]*S1
            want=.5*np.einsum('ni,nij,nj->n',np.stack((w[0],u[0]),axis=1),sc,np.stack((w[0],u[0]),axis=1))
            oldq=.5*quad(x,v,b)[0]
            newq=.5*quad(x,v,b1)[0]
            independent=(1-c[0])*T[0,:,2]+c[0]*V[0,:,2]+want-(1-c[0])*oldq-c[0]*newq
            proposed=(1-c[0])*T[0,:,2]+c[0]*P[0,:,2]
            direct_error=max(direct_error,float(abs(proposed-independent).max()))
        P,count=saturate(P);sat+=count
        for j in range(3):T[:,:,j]+=mul(c,P[:,:,j]-T[:,:,j])
        y[:,ids]=T@frame;y[0,ids]+=z[0,i]
    return y,core,sat,direct_error


def run(c,parent,make,geometry,rs):
    prevfile='continuous-hu-patch-poses-and-transition-coefficients-of-the-new-initial-metric.json'
    previous=json.loads(next(parent.rglob(prevfile)).read_text())
    positive=[q for q in previous['independent'] if 0.<q['strength']<1.]
    if not positive:raise ValueError('the real finite copy fields have not been priced')
    chosen=min(positive,key=lambda q:max(max(a[k] for k in ('focal','ordinary','opposite','rim')) for a in q['sections']))
    rad=c['tube'];flag=c['flag'];tags=previous['patches'];cap=.176
    physical,old,knot,_=disks.chord.restore_saved(parent,make)
    ranges=np.array(c['Plate'].SPANS).ravel()
    center=np.asarray([a[0] for a in tags])
    tt=np.unique(np.r_[previous['times'],knot,.39*knot[:-1]+.61*knot[1:]])
    hist=dict(previous_gain=chosen['gain'],previous_strength=chosen['strength'],patches=tags,cap=cap,
              material_clock=previous['literal_material_clock'],independent=[],fd=[])
    out=c['out']/'slow-logarithmic-full-gram-and-shape-operator-transitions-of-the-actual-hu-cap.json'
    def save():
        temp=out.with_suffix('.partial');temp.write_text(json.dumps(hist,separators=(',',':')));temp.replace(out)
    def world(n,nu,x,times):
        data=physical(n,nu,x,times,rad);x=data[0.][1].radii
        basis=disks.phase_jet(*map(np.asarray,previous['literal_material_clock']),x)
        bank={t:disks.complete(u[1],t,old,basis) for t,u in data.items()}
        _,templates=disks.install({1.:bank[1.]},x,nu,tags,previous['template_cap'])
        for t,z in bank.items():
            Y=pose.new_world(z,templates,previous,chosen['gain'],t)
            bank[t]=z+chosen['strength']*(Y-z)
        return bank,x
    # Test an off-center transition on a true angle already contained in both grids.
    r,a,h,k,p,_=tags[0];test=r+.52*h;eps=2.1e-5
    radials=np.unique(np.r_[rs,center,ranges,test+np.arange(-2,3)*eps])
    check,x=world(181,128,radials,[0.,.5,1.]);ang=int(round(128*p))%128
    idx=[int(np.argmin(abs(x-test-j*eps)))*128+ang for j in range(-2,3)]
    for t,z in check.items():
        y,_,_,error=install(z,check[1.],x,128,tags,1.4,cap,True);v=y[0,idx]
        dr=(v[0]-8*v[1]+8*v[3]-v[4])/(12*eps)
        dd=(-v[0]+16*v[1]-30*v[2]+16*v[3]-v[4])/(12*eps*eps)
        den=lambda q:1.+np.linalg.norm(q)
        err=[float(np.linalg.norm(dr-y[1,idx[2]])/den(y[1,idx[2]])),float(np.linalg.norm(dd-y[3,idx[2]])/den(y[3,idx[2]])),error]
        hist['fd'].append(dict(t=t,radial=test,errors=err));save()
        if err[0]>.004 or err[1]>.018 or err[2]>1.e-11:raise ArithmeticError(('slow true registered transition',err))
    del check
    x=np.unique(np.r_[rs,center,ranges,np.linspace(.00112,1.059,93),np.concatenate([z[0]+z[2]*np.array([-.47,-.19,.13,.45]) for z in tags])])
    bank,x=world(193,192,x,tt)
    # Each nonzero width is a different fixed physical world.
    for L in (None,.85,1.45,2.3,3.4):
        if L is None:apply=lambda z:(z,np.zeros(z.shape[1],bool),0,0.)
        else:apply=lambda z:install(z,bank[1.],x,192,tags,L,cap)
        ref,core,_,_=apply(bank[0.]);T=ref[1:3,core].transpose(1,0,2);G=T@T.swapaxes(1,2);sections=[]
        for t in tt:
            y,cm,sat,err=apply(bank[t]);m=disks.measures(y,ref,x,192,rad,flag,t==1.)
            A=y[1:3,cm].transpose(1,0,2)
            exact=0. if not len(A) else float(abs(A@A.swapaxes(1,2)-G).max())
            if exact>8.e-9:raise ArithmeticError(('material core changed',exact))
            m.update(t=float(t),core_gram=exact,core_stations=int(cm.sum()),saturated=sat);sections.append(m)
        hist['independent'].append(dict(log_length=L,sections=sections));save()
        print('INDEPENDENT HU METRIC AND CURVATURE TENSOR TRANSITION',L,
              {k:max(s[k] for s in sections) for k in ('gram','focal','ordinary','opposite','rim','forced','core_gram')},
              sections[0]['core_stations'],sections[0]['positive_area'],sections[-1]['signed'],flush=True)


if __name__=='__main__':
    parent=Path(sys.argv[-1])
    def start(c):
        c['capture_complete_material_jets']=True
        return disks.actual.run(c,parent,continuation=run)
    disks.actual.world.main(sys.argv[1:-1],experiment=start)

"""Copy actual exposed terminal material disks through the Hu movie, including into a changed initial metric."""
import json
from pathlib import Path
import sys

import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.spatial import cKDTree

import r940_move_the_exposed_hu_support_feet_by_an_invertible_full_chord_and_price_the_initial_material_curvature_budget as chord
prev=chord.prev;patch=chord.patch;shift=chord.shift;shared=chord.shared;actual=chord.actual


def fixed_phase_clock(P):
    r=P.radii;nu=P.angular;init=P.initial_registered.reshape(6,len(r),nu,3)
    a,b=init[1:3];speed=np.median(np.linalg.norm(np.cross(a,b),axis=2)/np.maximum(1e-12,np.sum(b*b,axis=2)),axis=1)
    return np.asarray(r).copy(),np.minimum(45.,speed)


def phase_jet(knots,rates,r):
    f=PchipInterpolator(knots,rates);integral=f.antiderivative();V=[];D=[];DD=[]
    for a,b,c,d in ((.018,.115,.32,1.050),(.075,.41,.59,1.052),(.29,.60,.83,1.049)):
        col=[];grad=[];hess=[]
        for p in r:
            l=actual.world.old.cutoff(float(integral(p)),float(integral(a)),float(integral(b)))
            u=actual.world.old.cutoff(float(integral(p)),float(integral(c)),float(integral(d)))
            d1=(1-l[0])*u[1]-l[1]*u[0]
            d2=(1-l[0])*u[2]-2*l[1]*u[1]-l[2]*u[0]
            col.append((1-l[0])*u[0]);grad.append(f(p)*d1);hess.append(f(p,1)*d1+f(p)**2*d2)
        V.append(col);D.append(grad);DD.append(hess)
    return tuple(np.asarray(z).T for z in (V,D,DD))


def complete(P,t,old,material_basis):
    r=P.radii;nu=P.angular;v=t*t*(3-2*t)*old[13:16]
    V,D,DD=material_basis;ph=V@v;d=D@v;dd=DD@v
    z=P.apply(None).reshape(6,len(r),nu,3)
    f=np.fft.rfftfreq(nu)*nu
    raw=np.fft.irfft(np.fft.rfft(z,axis=2)*np.exp(1j*ph[:,None]*f)[None,:,:,None],n=nu,axis=2)
    raw[3]+=2*d[:,None,None]*raw[4]+d[:,None,None]**2*raw[5]+dd[:,None,None]*raw[2]
    raw[4]+=d[:,None,None]*raw[5];raw[1]+=d[:,None,None]*raw[2]
    return raw.reshape(6,-1,3)


def cutoff(j):
    # A closed core through j=.25 and a zero two-jet for j>=1.
    t=np.clip((j[0]-.25)/.75,0.,1.)
    return actual.unary(j,1-t**3*(10-15*t+6*t*t),-30*t*t*(1-t)**2/.75,-60*t*(1-t)*(1-2*t)/.75**2)


def tangent_frame(y,k):
    a=y[1,k]/np.linalg.norm(y[1,k]);b=y[2,k]-a*(y[2,k]@a);b/=np.linalg.norm(b)
    return np.stack((a,b,np.cross(a,b)))


def tag_patches(full,rr,nu,angular_count,flag,radius,max_sites):
    last=full[1.];X=last[0];N=flag*np.cross(last[1],last[2]);N/=np.linalg.norm(N,axis=1)[:,None]
    u=np.arange(angular_count)*2*np.pi/angular_count;w=np.c_[np.cos(u),np.sin(u)];xy=X[:,:2]@w.T
    priority=np.zeros(len(X))
    for alpha in (.035,.075,.105,.15,.18,.22,.26,.295,.35,.41):
        ss=np.sin(alpha);cc=np.cos(alpha);plane=cc*X[:,2:3]+ss*xy
        owner=np.argmin(plane,axis=0)
        for j,i in enumerate(owner):
            if plane[i,j]<prev.H*cc-prev.PORT*ss-2e-4:
                priority[i]+=1+max(0.,N[i,2])
    first=full[0.];N0=flag*np.cross(first[1],first[2])
    B0=np.einsum('qik,ik->qi',first[3:],N0);initial_positive=(B0[0]>0)&(B0[2]>0)&(B0[0]*B0[2]>B0[1]**2)
    # Include neighboring true terminal upward-definite material which the initial state lacks.
    B=np.einsum('qik,ik->qi',last[3:],N);Kplus=(B[0]>0)&(B[2]>0)&(B[0]*B[2]>B[1]**2)
    dens=np.maximum(0.,B[0]*B[2]-B[1]**2)/np.maximum(1e-14,np.linalg.norm(np.cross(last[1],last[2]),axis=1))
    priority+=.35*Kplus*(~initial_positive)*np.minimum(dens,10.)
    tags=[];step=2*np.pi/nu
    for k in np.argsort(-priority):
        if priority[k]<=0:break
        ir,iu=divmod(int(k),nu);p=float(rr[ir]);angle=iu*step
        if p<.075+radius or p>1.045-radius:continue
        h=min(.72,radius/max(.10,p))
        if any(abs(p-q[0])<2*radius and abs(np.angle(np.exp(1j*(angle-q[1]))))<h+q[3] for q in tags):continue
        tags.append([p,angle,radius,h,iu/nu,priority[k]])
        if len(tags)>=max_sites:break
    if not tags:raise ArithmeticError('no eligible registered interior support sites')
    return tags


def install(bank,rr,nu,tags,cap):
    rr=np.asarray(rr);nr=len(rr)
    R,U=np.meshgrid(rr,2*np.pi*np.arange(nu)/nu,indexing='ij');R=R.ravel();U=U.ravel()
    last=bank[1.];template=[]
    for r,a,h,k,phase,_ in tags:
        ix=int(np.argmin(abs(rr-r)));iy=int(round(nu*phase))%nu;i=ix*nu+iy
        if abs(rr[ix]-r)>2e-13 or abs(np.angle(np.exp(1j*(U[i]-a))))>2e-12:raise ValueError('the saved material center is absent')
        J=np.zeros((6,nr*nu));J[0]=((R-r)/h)**2+2*(1-np.cos(U-a))/k**2
        J[1]=2*(R-r)/h**2;J[2]=2*np.sin(U-a)/k**2;J[3]=2/h**2;J[5]=2*np.cos(U-a)/k**2
        Y=last.copy();Y[0]-=last[0,i]
        s=sum(actual.mul(Y[:,:,l],Y[:,:,l]) for l in range(3))/cap**2
        chi=actual.mul(cutoff(J),cutoff(s))
        template.append((i,chi,Y,tangent_frame(last,i)))
    res={}
    for t,z in bank.items():
        y=z.copy()
        for i,w,X,F in template:
            Q=tangent_frame(z,i).T@F
            v=X@Q.T;v[0]+=z[0,i];v-=z
            y+=np.stack([actual.mul(w,v[:,:,l]) for l in range(3)],axis=-1)
        res[t]=y
    return res,template


def measures(z,ref,rr,nu,rad,flag,weight):
    X=z[0];c=np.cross(z[1],z[2]);jac=np.linalg.norm(c,axis=1);N=flag*c/jac[:,None]
    T=ref[1:3].transpose(1,0,2);W=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    A=W@z[1:3].transpose(1,0,2);val=np.linalg.eigvalsh(A@A.swapaxes(1,2))
    New=z[1:3].transpose(1,0,2);WW=np.linalg.inv(np.linalg.cholesky(New@New.swapaxes(1,2)))
    B=np.einsum('qik,ik->qi',z[3:],N)[[0,1,1,2]].T.reshape(-1,2,2)
    kk=np.linalg.eigvalsh(WW@B@WW.swapaxes(1,2))
    density=np.maximum(0.,kk[:,0])*np.maximum(0.,kk[:,1])*jac
    pos=float(np.trapezoid(density.reshape(len(rr),nu).mean(1)*2*np.pi,rr))
    tree=cKDTree(X);_,j=tree.query(X,k=7);d=X[j]-X[:,None,:];d2=np.sum(d*d,axis=2)
    def price(d,d2):
        return np.max(np.divide(2*rad*abs(np.einsum('nki,ni->nk',d,N)),d2,out=np.zeros_like(d2),where=d2>1.e-16))
    same=price(d,d2);_,j=tree.query(-X,k=6);d=X[j]+X[:,None,:];opp=price(d,np.sum(d*d,axis=2))
    mass,_,_=chord.exposed_cost(z,N,rad,(np.array([1.]),np.array([0.])),48)
    rim=0.
    for h in (-prev.H,prev.H):
        # Exact fixed rim samples with independent higher angular resolution.
        theta=2*np.pi*np.arange(256)/256
        circle=np.c_[prev.PORT*np.cos(theta),prev.PORT*np.sin(theta),np.full(256,h)]
        tool=cKDTree(circle);_,j=tool.query(X,k=4);d=circle[j]-X[:,None,:]
        rim=max(rim,price(d,np.sum(d*d,axis=2)))
    info=dict(gram=float(abs(val-1).max()),focal=float(rad*abs(kk).max()),ordinary=float(same),opposite=float(opp),rim=float(rim),
              minimum_area=float(jac.min()),positive_area=pos,forced=float(mass),maxnorm=float(np.linalg.norm(X,axis=1).max()),minz=float(X[:,2].min()))
    if weight:
        x,y=shared.marks(ref[0],X);info['signed']=[shared.signed_rms(x,y,j,shared.make_weights(x,y,j,48)) for j in (1,-1)]
    return info


def run(c,parent,make,geometry,rs):
    restore,old,knots,chosen=chord.restore_saved(parent,make)
    hot=[max(chosen['sections'],key=lambda z:z[k])['t'] for k in ('gram','focal','ordinary','mass')]
    times=np.unique(np.r_[0.,.25,.50,.75,1.,hot]);rad=c['tube'];flag=c['flag'];out=c['out']
    rec=dict(parent=chosen['label'],tube=rad,fields=[],independent=[],registration_checks=[])
    path=out/'shared-true-open-hu-material-disks-with-a-released-induced-initial-metric.json'
    def save():
        tmp=path.with_suffix('.partial');tmp.write_text(json.dumps(rec,separators=(',',':')));tmp.replace(path)
    clock_rows=np.unique(np.r_[rs,np.linspace(.00116,1.059,95),np.array(c['Plate'].SPANS).ravel()])
    clock_bank=restore(181,128,clock_rows,[0.],rad)
    fixed_knots,fixed_rates=fixed_phase_clock(clock_bank[0.][1]);del clock_bank
    rec['literal_material_clock']=[fixed_knots.tolist(),fixed_rates.tolist()];save()
    def world(n,nu,ranges,tt):
        bank=restore(n,nu,ranges,tt,rad);R=bank[0.][1].radii;basis=phase_jet(fixed_knots,fixed_rates,R)
        z={t:complete(b[1],t,old,basis) for t,b in bank.items()}
        return z,R
    p=.32671;h=.00019;u0=.125
    for n,nu in ((125,104),(217,192)):
        # Phase values are the same fixed radial clock as in the actual parent; keep
        # all original radial stations in this finite check of radial finite differences.
        rtest=np.unique(np.r_[rs,np.linspace(.0015,1.059,89),p+np.arange(-2,3)*h])
        z,rr=world(n,nu,rtest,[0.,.5,1.]);idx=np.argmin(abs(rr-p));j=int(round(nu*u0))%nu
        addr=[int(np.argmin(abs(rr-(p+i*h))))*nu+j for i in range(-2,3)]
        checks=[]
        for t,a in z.items():
            v=a[0,addr];dr=(v[0]-8*v[1]+8*v[3]-v[4])/(12*h)
            rr2=(-v[0]+16*v[1]-30*v[2]+16*v[3]-v[4])/(12*h*h)
            du=(a[2,addr[0]]-8*a[2,addr[1]]+8*a[2,addr[3]]-a[2,addr[4]])/(12*h)
            k=addr[2]
            checks.append([float(np.linalg.norm(m-a[i,k])/(1+np.linalg.norm(a[i,k]))) for m,i in ((dr,1),(rr2,3),(du,4))])
        rec['registration_checks'].append(dict(raw=n,angular=nu,radial=p,angle_fraction=u0,errors=checks));save()
        if max(max(q) for q in checks)<.003:break
    if max(max(q) for q in checks)>=.003:raise ArithmeticError(('full material derivative guard',checks))
    z,rr=world(97,64,np.unique(np.r_[rs,np.linspace(.003,1.056,48)]),times)
    for h,cap in ((.035,.09),(.062,.14),(.091,.19)):
        tags=tag_patches(z,rr,64,224,flag,h,16)
        y,templates=install(z,rr,64,tags,cap);core=np.any(np.asarray([(w[0]==1.)&np.all(w[1:]==0.,axis=0) for i,w,X,F in templates]),axis=0)
        T=y[0.][1:3,core].transpose(1,0,2)
        g=T@T.swapaxes(1,2);err=[]
        for t,a in y.items():
            A=a[1:3,core].transpose(1,0,2);err.append(float(np.max(abs(A@A.swapaxes(1,2)-g))))
        if max(err)>3e-9:raise ArithmeticError(('the common registered core changed',err))
        info=dict(radius=h,template_cap=cap,tags=tags,core_points=int(np.sum(core)),core_gram=max(err),sections=[])
        for t,a in y.items():
            m=measures(a,y[0.],rr,64,rad,flag,t==1.);m['t']=float(t);info['sections'].append(m)
        rec['fields'].append(info);save()
        print('ACTUAL OPEN DISKS WITH AN INDEPENDENTLY CHANGED INITIAL GRAM',h,len(tags),max(err),info['sections'][0],info['sections'][-1],flush=True)
    extra=np.array([p[0] for b in rec['fields'] for p in b['tags']])
    rs2=np.unique(np.r_[rs,extra,np.linspace(.00112,1.059,94),np.array(c['Plate'].SPANS).ravel()])
    ft=np.unique(np.r_[knots,times,.39*knots[:-1]+.61*knots[1:]])
    z,rr=world(191,192,rs2,ft)
    for i,field in enumerate([None,*rec['fields']]):
        if field is None:y=z
        else:y,_=install(z,rr,192,field['tags'],field['template_cap'])
        info=[]
        for t,a in y.items():
            row=measures(a,y[0.],rr,192,rad,flag,t==1.);row['t']=float(t);info.append(row)
        rec['independent'].append(dict(field=i-1,sections=info));save()
        print('INDEPENDENT SHARED HU MATERIAL DISKS AND NEW INITIAL CURVATURE',i-1,
              {k:max(s[k] for s in info) for k in ('gram','focal','ordinary','opposite','rim','forced')},
              info[0]['positive_area'],info[0]['maxnorm'],info[-1]['signed'],flush=True)


def start(c,p):
    c['capture_complete_material_jets']=True
    return actual.run(c,p,continuation=run)


if __name__=='__main__':
    p=Path(sys.argv[-1]);actual.world.main(sys.argv[1:-1],experiment=lambda c:start(c,p))

"""Parallel caps with the same cylindrical waist metric and a C2 material ray registration."""
from pathlib import Path
import sys
import json
import numpy as np
from r940_advance_the_actual_macro_clock_from_a_saved_partial_waist_preparation_with_every_rejected_curvature_foot_in_the_next_cone import Motion,Bumps,Bank,distinct,report,price,R
from r940_transport_the_macro_waist_at_a_depth_dependent_time_on_the_attained_full_world_with_both_actual_partial_derivatives import geometry,support_modes,raw,normalized
from r940_release_the_two_horizontal_tangent_directions_of_the_attained_macro_cap_by_complete_height_dependent_plane_maps import inverse_frame

class Acquired(Motion):
    def __init__(self,root,aux):
        super().__init__(root,aux)
        s=report(aux,'continued-macro-with-the-actual-partial-shape-and-every-new-focal-foot.json')
        if not s['saved_stationary_parent'] or 'coefficients' not in s:raise ValueError('no admissible actual rolling-guarded parent')
        self.P=Bumps(s['new_features'],s['axis']);self.C=np.asarray(s['coefficients'][-1]);self.newq=s['macro_times'][-1]
        self.reference=s.get('peak',self.global_peak);self.dt=self.newq-self.q
        self.contacts+=[v['hit'] for tr in s['traces'] for v in tr.get('rows',[])]
    def physical(self,points,dt):
        return self.P.at(self.from_pack(points,dt),1.,self.C)
    def batch(self,y,u,dt):
        A=[];X=[];ws=[]
        for j in range(0,len(y),120):
            b=self.pack(y[j:j+120],u[j:j+120]);A.append(b.left);X.append(self.physical(b,dt));ws.append(b.wfull)
        return np.concatenate(A),np.concatenate(X),[np.concatenate([v[j] for v in ws]) for j in range(4)]

def oriented(X):
    T=X[:,1:3];n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    sign=np.where((n*X[:,0]).sum(axis=1)<0.,-1.,1.)
    if np.any(sign!=sign[0]):raise ValueError('the current frame contains a non-star patch')
    n*=sign[:,None];h=(X[:,3:]*n[:,None]).sum(axis=2)
    L=inverse_frame(T);U=L@T;S=L@h[:,[0,1,1,2]].reshape(-1,2,2)@L.transpose(0,2,1)
    return n,U,S

def parallel_data(X,d):
    n,U,S=oriented(X);I=np.eye(2);B=I-d*S
    if np.linalg.eigvalsh(B).min()<=0:return None
    ell=np.array([1/(1+d),1/(1+d),1.]);co=n/ell
    size=np.linalg.norm(co,axis=1);nn=co/size[:,None];Y=(X[:,0]+d*n)*ell
    h=(S@np.linalg.inv(B))/size[:,None,None]
    W=(X[:,1:3]@U.transpose(0,2,1))@B@U*ell
    normal_support=(Y*nn).sum(axis=1);z=U[:,:,2]
    metric=np.eye(2)[None,:,:]/(1+d)**2+(1-1/(1+d)**2)*z[:,:,None]*z[:,None,:]
    L=np.linalg.inv(np.linalg.cholesky(metric))
    k=np.linalg.eigvalsh(L@h@L.transpose(0,2,1))
    return Y,nn,W,U,h,ell,k,normal_support

def waist(M,u,dt,d):
    # The original pre-normalized material arc S0 is multiplied by p.scale[0].
    p=M.S.p;W=p.waist;w=p.w;sc=p.scale[0];q=M.q+dt
    kk,coef=support_modes(M.F.offset+(M.end+dt-M.F.anchor)*M.F.speed)
    rho=(1-kk**2)*coef;arc=(1+d)*W.S0(u%(2*np.pi));lo=np.zeros_like(u);hi=np.full_like(u,2*np.pi)
    for _ in range(56):
        th=(lo+hi)/2;delta=(1-q)*W.r0(th)+q*W.r1(th)+np.sin(th[:,None]*kk)@(rho/kk)+d/sc*th-arc
        hi=np.where(delta>=0,th,hi);lo=np.where(delta<0,th,lo)
    if np.max(abs(delta))>3e-9:raise ArithmeticError(('actual parallel waist arc',np.max(abs(delta))))
    n=np.exp(1j*th);param=th+W.inv(th)
    for _ in range(2):
        v,_,_,b,_,_=geometry(w,param);param-=np.angle(v/n)/b
    _,_,_,_,_,r0=geometry(w,param);_,l,ld,_,_,_=geometry(w,u)
    from r940_install_the_actual_initial_third_waist_jet_on_every_phase_of_the_same_frozen_metric_cap_movie import ellipse
    re=W.R+ellipse(n.real,n.imag,W.a,W.d)[0]+ellipse(n.imag,n.real,W.b,W.d)[0]
    radius=sc*((1-q)*r0[0]+q*re+np.cos(th[:,None]*kk)@rho)
    g=(1-q)*w.curve(param,0)+q*W.support(th)[0]+(np.cos(th[:,None]*kk)@coef-1j*(np.sin(th[:,None]*kk)@(kk*coef)))*n
    G=(sc*g+d*n)/(1+d);speed=sc*l
    vals=(G,1j*n*speed,1j*n*sc*ld-n*speed**2*(1+d)/(radius+d))
    return np.stack([np.stack((v.real,v.imag,np.zeros(len(v))),axis=1) for v in vals],axis=1)

def guide(M,y,u,dt,d,X,w):
    us,idx=np.unique(u,return_inverse=True);D=(waist(M,us,dt,d)-waist(M,us,dt,0.))[idx]
    z=np.clip((y-.05)/.43,0.,1.);b=1-10*z**3+15*z**4-6*z**5
    by=-30*z*z*(1-z)**2/.43;byy=-60*z*(1-z)*(1-2*z)/.43**2
    raw=np.stack([b[:,None]*D[:,0],by[:,None]*D[:,0],b[:,None]*D[:,1],byy[:,None]*D[:,0],by[:,None]*D[:,1],b[:,None]*D[:,2]],axis=1)
    return X+normalized(w,raw)

def ray_world(M,y,u,dt,d,A,X,w):
    H=guide(M,y,u,dt,d,X,w);g=H[:,0];a,b=y.copy(),u.copy();lam=np.ones(len(y));history=[]
    for it in range(11):
        if it==0:V=X;hw=w
        else:_,V,hw=M.batch(a,b,dt)
        data=parallel_data(V,d)
        if data is None:return None
        Y,n,W,U,h,ell,k,sup=data
        err=Y-lam[:,None]*g;peak=float(np.linalg.norm(err,axis=1).max());history.append(peak)
        if peak<3e-11:break
        mat=np.stack([W[:,0],W[:,1],-g],axis=2)
        delta=np.linalg.solve(mat,-err[:,:,None])[:,:,0]
        rr=np.sqrt(np.maximum(1-a,1e-16));az=hw[0];rz=hw[1]
        dr=-delta[:,0]/(2*rr*az);angular=rr*delta[:,1]/rz
        dz=(dr+1j*angular)*np.exp(1j*b);fac=np.minimum(1.,.085/np.maximum(abs(dz),1e-30))
        v=rr*np.exp(1j*b)+fac*dz;a=np.clip(1-abs(v)**2,0.,1-3e-14);b=np.angle(v)%(2*np.pi)
        lam+=fac*delta[:,2]
    if history[-1]>=3e-8 or min(lam)<=0:return dict(failed=history)
    # Reconstruct all material derivatives from the implicit radius, requiring no third derivative of the old world.
    den=(n*g).sum(axis=1)
    if den.min()<=0:return dict(failed=history,minimum_transversality=float(den.min()))
    first=-(H[:,1:3]*n[:,None]).sum(axis=2)*lam[:,None]/den[:,None]
    T=lam[:,None,None]*H[:,1:3]+first[:,:,None]*g[:,None]
    plane=(T/ell)@U.transpose(0,2,1)
    form=plane@h@plane.transpose(0,2,1)
    second=lam[:,None,None]*H[:,3:]
    for j,(v,z) in enumerate(((0,0),(0,1),(1,1))):
        second[:,j]+=first[:,v,None]*H[:,z+1]+first[:,z,None]*H[:,v+1]
        second[:,j]+=((form[:,v,z]-(second[:,j]*n).sum(axis=1))/den)[:,None]*g
    F=np.concatenate((lam[:,None,None]*g[:,None],T,second),axis=1)
    alt=(T[:,0]*np.cross(T[:,1],F[:,0])).sum(axis=1)
    if np.any(alt*alt[0]<=0):return dict(failed=history,guide_fold=True)
    return dict(world=F,max_ray_error=history[-1],iterations=it+1,tangency=float(np.max(abs((T*n[:,None]).sum(axis=2)))))

def complete_chart(M,B,dt,d,X,w):
    y,u=B.y,B.u;ids=np.flatnonzero(y<.94);sw=[z[ids] for z in w];A=B.left
    z=ray_world(M,y[ids],u[ids],dt,d,A[ids],X[ids],sw)
    if z is None:return dict(failed="singular radial reconstruction")
    if "world" not in z:return z
    F=X.copy();D=raw(sw,z.pop("world")-X[ids]);t=np.clip((y[ids]-.78)/.16,0.,1.)
    b=1-10*t**3+15*t**4-6*t**5;by=-30*t*t*(1-t)**2/.16;byy=-60*t*(1-t)*(1-2*t)/.16**2
    Q=b[:,None,None]*D;Q[:,1]+=by[:,None]*D[:,0];Q[:,3]+=2*by[:,None]*D[:,1]+byy[:,None]*D[:,0];Q[:,4]+=by[:,None]*D[:,2]
    F[ids]+=normalized(sw,Q);N=np.cross(F[:,1],F[:,2]);N/=np.linalg.norm(N,axis=1)[:,None]
    pr,gm,fc=price(np.stack((A,F)),R,True)
    hard=abs(y)<1.e-13
    if not np.any(hard):raise ValueError("missing true cylindrical interface")
    hh=F[hard,1:3];L=inverse_frame(A[hard,1:3]);delta=np.linalg.eigvalsh((L@hh)@(L@hh).transpose(0,2,1))-1
    seam_g=float(np.max(abs(delta)))
    if seam_g>4e-7:return dict(failed="complete registered cylinder material array",waist=seam_g,**z)
    return dict(gram=float(max(pr['peak'],B.pole)),focus=float(max(pr['focal'])),ordinary=float(max(v[0] for v in pr['held_ordinary_and_opposite'])),
                opposite=float(min(v[1] for v in pr['held_ordinary_and_opposite'])),support=float(min(pr['support'])),
                mirror=float(np.min(F[:,0,2]-R*abs(N[:,2]))),waist=seam_g,exact_unchanged_pole=B.pole,**z)

def main(root,aux,out):
    out.mkdir(exist_ok=True);M=Acquired(root,aux);F=Bank(M,46,67,.432,distinct(M.contacts,19))
    # Whole held world positions and both signed principal curvatures decide which offsets merit a true C2 registration.
    v=np.array([.00012,.00030,.00065,.0013,.0026,.0045,.0075,.012,.020]);dset=np.r_[0.,v,-v,.025]
    horizons=np.unique(np.minimum(1.,M.newq+np.array([0,.00018,.00055,.0013,.003,.007,.016,.038,.09,.20,.43,.85])))
    save=dict(parent=M.newq,prior_actual_peak=M.reference,priced=[],registered=[]);last=0.
    reachable=M.newq;profile=[(M.newq,0.)];save['between']=[]
    for k0,q in enumerate(horizons):
        dt=float(q-M.q);x=M.P.at(F.at(dt).base[0],1.,M.C)
        candidates=[];recs=[]
        for d in dset:
            try:p=parallel_data(x,d)
            except ValueError:break
            if p is None:continue
            Y,n,T,U,h,ell,k,sp=p;fcc=R*np.max(abs(k))
            z=dict(d=float(d),f=float(fcc),concave=float(R*np.max(k)),convex=float(-R*np.min(k)),support=float(sp.min()),mirror=float(np.min(Y[:,2]-R*abs(n[:,2]))))
            recs.append(z)
            if fcc<1 and z['support']>R and z['mirror']>=0:candidates.append(z)
        save['priced'].append([q,recs]);print('TRUE SIGNED PARALLEL CURVATURE AND SUPPORT',q,[(v['d'],v['concave'],v['convex']) for v in recs],flush=True)
        # Select at most three genuinely distinct offsets for the registered physical metric of the same sphere.
        qsort=sorted(candidates,key=lambda v:abs(v['d']))
        if q==M.newq:qsort=[v for v in qsort if v['d']==0]
        choices=qsort[:1]
        if qsort:choices+=[min(qsort,key=lambda v:v['f'])];choices+=[min(qsort,key=lambda v:abs(v['d']-last))]
        tested=[]
        for row in choices:
            d=row['d']
            if any(v['d']==d for v in tested):continue
            X=x
            if not d:
                info,_,_=price(np.stack((F.left,X)),R,True)
                val=dict(gram=float(max(info['peak'],F.pole)),focus=float(max(info['focal'])),ordinary=float(max(v[0] for v in info['held_ordinary_and_opposite'])),
                         opposite=float(min(v[1] for v in info['held_ordinary_and_opposite'])),support=min(info['support']),mirror=row['mirror'])
            else:
                w=[np.concatenate([b.wfull[k] for b in F.packs]) for k in range(4)]
                try:val=complete_chart(M,F,dt,d,X,w)
                except (np.linalg.LinAlgError,ValueError,ArithmeticError) as exc:val=dict(failed=str(exc))
            marks=waist(M,np.arange(4)*np.pi/2,dt,d)[:,0];long=float(np.linalg.norm(marks[0]-marks[2]));short=float(np.linalg.norm(marks[1]-marks[3]))
            tested.append(dict(d=d,long_diameter=long,short_diameter=short,material_half_change=(1.9885446-short)/2,
                        image_diameter_witness=(long-2.06212707232)/2,**(val if val is not None else dict(failed='nonregular parallel'))))
        save['registered'].append([q,tested]);name=out/'signed-parallel-waist-and-actual-ray-registered-full-cap.json';name.write_text(json.dumps(save))
        valid=[v for v in tested if 'gram' in v and v['focus']<1 and v['support']>R and v['mirror']>=0 and v['opposite']>.999997 and v['ordinary']<1.000003]
        if k0==0 and not valid:reachable=None;profile=[]
        if valid and k0>0 and reachable==horizons[k0-1]:
            a,b=profile[-1];passed=None
            for v in sorted(valid,key=lambda w:w['gram'])[:2]:
                d=v['d'];between=[]
                for f in (.2,.4,.6,.8):
                    qt=a+f*(q-a);dd=b+f*(d-b);dt0=qt-M.q;xp=M.P.at(F.at(dt0).base[0],1.,M.C)
                    if not dd:
                        rawp=price(np.stack((F.left,xp)),R,True)[0];N=np.cross(xp[:,1],xp[:,2]);mirror=float(min(xp[:,0,2]-R*abs(N[:,2])/np.linalg.norm(N,axis=1)))
                        val=dict(gram=float(max(rawp['peak'],F.pole)),focus=max(rawp['focal']),ordinary=max(x[0] for x in rawp['held_ordinary_and_opposite']),opposite=min(x[1] for x in rawp['held_ordinary_and_opposite']),support=min(rawp['support']),mirror=mirror)
                    else:
                        w=[np.concatenate([a.wfull[j] for a in F.packs]) for j in range(4)]
                        try:val=complete_chart(M,F,dt0,dd,xp,w)
                        except (ArithmeticError,np.linalg.LinAlgError,ValueError) as exc:val=dict(failed=str(exc))
                    between.append([qt,dd,val])
                    if 'gram' not in val or val['focus']>=1 or val['ordinary']>=1.000003 or val['opposite']<=.999997 or val['support']<=R or val['mirror']<0:break
                save['between'].append(between)
                if len(between)==4 and 'gram' in between[-1][-1] and all(y['focus']<1 and y['ordinary']<1.000003 and y['opposite']>.999997 and y['support']>R and y['mirror']>=0 for _,_,y in between):passed=v;break
            if passed:reachable=q;last=passed['d'];profile.append((q,last))
        save['reached_raw_support_coordinate']=reachable;save['piecewise_linear_signed_offset']=profile;name.write_text(json.dumps(save))
        print('ACTUAL RAY REGISTERED MATERIAL CAP AT FIXED SOURCE MACRO',q,tested,flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))

"""Decrease the physical vertical support shift and bound the whole reflected cap by a common convex set."""
from pathlib import Path
import hashlib,json,sys
import numpy as np
from r940_use_a_compact_convex_maximum_and_a_translated_rolling_support_to_close_the_single_seat_positive_cap import Curve,ConvexJoin,Mouth,NormalMap,TAU,dot,metric_price

def body_width(Y,donor,shift,q,delta,tau,ro,radius_extra):
    # Directional mesh bounds the finite-node/analytic-ellipsoid auxiliary hull diameter from below and above.
    # The continuous rolling curve needs its separate interpolation allowance.
    na=384;nb=192
    az=np.arange(na)*TAU/na;be=(np.arange(nb//2+1))*np.pi/nb
    az,be=np.meshgrid(az,be);dirs=np.column_stack([np.cos(az).ravel()*np.cos(be).ravel(),np.sin(az).ravel()*np.cos(be).ravel(),np.sin(be).ravel()])
    b=ro+tau*np.log(1025)+shift*q+.5*delta+radius_extra
    O=np.array([0,0,donor[0]]);axes=np.array(donor[1:]);peak=0.;worst=None
    for d in np.array_split(dirs,70):
        def half(v):
            h=(Y@v.T).max(axis=0);e=v@O+np.linalg.norm(v*axes,axis=1)
            return np.maximum(h,np.maximum(h,e)+shift*v[:,2])
        flip=np.array([1,1,-1])
        w=np.maximum(half(d),half(d*flip))+np.maximum(half(-d),half(-d*flip))+2*b
        j=int(np.argmax(w))
        if w[j]>peak:peak=float(w[j]);worst=d[j].tolist()
    cover=.5*np.hypot(TAU/na,np.pi/nb)
    return dict(auxiliary_hull_diameter_sample=peak,auxiliary_hull_diameter_upper=peak/np.cos(cover),worst_direction=worst)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    f=next(Path(sys.argv[3]).rglob(cfg['member']));assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sha']
    raw=np.load(f);u0=TAU*np.arange(len(raw['k']))/len(raw['k']);runs=[];wallet=[]
    for ro in cfg['radii']:
        cv=Curve(raw,ro);X,N,T,V,Y,Yp,Ypp,Np=cv.data(u0)
        speed=np.linalg.norm(cv.f(u0,1)[:,:3],axis=1);zz=dict(raw)
        zz.update(X=X,N=N,T=T,V=V,k=dot(Np,T)/speed,m=dot(Np,V)/speed);r=Mouth(zz)
        normal=NormalMap(r,*cfg['chart'])
        sv=np.r_[.007,np.linspace(.025,.97,55),.987,.997];u=TAU*(np.arange(237)+.173)/237
        ns=normal.mesh(sv,u)
        for st,sh,q,delta,axes in cfg['designs']:
            rim_N=N[::4];rim_support=dot(Y[::4],rim_N)
            nz=rim_N[:,2]
            if np.max(nz)>=-1e-6:raise ValueError(("unsafe normal sign",float(np.max(nz))))
            # Leave strict donor margin at EVERY input direction, and pay soft-max competition separately.
            donor_alt=np.max((np.linalg.norm(rim_N*np.array(axes),axis=1)-rim_support+.0008)/(-nz))
            donor=[float(donor_alt)]+axes
            param=[st,sh,q,delta,1.e-12,donor]
            shape=ConvexJoin(r,cv,param,7,4)
            zb=N[::8];y=Y[::8];d=np.r_[np.array(donor[1:])];o=np.array([0,0,donor[0]])
            top=zb@shape.centers.T;val=np.c_[top,zb@o+np.linalg.norm(zb*d,axis=1)]
            mx=val.max(axis=1);soft=mx+st*np.log(np.exp((val-mx[:,None])/st).sum(axis=1))
            rim=float((dot(y,zb)-soft-sh*(zb[:,2]+q)-delta).min())
            if rim<=0:
                runs.append(dict(radius=ro,param=param,rim_dominance=rim));continue
            loc=ns['phi'].ravel();be=ns['beta'].ravel();X0=[];Q0=[]
            for i in range(0,len(loc),270):
                try:x,y=shape.anchors(loc[i:i+270],be[i:i+270])
                except ValueError as ex:
                    runs.append(dict(radius=ro,param=param,error=str(ex),rim_dominance=rim));x=[];break
                X0.extend(x);Q0.extend(y)
            if len(X0)!=len(loc):continue
            xs=np.asarray(X0);qs=np.asarray(Q0);a=qs[:,0];b=qs[:,1];c=qs[:,2]
            mr=float(np.min((a+c-np.hypot(a-c,2*b))/2));ds=float(2*np.linalg.norm(xs,axis=1).max())
            cb=np.cos(be);az=loc+r.phase;nn=np.c_[cb*np.cos(az),cb*np.sin(az),np.sin(be)]
            fl=float(dot((xs-cfg['required_r']*nn)*[1,1,.025],nn).min())
            row=dict(radius=ro,param=param,rim_dominance=rim,working_radius=mr,candidate_centered_diameter=ds,rolling_flow=fl,
                continuous_curve_sample_acceleration=float(np.linalg.norm(Ypp,axis=1).max()),contact=shape.track)
            runs.append(row);score=100*np.maximum(0,cfg['required_r']+.0003-mr)+5*np.maximum(0,.004-fl)+ds
            wallet.append((float(score),len(runs)-1))
    if not wallet:raise ValueError(str(runs))
    for _,idx in sorted(wallet)[:4]:
        q=runs[idx];ro=q['radius'];cv=Curve(raw,ro);Y=cv.data(u0)[4]
        tau,shift,level,delta,dc,donor=q['param']
        q['hull']=body_width(Y[::2],donor,shift,level,delta,tau,ro,2e-6)
    pick=min([idx for _,idx in sorted(wallet)[:4]],key=lambda i:runs[i]['hull']['auxiliary_hull_diameter_upper'])
    R=runs[pick];cv=Curve(raw,R['radius']);X,N,T,V,Y,Yp,Ypp,Np=cv.data(u0);speed=np.linalg.norm(cv.f(u0,1)[:,:3],axis=1)
    zz=dict(raw);zz.update(X=X,N=N,T=T,V=V,k=dot(Np,T)/speed,m=dot(Np,V)/speed);r=Mouth(zz)
    shape=ConvexJoin(r,cv,R['param'],7,4);normal=NormalMap(r,*cfg['chart'])
    u=TAU*(np.arange(384)+.417)/384;sv=np.r_[.0019,np.linspace(.009,.99,109),.9968,.9985]
    ns=normal.mesh(sv,u);vv=ns['phi'].ravel();be=ns['beta'].ravel();X=[];Q=[]
    for i in range(0,len(vv),240):
        x,q=shape.anchors(vv[i:i+240],be[i:i+240]);X.extend(x);Q.extend(q)
    X=np.array(X).reshape(len(sv),len(u),3);Q=np.array(Q).reshape(*X.shape)
    az=vv+r.phase;cb=np.cos(be);nn=np.c_[cb*np.cos(az),cb*np.sin(az),np.sin(be)].reshape(*X.shape)
    radii=(Q[:,:,0]+Q[:,:,2]-np.hypot(Q[:,:,0]-Q[:,:,2],2*Q[:,:,1]))/2
    A=dot((X-cfg['required_r']*nn)*[1,1,.025],nn)
    f=out/'downward-budgeted-whole-one-seat-cap-and-normal-atlas.npz'
    np.savez_compressed(f,s=sv,u=u,position=X,radii=Q,normals=nn,parameters=json.dumps(R['param']),
        coefficients=np.zeros(1),radius=R['radius'],source=cfg['sha'],chart=cfg['chart'])
    res=dict(actual_centered_diameter=float(2*np.linalg.norm(X,axis=2).max()),min_radius=float(radii.min()),
        rolling_flow=float(A.min()),contact=shape.track,member=hashlib.sha256(f.read_bytes()).hexdigest())
    (out/'whole-small-shift-cap-geometry-and-rolling-hull-diameters.json').write_text(json.dumps(dict(designs=runs,pick=pick,final=res)))
    print(json.dumps(dict(count=len(runs),best=R,actual=res)),flush=True)
if __name__=='__main__':main()

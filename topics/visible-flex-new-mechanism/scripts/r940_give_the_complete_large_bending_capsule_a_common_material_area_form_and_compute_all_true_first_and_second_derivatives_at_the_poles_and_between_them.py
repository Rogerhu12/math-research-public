"""Actual equal-area material coordinates on the whole large bending capsule, including the polar disks."""
import json,time
from pathlib import Path
import numpy as np
from capsule import (A0,AREA,C_AREA,DIST,H,HEIGHT,R0,S,alpha,beta,cap_profile,chart,curvature,data,
                     diag,integral_ramp,pose,quad,ramp,dramp)
def chi(v,margin,width):
    v=np.asarray(v);x=np.minimum(v,1-v)
    t=np.clip((x-margin)/width,0.,1.);g=np.where(x<=margin,0.,np.where(x<margin+width,width*integral_ramp(t),x-margin-width/2))
    n=1-2*margin-width
    out=np.where(v<=.5,g/n,1-g/n)
    q=ramp(t)/n;sec=np.where(v<=.5,1.,-1.)*dramp(t)/(width*n)
    third=60*t*(1-t)*(1-2*t)/(width**2*n)
    return out,q,sec,third
def cap_area(v):
    v=np.asarray(v);w=np.minimum(v,H);ramp_part=w-quad(lambda t:(w[...,None]-t)*np.sin(beta(t)),w)/R0
    return ramp_part+np.where(v>H,(np.sin(beta(v))-np.sin(H/2))/R0,0.)
def fields(s,a,L,K,k):
    s=np.asarray(s);y=abs(s);ss=np.clip(s,-L/2,L/2);sg=np.sign(s)
    al=alpha(ss,L,k);ka,kp=curvature(ss,L,k)
    HH=AREA/2+a*ss;J=-a*a*(al+K/2);hp=np.full(s.shape,a);hpp=np.zeros(s.shape)
    jp=-a*a*ka;jpp=-a*a*kp
    qq=ss-a*al;qp=1-a*ka;qpp=-a*kp
    cap=y>L/2
    if np.any(cap):
        v=np.minimum(S,(y[cap]-L/2)*R0/a);r,z,sin,cos,kb=cap_profile(v)
        HH[cap]+=sg[cap]*a*a/R0*cap_area(v)
        hp[cap]=a*r;hpp[cap]=-sg[cap]*sin
        jp[cap]=0.;jpp[cap]=0.
        qq[cap]+=sg[cap]*(a*v/R0);qp[cap]=1.;qpp[cap]=0.
    return HH,J,hp,hpp,jp,jpp,qq,qp,qpp
def evaluate(t,v,theta,margin,width):
    a,L,K,k=data(t);c=-a*a*K
    v,theta=np.broadcast_arrays(v,theta)
    shape=v.shape;v=v.ravel();theta=theta.ravel()
    ch,cp,cpp,cppp=chi(v,margin,width)
    b=c*cp/AREA;bp=c*cpp/AREA;bpp=c*cppp/AREA
    u=theta.copy()
    for it in range(7):u-=(u+b*np.sin(u)-theta)/(1+b*np.cos(u))
    co=np.cos(u);si=np.sin(u);den=1+b*co
    ui=np.stack([-bp*si/den,1/den],axis=1)
    uij=np.stack([-(bpp*si+2*bp*co*ui[:,0]-b*si*ui[:,0]**2)/den,
                   -(bp*co*ui[:,1]-b*si*ui[:,0]*ui[:,1])/den,
                   b*si*ui[:,1]**2/den],axis=1)
    lo=np.full(v.shape,-(L/2+S*a/R0));hi=-lo
    s=(2*v-1)*hi
    for it in range(26):
        HH,J,hp,hpp,jp,jpp,q,qp,qpp=fields(s,a,L,K,k)
        f=HH+(J-c*ch)*co-AREA*v;ds=hp+jp*co
        finished=abs(f)<2e-14
        up=f>0
        lo=np.where((~up)&(~finished),s,lo);hi=np.where(up&(~finished),s,hi)
        trial=s-f/np.maximum(ds,1e-15)
        s=np.where(finished,s,np.where((trial>lo)&(trial<hi),trial,(lo+hi)/2))
    HH,J,hp,hpp,jp,jpp,q,qp,qpp=fields(s,a,L,K,k)
    F=HH+(J-c*ch)*co-AREA*v;ds=hp+jp*co
    if abs(F).max()>1e-10:raise ArithmeticError(('area inverse',abs(F).max()))
    C=J-c*ch
    sv=np.stack([AREA+c*cp*co,np.zeros_like(u)],axis=1)+C[:,None]*si[:,None]*ui
    sv/=ds[:,None]
    sij=[]
    for j,(i,l) in enumerate(((0,0),(0,1),(1,1))):
        term=(hpp+jpp*co)*sv[:,i]*sv[:,l]-jp*si*(sv[:,i]*ui[:,l]+sv[:,l]*ui[:,i])
        term-=C*co*ui[:,i]*ui[:,l]
        term+=c*cp*si*(ui[:,i]*(l==0)+ui[:,l]*(i==0))-c*cpp*co*(i==0)*(l==0)-C*si*uij[:,j]
        sij.append(-term/ds)
    sij=np.stack(sij,axis=1);qi=qp[:,None]*sv
    qij=np.stack([qp*sij[:,j]+qpp*sv[:,i]*sv[:,l] for j,(i,l) in enumerate(((0,0),(0,1),(1,1)))],axis=1)
    base,N=chart(t,q,u);W=base.copy()
    for j in range(2):W[:,1+j]=qi[:,j,None]*base[:,1]+ui[:,j,None]*base[:,2]
    for j,(i,l) in enumerate(((0,0),(0,1),(1,1))):
        W[:,3+j]=qij[:,j,None]*base[:,1]+uij[:,j,None]*base[:,2]+(qi[:,i]*qi[:,l])[:,None]*base[:,3]+(
                   qi[:,i]*ui[:,l]+qi[:,l]*ui[:,i])[:,None]*base[:,4]+(ui[:,i]*ui[:,l])[:,None]*base[:,5]
    return W.reshape(shape+(6,3)),N.reshape(shape+(3,)),q.reshape(shape),u.reshape(shape)
def pole(t,side,xy):
    a,L,K,k=data(t);xy=np.asarray(xy)
    c,T,n=pose(np.array([side*L/2]),L,k);c,T,n=c[0],T[0],n[0];b=np.array([0.,0.,1.])
    rr=a/R0;d=np.sum(xy*xy,axis=1);g=np.sqrt(1-d/(4*rr**2))
    D=xy[:,0,None]*n+xy[:,1,None]*b
    tip=c+side*a*HEIGHT*T
    X=tip+g[:,None]*D-side*(d/(2*rr))[:,None]*T
    gi=-xy/(4*rr**2*g[:,None]);gij=-np.eye(2)[None]/(4*rr**2*g[:,None,None])-xy[:,:,None]*xy[:,None,:]/(16*rr**4*g[:,None,None]**3)
    basis=(n,b);W=[X]
    for i in range(2):W.append(gi[:,i,None]*D+g[:,None]*basis[i]-side*xy[:,i,None]*T/rr)
    for i,j in ((0,0),(0,1),(1,1)):
        W.append(gij[:,i,j,None]*D+gi[:,i,None]*basis[j]+gi[:,j,None]*basis[i]-side*(i==j)*T/rr)
    return np.stack(W,axis=1),side*(1-d[:,None]/(2*rr**2))*T+g[:,None]*D/rr
def relative(w,w0):
    a=w[...,1:3,:];b=w0[...,1:3,:];g=a@a.swapaxes(-1,-2);h=b@b.swapaxes(-1,-2)
    he,Q=np.linalg.eigh(h);isq=(Q/np.sqrt(he)[...,None,:])@Q.swapaxes(-1,-2)
    e=np.linalg.eigvalsh(isq@g@isq)
    return dict(max_log=float(np.max(abs(np.log(e)))),rms_log=float(np.sqrt(np.mean(np.log(e)**2))),
                maximum_relative=float(np.max(abs(e-1))),minimum_relative=float(e.min()))
def main():
    out=Path('result');out.mkdir(exist_ok=True);tic=time.monotonic()
    vv,uu=np.meshgrid((np.arange(21)+.46)/21,2*np.pi*(np.arange(32)+.17)/32,indexing='ij')
    results=[]
    for margin in (.015,.035,.065):
        for width in (.08,.14,.22,.32,.40):
            pairs=[evaluate(h,vv,uu,margin,width)[0] for h in (0.,.25,.5,.75,1.)]
            table=[relative(w,pairs[0]) for w in pairs]
            score=max(t['max_log']+.4*t['rms_log'] for t in table)
            results.append(dict(margin=margin,width=width,score=score,metrics=table))
    opt=min(results,key=lambda z:z['score']);mar=opt['margin'];wid=opt['width']
    v=np.linspace(0.,1.,112)[1:-1];u=2*np.pi*(np.arange(96)+.06)/96
    V,U=np.meshgrid(v,u,indexing='ij')
    W=[];N=[];coords=[];report=[]
    for t in np.linspace(0.,1.,9):
        w,n,q,ang=evaluate(t,V,U,mar,wid);W.append(w);N.append(n);coords.append(np.stack([q,ang],-1))
        G,K=diag(w,n)
        ar=np.sqrt(np.linalg.det(G));rel=relative(w,W[0])
        report.append(dict(t=float(t),area_form_absolute_error=float(np.max(abs(ar-AREA))),metric=rel,
               kappa=[float(K.min()),float(K.max())],inverse_global_monotonic_lower=1-abs(data(t)[0]**2*data(t)[2]/AREA)/(1-2*mar-wid)))
    xy=np.array([[0.,0.],[.03,.02],[-.07,.05],[.14,-.08]])
    P=np.stack([[pole(t,s,xy)[0] for s in (-1,1)] for t in np.linspace(0.,1.,9)])
    PN=np.stack([[pole(t,s,xy)[1] for s in (-1,1)] for t in np.linspace(0.,1.,9)])
    # Coordinate-difference derivatives of actual world positions at uniform, non-seam held stations.
    r=np.random.default_rng(62439);vtest=r.uniform(.012,.988,32);utest=r.uniform(-np.pi,np.pi,32);w0=evaluate(.46,vtest,utest,mar,wid)[0]
    errs=[]
    for h in (.0001,.00004,.000015):
        vplus=evaluate(.46,vtest+h,utest,mar,wid)[0];vminus=evaluate(.46,vtest-h,utest,mar,wid)[0]
        uplus=evaluate(.46,vtest,utest+h,mar,wid)[0];uminus=evaluate(.46,vtest,utest-h,mar,wid)[0]
        calc=[(vplus[:,0]-vminus[:,0])/(2*h),(uplus[:,0]-uminus[:,0])/(2*h),
              (vplus[:,1]-vminus[:,1])/(2*h),(vplus[:,2]-vminus[:,2])/(2*h),(uplus[:,2]-uminus[:,2])/(2*h)]
        errors=[float(np.max(np.linalg.norm(x-w0[:,i+1],axis=1)/np.maximum(1,np.linalg.norm(w0[:,i+1],axis=1)))) for i,x in enumerate(calc)]
        errs.append([h,errors])
    summary=dict(runtime=time.monotonic()-tic,choice=[mar,wid],score_all=results,actual_held=report,independent_jet_errors=errs,
      scope='Exact common area form on the entire closed family. A common conformal/metric tensor is a separate unsolved condition. Each pole chart uses equal-area plane coordinates and is regular.')
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    np.savez_compressed(out/'complete-large-bending-capsule-in-true-equal-area-registered-material-coordinates.npz',
       v=v,u=u,time=np.linspace(0.,1.,9),six=np.stack(W),outward=np.stack(N),original_material=np.stack(coords),poles=P,pole_normals=PN,pole_xy=xy,
       density=AREA,margin=mar,width=wid)
    print('TRUE_OVAL_CAPSULE_COMMON_AREA_FORM',json.dumps(dict(choice=[mar,wid],runtime=summary['runtime'],
         first=report[0],last=report[-1],max_area_error=max(z['area_form_absolute_error'] for z in report),independent_jet_errors=errs)),flush=True)
if __name__=='__main__':main()

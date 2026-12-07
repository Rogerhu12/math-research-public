"""Full arclength on every longitude, smooth two-pole registration, and optional periodic angle redistribution."""
import json,time
from pathlib import Path
import numpy as np
from capsule import DIST,R0,S,ELL,data,alpha,curvature,integral_ramp,ramp,dramp
import register as reg
def const(x):return np.stack([x,np.zeros_like(x),np.zeros_like(x),np.zeros_like(x),np.zeros_like(x),np.zeros_like(x)],axis=-1)
def prod(a,b):
    y=a*b[...,0,None]+a[...,0,None]*b;y[...,0]=a[...,0]*b[...,0]
    for k,(i,j) in enumerate(((1,1),(1,2),(2,2))):y[...,3+k]+=a[...,i]*b[...,j]+a[...,j]*b[...,i]
    return y
def unary(a,val,d,dd):
    y=d[...,None]*a;y[...,0]=val
    for k,(i,j) in enumerate(((1,1),(1,2),(2,2))):y[...,3+k]+=dd*a[...,i]*a[...,j]
    return y
def reciprocal(a):
    f=1/a[...,0];return unary(a,f,-f**2,2*f**3)
def sine(a):
    x=a[...,0];return unary(a,np.sin(x),np.cos(x),-np.sin(x))
def cosine(a):
    x=a[...,0];return unary(a,np.cos(x),-np.sin(x),-np.cos(x))
def cutoff(z,m,w):
    x=z[...,0];y=abs(x);t=np.clip((y-m)/w,0.,1.)
    c=np.where(y<=m,y,np.where(y>=m+w,m+w/2,m+w*(t-integral_ramp(t))))
    den=m+w/2
    return unary(z,np.sign(x)*c/den,(1-ramp(t))/den,-np.sign(x)*dramp(t)/(w*den))
def turning(q,params):
    a,L,K,k=params;bound=(L-a*K)/2;qq=np.clip(q,-bound,bound)
    s=np.clip(qq/(1-a*k),-L/2,L/2)
    for _ in range(6):
        c,cp=curvature(s,L,k);s=np.clip(s-(s-a*alpha(s,L,k)-qq)/(1-a*c),-L/2,L/2)
    ar=alpha(s,L,k);c,cp=curvature(s,L,k)
    return ar,c/(1-a*c),cp/(1-a*c)**3
def longitude(q,u,params):
    a,L,K,k=params;one=const(np.ones_like(q[:,0]));A=unary(q,*turning(q[:,0],params))
    f=one-cosine(u)
    return q+a*prod(f,A),DIST/2*one+a*K/2*f
def inverse(t,target,u):
    a,L,K,k=data(t);ur=u[:,0];cu=np.cos(ur);si=np.sin(ur);lc=target[:,0]
    pm=L/2-a*cu*K/2;lc2=np.clip(lc,-pm,pm)
    s=np.clip(lc2/(1-a*cu*k),-L/2,L/2)
    for _ in range(7):
        c,_=curvature(s,L,k)
        s=np.clip(s-(s-a*cu*alpha(s,L,k)-lc2)/(1-a*cu*c),-L/2,L/2)
    at=alpha(s,L,k);q=lc-a*(1-cu)*at
    al,d,dd=turning(q,data(t));den=1+a*(1-cu)*d;lu=a*si*al
    y=target.copy();y[:,0]=q;y[:,1:3]=(target[:,1:3]-lu[:,None]*u[:,1:3])/den[:,None]
    for h,(i,j) in enumerate(((1,1),(1,2),(2,2))):
        z=a*(1-cu)*dd*y[:,i]*y[:,j]+a*si*d*(y[:,i]*u[:,j]+y[:,j]*u[:,i])+a*cu*al*u[:,i]*u[:,j]
        y[:,3+h]=(target[:,3+h]-z-lu*u[:,3+h])/den
    err=np.max(abs(q+a*(1-cu)*al-lc))
    if err>2e-10:raise ArithmeticError(('longitude inverse',err))
    return y
def mapping(t,x,choice):
    power,margin,width,c1,c2=choice
    p=reg.ident(x);q=p[:,:,0]*DIST;q[:,0]-=DIST/2;u=p[:,:,1]*(2*np.pi)
    z=abs(q[:,0])/(DIST/2);cut=np.clip((z-.54)/.37,0.,1.)
    h=unary(q,1-ramp(cut),-dramp(cut)*np.sign(q[:,0])/(.37*DIST/2),
            -60*cut*(1-cut)*(1-2*cut)/(.37*DIST/2)**2)
    u=u+t*prod(h,c1*sine(u)+c2*sine(2*u))
    l0,L0=longitude(q,u,data(0));lc,Lc=longitude(q,u,data(t))
    b=cutoff(prod(l0,reciprocal(L0)),1-margin-width,width)
    # Both targets travel monotonically along a fixed physical longitude and share their geometrical endpoints.
    goal=(1-power)*lc+power*(l0+prod(Lc-L0,b))
    qn=inverse(t,goal,u)/DIST;qn[:,0]+=.5
    return np.stack([qn,u/(2*np.pi)],axis=-1)
def world(body,t,x,choice):
    D=mapping(t,x,choice)
    return reg.forward(body.raw(t,D[:,0]),D)
def score(body,choice,x,times):
    y0=body.raw(0.,x);scale=np.maximum(.12,np.linalg.norm(y0[:,2],axis=1))
    scores=[reg.mscore(world(body,t,x,choice),y0,scale)[1] for t in times]
    return dict(peak=max(s['peak_log'] for s in scores),rms=float(np.sqrt(np.mean([s['RMS_log']**2 for s in scores]))),
             relative=max(s['spectrum'] for s in scores))
def main():
    out=Path('result');out.mkdir(exist_ok=True);tic=time.monotonic()
    p=next(Path('prior').rglob('actual-complete-registered-capsule-and-whole-time-material-layers.npz'))
    body=reg.Body(p)
    coarse=reg.grid(22,34,.74);ts=[0.,.35,.60,.80,1.];records=[]
    for power in (0.,.4,.7,1.):
        for margin,width in ((.012,.09),(.04,.21)):
            for c1,c2 in ((0.,0.),(-.24,0.),(.24,0.),(0.,.12),(0.,-.12),(-.18,.08),(.18,-.08)):
                choice=(power,margin,width,c1,c2);v=score(body,choice,coarse,ts)
                records.append(dict(choice=choice,**v))
    best=sorted(records,key=lambda r:(r['peak'],r['rms']))[:4]
    test=reg.grid(38,62,.31);ts=np.linspace(0.,1.,25)
    for row in best:row['held']=score(body,row['choice'],test,ts)
    b=min(best,key=lambda r:(r['held']['peak'],r['held']['rms']))['choice']
    # Price actual seam sources as well, inverting the angular triangular map and the meridian component in sequence.
    # Direct inverse: longitude q' uses u' and initial q only, then u' is inverted in u at the recovered q.
    from extreme import trace_inputs
    def preimage(t,v,choice):
        u=v[:,1].copy();q=v[:,0].copy();target=v.copy()
        x=np.stack([q,u],1)
        for _ in range(20):
            D=mapping(t,x,choice);res=D[:,0]-target
            if np.max(abs(res))<2e-12:break
            dx=np.linalg.solve(D[:,1:3].transpose(0,2,1),res[:,:,None])[:,:,0]
            x-=dx;x[:,0]=np.clip(x[:,0],0.,1.)
        if np.max(abs(mapping(t,x,choice)[:,0]-target))>1e-8:raise ArithmeticError('full cylinder inverse')
        return x
    Hest=[];WW=[];XX=[];source=[];geom=[];RR=[]
    for t in np.linspace(0,1,49):
        target=trace_inputs(t,.385);x=np.r_[test,preimage(t,target,b),trace_inputs(0.,.73)]
        w0=body.raw(0.,x);sc=np.maximum(.12,np.linalg.norm(w0[:,2],axis=1))
        d=mapping(t,x,b);w=reg.forward(body.raw(t,d[:,0]),d);loss,ms=reg.mscore(w,w0,sc)
        Hest.append(ms);geom.append(reg.geo(w));WW.append(w);XX.append(x);source.append(d)
        rr=world(body,t,x,(0.,.012,.09,0.,0.));RR.append(reg.mscore(rr,w0,sc)[1])
    qs=np.random.default_rng(48336).uniform([.04,.05],[.96,.95],(71,2));eps=1e-5;t=.6521;y=world(body,t,qs,b)
    fd=[]
    for i in range(2):
        xy=np.zeros(2);xy[i]=eps
        a1=world(body,t,qs+xy,b);a2=world(body,t,qs-xy,b)
        for j,slot in ((0,1+i),(1,3+i),(2,4+i)):
            delta=(a1[:,j]-a2[:,j])/(2*eps)-y[:,slot]
            fd.append(float(np.max(np.linalg.norm(delta,axis=1)/np.maximum(1,np.linalg.norm(y[:,slot],axis=1)))))
    summary=dict(runtime=time.monotonic()-tic,coarse=records,refined=best,selected=b,all_49=Hest,id_same_samples=RR,all_49_geometry=geom,
       independent_first_second_trace_errors=fd,scope='Entire large nonlinear smooth diffeomorphism on source cylinder and identity near regular pole charts. Actual physical surface unchanged; metric quality measured on independent points and moving seams.')
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    np.savez_compressed(out/'actual-fully-registered-bent-capsule-with-two-smooth-poles-and-matched-true-longitudes.npz',coefficients=body.c,centers=body.centers,
       origin=body.origin,parameters=np.array(b),held_times=np.linspace(0,1,49),full_material=np.stack(XX),source_jet=np.stack(source),world_six=np.stack(WW))
    print('MATCHED_ACTUAL_BENT_CAPSULE_LONGITUDES',json.dumps(dict(runtime=summary['runtime'],parameters=b,
       original=max(r['spectrum'] for r in RR),new=max(r['spectrum'] for r in Hest),maxabslog=max(r['peak_log'] for r in Hest),
       rms=float(np.sqrt(np.mean([r['RMS_log']**2 for r in Hest]))),geometry=max(max(z[k] for k in ('focal','ordinary','opposite')) for z in geom),FD=fd)),flush=True)
if __name__=='__main__':main()

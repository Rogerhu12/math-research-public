"""Make and price one whole support-function filling of the actual spatial parabolic boundary."""
import json
import sys
import hashlib
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline

PI=np.pi
def normalize(x):return x/np.maximum(1e-20,np.linalg.norm(x,axis=-1,keepdims=True))
def dot(x,y):return np.sum(x*y,axis=-1)
def periodic(x,y):return CubicSpline(np.r_[x,x[0]+2*PI],np.concatenate((y,y[:1]),axis=0),axis=0,bc_type="periodic")
def sphere(phi,v):
    c=np.cos(v);s=np.sin(v);p=np.cos(phi);q=np.sin(phi)
    return np.stack((c*p,c*q,s),axis=-1),np.stack((-s*p,-s*q,c),axis=-1),np.stack((-q,p,0*q),axis=-1)
def smooth(Y,nu,e,f,temperature,rho):
    ar=nu@Y.T;mx=np.max(ar,axis=1,keepdims=True);ww=np.exp((ar-mx)/temperature)
    hsoft=mx[:,0]+temperature*np.log(np.mean(ww,axis=1))
    ww/=np.sum(ww,axis=1,keepdims=True);bar=ww@Y
    diag=rho+hsoft-dot(bar,nu);xx=bar+diag[:,None]*nu
    p=e@Y.T; q=f@Y.T;p-=np.sum(ww*p,axis=1)[:,None];q-=np.sum(ww*q,axis=1)[:,None]
    cov=lambda v:np.sum(ww*v,axis=1)/temperature
    R=np.stack((diag+cov(p*p),cov(p*q),diag+cov(q*q)),axis=1)
    return rho+hsoft,xx,R

def cutoff(t,w):
    x=np.clip(t/w,0,1)
    return 1-x**3*(10-15*x+6*x*x),-30*x*x*(1-x)**2/w,-60*x*(1-x)*(1-2*x)/w**2

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());base=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    fn=next(base.rglob("actual-chiral-parabolic-port-for-the-positive-disk.npz"));pa=np.load(fn)
    X=pa["terminal_six"][:,0];us=pa["u"];raw=-pa["terminal_frame"][:,2]
    xp=periodic(us,X);xus=xp(us,1);T=normalize(xus)
    contact_defect=float(np.max(abs(dot(raw,T))))
    N=normalize(raw-dot(raw,T)[:,None]*T)
    # N(u) in the exact trial is normalized after projection onto the tangent of xp(u).
    # At the data nodes these values and the denominators above prescribe a common numerical trace.
    ph=np.unwrap(np.arctan2(N[:,1],N[:,0]));assert np.min(np.diff(ph))>0
    Y=X-cfg["r0"]*N
    angle=np.arange(len(ph))*2*PI/len(ph)+ph[0];up=periodic(ph,us-ph)(angle)+angle
    xx=xp(up);tt=normalize(xp(up,1)); nr=periodic(us,raw)(up);nn=normalize(nr-dot(tt,nr)[:,None]*tt)
    vv=np.arcsin(nn[:,2]);sb=periodic(angle,vv);nx=periodic(angle,nn)(angle,1)
    xang=periodic(angle,xx)(angle,1);V=np.cross(nn,tt)
    k=dot(nx,tt)/np.linalg.norm(xang,axis=1);m=dot(nx,V)/np.linalg.norm(xang,axis=1);q=m/k
    assert k.min()>0
    slope=np.sqrt(1+(sb(angle,1)/np.cos(vv))**2)
    edge_c=np.sqrt(8*k*(1+q*q)**1.5/(9*cfg["Kprime"]))/slope**1.5
    ne,edge_v,edge_p=sphere(angle,vv)
    # Angularly periodic real C2 trace; retain the interpolation and normalization errors explicitly.
    reparam=float(np.max(np.linalg.norm(ne-nn,axis=1)))
    recfile=next(base.rglob("completed-support-temperatures.json"))
    records=json.loads(recfile.read_text());best=None
    for temp in cfg["temperatures"]:
        HS=[];XS=[]
        for st in range(0,len(angle),128):
            sl=slice(st,st+128);h,ss,R=smooth(Y,ne[sl],edge_v[sl],edge_p[sl],temp,cfg["r0"]);HS.extend(h);XS.extend(ss)
        A=dot(xx,ne)-np.asarray(HS);B=dot(xx-np.asarray(XS),edge_v)
        spl=periodic(angle,np.stack((A,B,edge_c),axis=1))
        seam_x=np.asarray(XS)+A[:,None]*ne+B[:,None]*edge_v+((spl(angle,1)[:,0]-sb(angle,1)*B)/np.cos(vv))[:,None]*edge_p
        seam_error=float(np.max(np.linalg.norm(seam_x-xx,axis=1)))
        # One complete single support function, with analytic derivatives of the convex log-sum and of the parabolic layer.
        phi=ph[0]+(np.arange(cfg["nphi"])+.431)*2*PI/cfg["nphi"]
        b,bp,bpp=sb(phi),sb(phi,1),sb(phi,2);abc=spl(phi);abcp=spl(phi,1);abcpp=spl(phi,2)
        previous=[v for v in records if v["temperature"]==temp]
        if previous:
            for v in previous:
                sc=min(v["radius"]-.284,(2.84-v["D"])/2,v["support"])
                if best is None or sc>best[0]:best=(sc,v.copy(),abc.copy(),abcp.copy(),abcpp.copy(),spl)
            continue
        results={}
        for w in cfg["widths"]:
            for delta in cfg["layers"]:results[(w,delta)]=dict(radius=1e10,D=0.,support=1e10,at=None)
        for t in np.unique(np.r_[np.geomspace(1e-9,.06,31),np.linspace(.001,.995,cfg["nlat"])]):
            y=t*(PI/2-b);v=b+y;cc=np.cos(v);tan=np.tan(v);n,ev,ep=sphere(phi,v)
            h0,world,Rbase=smooth(Y,n,ev,ep,temp,cfg["r0"])
            for (w,delta),res in results.items():
                w0,w1,w2=cutoff(y,w)
                eta=1.5*np.sqrt(delta)*(np.sqrt(y*(y+delta))-delta*np.arcsinh(np.sqrt(y/delta)))
                de=1.5*np.sqrt(y/(1+y/delta));dde=.75/(np.sqrt(y)*(1+y/delta)**1.5)
                A,B,C=abc.T;A1,B1,C1=abcp.T;A2,B2,C2=abcpp.T
                f=A+B*y+C*eta;fy=B+C*de;fyy=C*dde
                fp=A1+B1*y+C1*eta;fpy=B1+C1*de;fpp=A2+B2*y+C2*eta
                g=w0*f;gy=w1*f+w0*fy;gyy=w2*f+2*w1*fy+w0*fyy
                gp=w0*fp-bp*gy;gyp=w1*fp+w0*fpy-bp*gyy
                gpp=w0*fpp-2*bp*(w1*fp+w0*fpy)+bp**2*gyy-bpp*gy
                Xs=world+g[:,None]*n+gy[:,None]*ev+(gp/cc)[:,None]*ep
                aa,bb,dd=Rbase.T
                aa=aa+g+gyy;bb=bb+(gyp+tan*gp)/cc;dd=dd+g+gpp/cc**2-tan*gy
                lo=.5*(aa+dd-np.hypot(aa-dd,2*bb));ii=int(np.argmin(lo))
                if lo[ii]<res["radius"]:res["radius"]=float(lo[ii]);res["at"]=[float(phi[ii]),float(y[ii])]
                res["D"]=max(res["D"],float(2*np.max(np.linalg.norm(Xs,axis=1))))
                res["support"]=min(res["support"],float(np.min(np.sum(n*(Xs-.284*n)*np.array([1.,1.,.01]),axis=1))))
        for (w,delta),res in results.items():
            res.update(width=w,layer=delta,temperature=temp,seam_position_error=seam_error);records.append(res)
            score=min(res["radius"]-.284,(2.84-res["D"])/2,res["support"])
            if best is None or score>best[0]:best=(score,res.copy(),abc.copy(),abcp.copy(),abcpp.copy(),spl)
        (out/"completed-support-temperatures.json").write_text(json.dumps(records))
        print(json.dumps(dict(complete_temperature=temp,chosen=best[1])),flush=True)
    summary=dict(port=hashlib.sha256(fn.read_bytes()).hexdigest(),corrected_tangent_contact_error=contact_defect,
                 azimuth_reparam_error=reparam,diagonal_min=float(np.min(1/(k*(1+q*q)))),trials=records,
                 best=best[1],sampled_reserve=best[0])
    print(json.dumps({k:v for k,v in summary.items() if k!="trials"}),flush=True)
    (out/"whole-smooth-support-cap-and-parabolic-collar-prices.json").write_text(json.dumps(summary,indent=2))
    np.savez_compressed(out/"actual-complete-spherical-support-cap-and-parabolic-boundary.npz",port=summary["port"],
        r0=cfg["r0"],temperature=best[1]["temperature"],width=best[1]["width"],layer=best[1]["layer"],
        angle=angle,boundary_latitude=vv,lifting_coefficients=best[5].c,owners=Y)
if __name__=="__main__":main()

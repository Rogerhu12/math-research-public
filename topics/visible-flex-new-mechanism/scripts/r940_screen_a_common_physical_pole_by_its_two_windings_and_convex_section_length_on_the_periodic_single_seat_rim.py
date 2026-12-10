"""Test both projected winding numbers, support, and common meridian length at the very same possible pole."""
from pathlib import Path
import hashlib,json,sys
import numpy as np
TAU=2*np.pi
def dot(a,b):return np.einsum('ij,ij->i',a,b)
def winding(Y):
    end=np.roll(Y,-1,axis=0);dy=end-Y
    a=np.arctan2(Y[:,0]*end[:,1]-Y[:,1]*end[:,0],dot(Y,end))
    t=np.clip(-dot(Y,dy)/np.maximum(1e-30,dot(dy,dy)),0,1);sep=float(np.min(np.linalg.norm(Y+t[:,None]*dy,axis=1)))
    return int(np.rint(a.sum()/TAU)),sep,float(abs(a).max())
def inside(ex,ey,x,y):
    qx=np.roll(ex,-1);qy=np.roll(ey,-1);dx=qx-ex
    mask=((ex<=x)&(x<qx))|((qx<=x)&(x<ex))
    yy=ey[mask]+(x-ex[mask])*(qy[mask]-ey[mask])/dx[mask]
    return int(np.sign(dx[mask])[yy<y].sum())
def scan(st,cfg):
    rho,p=st['state'][:,:2].T;X,T,V,N=np.split(st['state'][:,4:],4,axis=1)
    n=len(X);r=cfg['r'];rad=cfg['H'];diam=2*rad
    J=float(st['J'])*float(st['period'])/TAU;j=float(st['Jp'])*float(st['period'])/TAU
    W=J/rho[:,None]*(V-p[:,None]*T)-j*N;Y=J*T
    stride=np.arange(0,n,max(1,n//160));inf=1e99;overall=None;prev=None;allrows=[]
    pos=cfg['previous_pole']
    fields=np.c_[W,Y-np.cross(W,X)]
    coarse_freq=np.fft.fftfreq(n)*n
    df=np.fft.ifft(1j*coarse_freq[:,None]*np.fft.fft(fields,axis=0),axis=0).real
    area=np.pi/n*(fields.T@df-df.T@fields)
    e3=np.eye(3)
    def support_price(Q,e,base,H):
        cc=np.vstack([np.cross(Q,e3).T,e3]);PP=np.vstack([np.cross(Q,base.T).T,base])
        S=.5*np.trace(area[:3]@cc)
        return float((H-Q@e)*S+PP[:,0]@area@PP[:,1])
    def evaluate(xy,H,e,base,gamma,normal,ex,ZE,NZ,ow):
        P=base@xy+H*e;dz=H-ZE;dxy=ex-xy
        ball=float(min(np.min(dz-r*(1-NZ)),np.min(dot(N,X-P)-r*(1-NZ))))
        nhsupport=float(np.min(dot(normal,dxy)))
        foot=np.linalg.norm(dxy,axis=1);ch=float(max(foot));Lmin=float(np.max(np.hypot(foot,dz)))
        proj=inside(ex[:,0],ex[:,1],*xy)!=0
        upper=2*(diam-ch)+H+float(ZE.max()-2*ZE.min())
        if proj and gamma==1:
            # Subtract the first nonnegative rim intersection in the direction opposite the furthest planar rim point.
            u=-dxy[int(np.argmax(foot))]/ch
            perp=np.array([-u[1],u[0]])
            line=dxy@perp;to=np.roll(line,-1);mask=((line<0)&(to>=0))|((to<0)&(line>=0))
            tt=-line[mask]/(to[mask]-line[mask]);ss=dxy@u
            hit=ss[mask]+tt*(np.roll(ss,-1)[mask]-ss[mask])
            near=float(min(hit[hit>=0],default=0.));upper-=near
        G=(Y-np.cross(W,X-P))@base
        t=(Y-np.cross(W,X-P))@e
        F=np.c_[ow-1,t]
        wg,sg,ag=winding(G);wf,sf,af=winding(F)
        path=(upper-Lmin if proj and gamma==1 else None)
        model=cfg.get('example_length');model_ok=model is not None and Lmin<=model and (path is None or model<=upper)
        return dict(P=P.tolist(),e=e.tolist(),own_support=support_price(P,e,base,H),model_length_ok=model_ok,G=wg,F=wf,Gsep=sg,Fsep=sf,Gmaxstep=ag,Fmaxstep=af,
                    projected=proj,gauss=gamma,min_hsupport=nhsupport,ball=ball,Lmin=Lmin,Lmax=upper if path is not None else None,
                    path_room=path,pole_room=rad-np.linalg.norm(P),height=H)
    for slope,count in cfg['slopes']:
        for ang in np.arange(count)*TAU/count:
            e=np.array([slope*np.cos(ang),slope*np.sin(ang),1.]);e/=np.linalg.norm(e)
            u=np.cross(e,[0.,1.,0.]);u/=np.linalg.norm(u);base=np.stack([u,np.cross(e,u)],axis=1)
            ex=X@base;ZE=X@e;normal=N@base;NZ=N@e
            ow=W@e;wxy=W@base;gamma=winding(normal)[0]
            if gamma!=1:continue
            low=ZE.min();high=ZE.max();nn=normal[:,1];kp=nn>1e-9;kn=nn< -1e-9
            F0=ow-1;fnext=np.roll(F0,-1);fm=((F0<=0)&(fnext>0))|((fnext<=0)&(F0>0));fi=np.flatnonzero(fm)
            ft=-F0[fm]/(fnext[fm]-F0[fm]);sgn=np.sign(fnext[fm]-F0[fm]);aj=1-ft
            # t_e is affine in the pole coordinates; evaluate at the zero crossings of omega_e-1.
            t0=(Y-np.cross(W,X))@e
            tx=np.cross(W,base[:,0])@e;ty=np.cross(W,base[:,1])@e
            fpack=np.stack([t0,tx,ty],axis=1)
            ff=aj[:,None]*fpack[fi]+ft[:,None]*fpack[(fi+1)%n]
            for H in cfg['heights']:
                if min(H-ZE-r*(1-NZ))<0 or H>=rad:continue
                at0=support_price(np.zeros(3),e,base,H)
                slope_area=np.array([support_price(q,e,base,H)-at0 for q in e3])
                all_ball=float(at0+np.min((X-r*N)@slope_area)-r*np.linalg.norm(slope_area))
                c=ow[:,None]*ex+np.cross(e,Y)@base-(ZE-H)[:,None]*wxy
                constraints=dot(N,X)-NZ*H-r*(1-NZ)
                rr=np.sqrt(rad*rad-H*H)
                if slope==0 and abs(H-pos[2])<1e-9:
                    prev=evaluate(np.asarray(pos)@base,H,e,base,gamma,normal,ex,ZE,NZ,ow)
                group=None;tested=0;nearpass=0;maxg=-999
                for xx in np.linspace(-rr,rr,cfg['slices'])[1:-1]:
                    b=constraints-normal[:,0]*xx;cir=np.sqrt(max(0,rr*rr-xx*xx))
                    if np.any((abs(nn)<=1e-9)&(b<0)):continue
                    lo=max(-cir,np.max(b[kn]/nn[kn],initial=-cir));hi=min(cir,np.min(b[kp]/nn[kp],initial=cir))
                    if lo>=hi:continue
                    g=ow*xx-c[:,0];qg=np.roll(g,-1);gi=np.flatnonzero(((g<0)&(qg>=0))|((qg<0)&(g>=0)))
                    if not len(gi):continue
                    f=-g[gi]/(qg[gi]-g[gi]);jj=(gi+1)%n
                    w=(1-f)*ow[gi]+f*ow[jj];cy=(1-f)*c[gi,1]+f*c[jj,1]
                    s0=np.sign(qg[gi]-g[gi]);keep=abs(w)>1e-13
                    initial=np.sum(s0[w>1e-13])+np.sum(s0[(~keep)&(cy>0)])
                    yy=cy[keep]/w[keep];order=np.argsort(yy);yy=yy[order]
                    change=-s0[keep][order]*np.sign(w[keep][order])
                    deg=np.r_[initial,initial+np.cumsum(change)]
                    a=np.maximum(lo,np.r_[-inf,yy]);b=np.minimum(hi,np.r_[yy,inf])
                    keep=(a+2e-7<b)&(deg>=3)
                    if not keep.any():continue
                    for frac in [.3,.7]:
                        py=a[keep]+frac*(b[keep]-a[keep]);ww=deg[keep].astype(int);aa=a[keep];bb=b[keep]
                        # All retained points are on the same side of each actual angular crossing.
                        fv=np.sum((ff[:,0,None]+xx*ff[:,1,None]+ff[:,2,None]*py[None,:]<0)*sgn[:,None],axis=0)
                        dp=ex[stride,0]-xx;dq=ex[stride,1,None]-py[None,:]
                        dist=np.hypot(dp[:,None],dq);ch=dist.max(axis=0)
                        lower=np.hypot(dist,(H-ZE[stride])[:,None]).max(axis=0)
                        slack=2*(diam-ch)+H+high-2*low-lower
                        mx=dot(normal[stride],ex[stride])-normal[stride,0]*xx
                        hsup=np.min(mx[:,None]-normal[stride,1,None]*py[None,:],axis=0)
                        # Recheck physical rim and both windings at the best candidates, allowing overhangs.
                        keys=slack+3*((fv>=2)|(hsup<0))+2*np.minimum(.01,bb-aa)+.0001*np.minimum(20,ww)
                        for k in np.argsort(keys)[-1:]:
                            maxg=max(maxg,int(ww[k]));tested+=1
                            if slack[k]<-2 and group is not None:continue
                            v=evaluate(np.array([xx,py[k]]),H,e,base,gamma,normal,ex,ZE,NZ,ow)
                            passed=(v['G']>=3 and v['ball']>=0 and (v['F']>=2 or v['min_hsupport']<=0)
                                    and (v['path_room'] is None or v['path_room']>=0) and all_ball>=0 and v['own_support']>=0)
                            v['minimum_known_ball_height_room']=all_ball
                            nearpass+=passed
                            room=v['path_room'] if v['path_room'] is not None else .01
                            key=(passed,passed and v['model_length_ok'],v['F']>=2 or v['min_hsupport']<=0,room,
                                 min(v['Gsep'],v['Fsep']) if v['min_hsupport']>0 else v['Gsep'])
                            if group is None or key>group[0]:group=(key,v)
                            if overall is None or key>overall[0]:overall=(key,v)
                allrows.append(dict(H=H,slope=slope,angle=ang,sampled=tested,passing=nearpass,max_g_seen=maxg,
                                    best=None if group is None else group[1]))
    return dict(groups=allrows,old=prev,best=None if overall is None else overall[1])
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    f=next(Path(sys.argv[3]).rglob(cfg['member']))
    assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sha']
    kfile=out/'true-positive-profile-geometry-and-all-registered-trace-mismatches.json'
    if kfile.is_file():cfg['example_length']=json.loads(kfile.read_text())['selected']['pole_length']
    ans=scan(dict(np.load(f)),cfg)
    ans['example_length']=cfg.get('example_length')
    (out/'one-pole-at-a-time-directions-and-section-distance-tests.json').write_text(json.dumps(ans))
    print(json.dumps(dict(groups=len(ans['groups']),near=sum(x['passing'] for x in ans['groups']),
                 candidates=sum(x['sampled'] for x in ans['groups']),old=ans['old'],best=ans['best'])),flush=True)
if __name__=='__main__':main()

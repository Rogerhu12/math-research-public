"""Exact clamped angular modes from a two-boundary body-force problem on each compact metric."""
from pathlib import Path
import importlib,hashlib,json,sys,time
import numpy as np
from scipy.spatial import ConvexHull,cKDTree
from scipy.spatial.distance import cdist
compact=importlib.import_module('r940_integrate_the_linearized_spatial_frames_of_both_small_radius_hopf_shoulders_and_fit_the_entire_low_receiver_and_interior_hoop_vectors')
base=compact.base
A=.25;Z=-2.5;q=23/20

def harmonic(n,v,T):
    if n==0:
        h=np.stack((1-v/T,v/T),axis=-1)
        hd=np.zeros_like(h);hd[...,0]=-1/T;hd[...,1]=1/T
    else:
        den=np.sinh(n*T)
        h=np.stack((np.sinh(n*(T-v)),np.sinh(n*v)),axis=-1)/den
        hd=n*np.stack((-np.cosh(n*(T-v)),np.cosh(n*v)),axis=-1)/den
    return h,hd

def clamp(L,N,order):
    P=compact.Metric(L)
    pieces=np.unique(np.r_[np.linspace(0,L,N+1),P.knots])
    s=np.array([x for i,x in enumerate(pieces) if i==0 or x-pieces[i-1]>1.e-12])
    ds=np.diff(s);u,w=np.polynomial.legendre.leggauss(order);u=(1+u)/2;w=w/2
    qq=s[:-1,None]+ds[:,None]*u;mp,mps,_=P.eval(qq)
    v=np.r_[0.,np.cumsum(ds*(1/mp@w))];T=v[-1]
    sub=s[:-1,None,None]+(ds[:,None]*u)[:,:,None]*u
    vv=v[:-1,None]+ds[:,None]*u*(1/P.eval(sub)[0]@w)
    p,ps,_=P.eval(s);eta=lambda x:16*(x/L)**2*(1-x/L)**2
    traces=[];betas=[];conditions=[];work=[];end=[]
    for n,yi,di,yo,do in [(1,q,q,A,-A),(3,-q**3/3,-q**3,0.,0.),(2,q*q,2*q*q,0.,0.),(0,0.,0.,Z,0.)]:
        h,d=harmonic(n,v,T);hQ,dQ=harmonic(n,vv,T)
        wh=ds[:,None]*w*mp*eta(qq)
        matrix=np.einsum('ij,ijk,ijl->kl',wh,hQ,hQ)
        linear=np.array([yi,yo]);res=np.array([d[0]@linear-di,do-d[-1]@linear])
        lam=np.linalg.solve(matrix,res);betas.append(lam)
        forceQ=eta(qq)*(hQ@lam)
        J0=np.r_[0.,np.cumsum(ds*((mp*hQ[:,:,1]*forceQ)@w))]
        J1=np.r_[np.cumsum((ds*((mp*hQ[:,:,0]*forceQ)@w))[::-1])[::-1],0.]
        scale=T if n==0 else np.sinh(n*T)/n
        coord=h@linear-scale*(h[:,0]*J0+h[:,1]*J1)
        dv=d@linear-scale*(d[:,0]*J0+d[:,1]*J1)
        force=eta(s)*(h@lam)
        sd=dv/p;ssd=(n*n*coord+p*p*force-ps*dv)/(p*p)
        traces.append(np.stack((coord,sd,ssd),axis=-1))
        betacost=float(lam@res);work.append(betacost)
        conditions.append(float(np.linalg.cond(matrix)))
        end.extend([coord[0]-yi,dv[0]-di,coord[-1]-yo,dv[-1]-do,force[0],force[-1]])
    return s,p,np.array(traces),dict(beta=np.array(betas),clamped_residual=float(np.max(np.abs(end))),
              moment_condition=conditions,weighted_force_energies=work,vwidth=T)

def field(s,p,m,u):
    a,b,c,h=m
    e=np.exp(1j*u)[None,:];f=np.exp(-3j*u)[None,:]
    co=np.cos(2*u)[None,:];si=np.sin(2*u)[None,:]
    def pack(v,z):return np.stack((v.real,v.imag,z),axis=-1)
    W=[]
    for j in [0,1]:
        W.append(pack(a[:,j,None]*e+b[:,j,None]*f,h[:,j,None]+c[:,j,None]*co))
    W.append(pack(1j*(a[:,0,None]*e-3*b[:,0,None]*f),-2*c[:,0,None]*si))
    W.append(pack(a[:,2,None]*e+b[:,2,None]*f,h[:,2,None]+c[:,2,None]*co))
    W.append(pack(1j*(a[:,1,None]*e-3*b[:,1,None]*f),-2*c[:,1,None]*si))
    W.append(pack(-a[:,0,None]*e-9*b[:,0,None]*f,-4*c[:,0,None]*co))
    W=np.stack(W);x,vs,vt,ss,st,tt=W
    cross=np.cross(vs,vt);area=np.linalg.norm(cross,axis=-1);N=cross/np.maximum(area[:,:,None],1.e-20)
    g=np.stack((vs,vt),axis=2);g=g@g.swapaxes(2,3)
    B=np.zeros_like(g)
    B[:,:,0,0]=np.sum(ss*N,axis=-1)
    B[:,:,0,1]=B[:,:,1,0]=np.sum(st*N,axis=-1)
    B[:,:,1,1]=np.sum(tt*N,axis=-1)
    eigen,frame=np.linalg.eigh(g)
    inv=(frame*(1/np.sqrt(np.maximum(eigen,1.e-24)))[:,:,None,:])@frame.swapaxes(2,3)
    k=np.linalg.eigvalsh(inv@B@inv)
    gn=g.copy();gn[:,:,0,1]/=p[:,None];gn[:,:,1,0]/=p[:,None];gn[:,:,1,1]/=p[:,None]**2
    ge=np.linalg.eigvalsh(gn)
    return dict(W=W,G=g,II=B,N=N,curvatures=k,area=area,relative_G_eigenvalues=ge)

def cloud(s,u,fields,L):
    xx=[fields['W'][0].reshape(-1,3)];nn=[fields['N'].reshape(-1,3)]
    radii=[np.repeat(s,len(u))];ang=[np.tile(u,len(s))]
    for pp in np.linspace(0.,q,23):
        x,t0,t1=base.circle_native(u,pp);xx.append(x);nn.append(np.cross(t0,t1))
        radii.append(np.full(len(u),pp+pp**3/3-q-q**3/3));ang.append(u)
    for rr in np.linspace(0,A,7):
        xx.append(np.stack((rr*np.cos(u),rr*np.sin(u),Z*np.ones(len(u))),axis=-1))
        nn.append(np.tile([0,0,-1.],(len(u),1)));radii.append(np.full(len(u),L+A-rr));ang.append(u)
    return np.concatenate(xx),np.concatenate(nn),np.concatenate(radii),np.concatenate(ang)

def geometry(s,p,u,m,fields,L,r):
    x,n,arc,ang=cloud(s,u,fields,L);tree=cKDTree(x)
    # Use two trees to keep the full pair read below quadratic memory in each chunk.
    focal=float(np.max(abs(fields['curvatures'])))
    area=2*np.pi*base.trap(s)@np.mean(fields['area'],axis=1)+np.pi*(q*q+q**4+q**6/3+A*A)
    hull=ConvexHull(x);vert=x[hull.vertices]
    diameter=0.;pair=None
    for start in range(0,len(vert),128):
        ds=cdist(vert[start:start+128],vert)
        idx=np.unravel_index(np.argmax(ds),ds.shape)
        if ds[idx]>diameter:
            diameter=ds[idx];pair=[int(hull.vertices[start+idx[0]]),int(hull.vertices[idx[1]])]
    balls=[]
    for sign in [-1,1]:
        d,j=tree.query(x+sign*r*n);i=int(np.argmin(d))
        balls.append(dict(sign=sign,gap=float(d[i]-r),pair=[i,int(j[i])]))
    d,j=cKDTree(x-r*n).query(x+r*n);i=int(np.argmin(d))
    balls.append(dict(sign=0,gap=float(d[i]-2*r),pair=[i,int(j[i])]))
    # A strict lower hit uses only the radial label distance |ds|. Bounds against
    # m*angle in the separable metric are extra diagnostics. The uniform sampled
    # minimum of P is used only as descriptive information.
    G=384;lo=-q-q**3/3;high=L+A;grid=np.linspace(lo,high,G+1);dc=grid[1]-grid[0];mid=(grid[:-1]+grid[1:])/2
    mm=compact.Metric(L);P=mm.eval(np.clip(mid,0,L))[0]
    inv=mid<0;p0=np.zeros(np.sum(inv));p1=np.full_like(p0,q)
    for _ in range(52):
        pc=(p0+p1)/2;is_lower=pc+pc**3/3<=mid[inv]-lo
        p0=np.where(is_lower,pc,p0);p1=np.where(is_lower,p1,pc)
    P[inv]=p0*(1+p0*p0);P[mid>L]=L+A-mid[mid>L]
    lip=max(float((1+3*q*q)/(1+q*q)),max(np.max(abs(5*np.diff(co)/(mm.knots[i+1]-mm.knots[i]))) for i,co in enumerate(mm.coeff)))
    pcell=np.maximum(0.,P-lip*dc/2-1.e-11);range_min=np.full((G,G),0.)
    for i in range(G):range_min[i,i:]=np.minimum.accumulate(pcell[i:])
    worst=[0.,None];large=[np.inf,None];corridor=[0.,None]
    for i in range(0,len(x),128):
        ids=tree.query_ball_point(x[i:i+128],2*r)
        for k,neighbors in enumerate(ids):
            I=i+k;jj=np.asarray(neighbors,dtype=int)
            delta=np.abs(arc[jj]-arc[I]);d0=np.linalg.norm(x[jj]-x[I],axis=1)
            violation=2*r*np.sin(np.minimum(delta,np.pi*r)/(2*r))-d0
            loc=int(np.argmax(violation))
            if violation[loc]>worst[0]:worst=[float(violation[loc]),[I,int(jj[loc]),float(delta[loc]),float(d0[loc])]]
            ell=2*r*np.arcsin(np.minimum(1,d0/(2*r)));middle=(arc[jj]+arc[I])/2
            ib=np.clip(np.floor((middle-ell/2-lo)/dc).astype(int),0,G-1)
            jb=np.clip(np.floor((middle+ell/2-lo)/dc).astype(int),0,G-1)
            minp=np.where((middle-ell/2<=lo)|(middle+ell/2>=high),0.,range_min[ib,jb])
            dif=np.abs(ang[jj]-ang[I]);dif=np.minimum(dif,2*np.pi-dif)
            miss=np.hypot(delta,minp*dif)-ell;idx=int(np.argmax(miss))
            if miss[idx]>corridor[0]:corridor=[float(miss[idx]),[I,int(jj[idx]),float(d0[idx]),float(delta[idx]),float(dif[idx]),float(minp[idx]),float(ell[idx])]]
            mask=delta>np.pi*r
            if np.any(mask):
                cand=np.where(mask,d0,np.inf);loc=int(np.argmin(cand))
                if cand[loc]<large[0]:large=[float(cand[loc]),[I,int(jj[loc]),float(delta[loc])]]
    ws=fields['W'];la=base.trap(s)@np.linalg.norm(ws[1],axis=-1)
    return dict(actual_total_area=float(area),actual_diameter_lower=float(diameter),diameter_pair=pair,
                radii_and_hard_pose_finite_balls=balls,min_radial_short_pair=large,max_radial_short_chord_deficit=worst,angular_corridor_deficit=corridor,
                measured_meridian_length_range=[float(la.min()),float(la.max())],
                two_mirror_meridian_lengths=[float(la[0]),float(la[len(u)//4])],
                gram_peak=float(np.max(abs(fields['relative_G_eigenvalues']-1))),area_density_min=float(fields['area'].min()),
                curvature_peak=focal)

def main(out,cfg):
    cfg=json.loads(Path(cfg).read_bytes());out.mkdir(exist_ok=True);rows=[];t=time.perf_counter()
    for label,L in [('62',6.2),('645',6.45)]:
        start=time.perf_counter();layouts=[]
        for N,na,order in cfg['layouts']:
            s,p,m,z=clamp(L,N,order);u=2*np.pi*np.arange(na)/na
            fields=field(s,p,m,u);g=geometry(s,p,u,m,fields,L,.49);beta=z.pop('beta')
            # Exact six-jet of each planted open piece in the same true s gauge.
            w0=1+q*q;start_m=np.array([[q,1/w0,-2*q/w0**3],[-q**3/3,-q*q/w0,-2*q/w0**3],
                       [q*q,2*q/w0,2*(1-q*q)/w0**3],[0.,0.,0.]])
            end_m=np.array([[A,-1.,0.],[0.,0.,0.],[0.,0.,0.],[Z,0.,0.]])
            actual=np.stack((start_m,end_m),axis=1)
            expected=field(np.array([0.,L]),np.array([q*w0,A]),actual,u)['W']
            err=fields['W'][:,[0,-1]]-expected
            z['all_six_trace_errors']=np.max(np.linalg.norm(err,axis=-1),axis=-1).tolist()
            filename=out/('compact'+label+'-exactly-clamped-force-world-'+str(N)+'.npz')
            np.savez_compressed(filename,**fields,arclength=s,angle=u,radius=p,force_modes=beta,modes_full_two_jet=m)
            a=dict(radial=N,angles=na,quad=order,clamp=z,geometry=g,member=filename.name,bytes=filename.stat().st_size,
                   sha256=hashlib.sha256(filename.read_bytes()).hexdigest())
            layouts.append(a);print('CLAMPED_TRUE_FORCE_WORLD',label,json.dumps(a),flush=True)
        rows.append(dict(metric=label,layouts=layouts,seconds=time.perf_counter()-start))
        (out/'summary.json').write_text(json.dumps(dict(rows=rows,elapsed=time.perf_counter()-t),indent=2)+'\n')
if __name__=='__main__':main(Path(sys.argv[3]),sys.argv[1])

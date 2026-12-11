"""Select one connected path of physical root-corrected spheres, including vertical moves in the two-parameter family."""
import json,sys,heapq
from pathlib import Path
import numpy as np
from numba import njit
import r940_fit_a_continuous_spherical_bridge_by_scaling_each_physical_shape_change_against_in_between_focal_contacts as last
pair,prior,actual,prev,joint=last.pair,last.prior,last.actual,last.prev,last.joint

@njit
def moments(B,D,V,wt,a,z,whole):
    P=der=A=M=0.;low=1e9
    for i in range(B.shape[1]):
        u=B[0,i]+a*D[0,i]+z*V[0,i];g=B[1,i]+a*D[1,i]+z*V[1,i];h=B[2,i]+a*D[2,i]+z*V[2,i]
        f=B[3,i]+a*D[3,i]+z*V[3,i];b=B[4,i]+a*D[4,i]+z*V[4,i];c=B[5,i]+a*D[5,i]+z*V[5,i]
        low=min(low,u)
        if u<=.07:return np.nan,np.nan,0.,0.,low
        v=u*u+g*g+h*h;w=np.sqrt(v);dt=f*c-b*b
        if dt>0:
            phi=wt[i]*u*dt/(w*v);P+=phi
            dd=V[3,i]*c+f*V[5,i]-2*b*V[4,i]
            der+=wt[i]*(V[0,i]*dt+u*dd)/(v*w)-3*phi*(u*V[0,i]+g*V[1,i]+h*V[2,i])/v
        if whole:A+=wt[i]*w/u**3;M+=wt[i]*(u*u*(f+c)+c*g*g-2*b*g*h+f*h*h)/(2*u*u*v)
    return P,der,A,M,low

@njit
def focal(B,D,V,a,z,s,d):
    kp=0.;kn=0.;mw=0.
    for i in range(B.shape[1]):
        u=B[0,i]+a*D[0,i]+z*V[0,i];x=(B[1,i]+a*D[1,i]+z*V[1,i])/u;y=(B[2,i]+a*D[2,i]+z*V[2,i])/u
        f=B[3,i]+a*D[3,i]+z*V[3,i];b=B[4,i]+a*D[4,i]+z*V[4,i];c=B[5,i]+a*D[5,i]+z*V[5,i]
        v=1+x*x+y*y;tr=(f+c-(f*x*x+2*b*x*y+c*y*y)/v)/np.sqrt(v);dd=np.sqrt(max(0.,tr**2-4*(f*c-b*b)/v**2))
        kp=max(kp,(tr+dd)/2);kn=max(kn,(dd-tr)/2);mw=max(mw,u*np.sqrt(v))
    return s/max(1e-12,kp)+d,s/max(1e-12,kn)-d,s/mw+d

class Surface:
    def __init__(self,axes,level,geometry,base,old,dc,v,target,ref,delta):
        self.Qdir,self.w=joint.quad(level);self.Q=last.RawGeometry(axes,self.Qdir).B
        self.G=last.RawGeometry(axes,joint.sphere(geometry)[0]).B;self.Qv=self.Q@v;self.Gv=self.G@v
        # Form each true direction field only once for each retained knot.
        self.bq=np.array([self.Q@c for c in base]);self.bg=np.array([self.G@c for c in base])
        self.hq=np.array([self.Q@c for c in old]);self.hg=np.array([self.G@c for c in old]);self.dq=self.Q@dc;self.dg=self.G@dc
        del self.Q,self.G;self.target=target;self.ref=ref;self.delta=delta
    def data(self,t):
        B=last.mix(t,self.bq);G=last.mix(t,self.bg)
        return B,last.mix(t,self.hq)+last.late(t)*self.dq-B,G,last.mix(t,self.hg)+last.late(t)*self.dg-G
    def eval(self,F,a,b0):
        B,D,G,H=F;b=b0
        for _ in range(28):
            p,der,_,_,_=moments(B,D,self.Qv,self.w,a,b,False)
            if not np.isfinite(p) or der>-.025:return None
            if abs(p-self.target)<2e-11:break
            b-=np.clip((p-self.target)/der,-.022,.022)
        else:return None
        p,der,A,M,low=moments(B,D,self.Qv,self.w,a,b,True);E=M*M-4*np.pi*A
        if E<=0 or low<.08:return None
        s=np.sqrt(self.ref[1]/E);d=self.delta+(self.ref[0]-s*M)/(4*np.pi)
        rad=focal(G,H,self.Gv,a,b,s,d)
        return np.array([*rad,b,der,s,d,p-self.target])

def connect(rad,roots,D0):
    shape=rad.shape;nt=(shape[0]-1)//2;na=(shape[1]-1)//2
    point=lambda i,j:i*(na+1)+j
    def edges(v):
        i,j=divmod(v,na+1)
        for dx,dy in ((0,-1),(0,1),(1,-1),(1,0),(1,1),(-1,-1),(-1,0),(-1,1)):
            k=i+dx;l=j+dy
            if not(0<=k<=nt and 0<=l<=na):continue
            quality=min(rad[2*i,2*j],rad[i+k,j+l],rad[2*k,2*l])
            if not np.isfinite(quality):continue
            # Track a continuous physical donor root along the edge; forbid a disconnected Newton jump.
            if abs(roots[i+k,j+l]-(roots[2*i,2*j]+roots[2*k,2*l])/2)>.015:continue
            yield point(k,l),quality,np.hypot(dx/nt,dy/(5*na))*(1+.04*(1-(l+j)/(2*na)))
    st=point(0,na);end=point(nt,na);N=(nt+1)*(na+1);w=np.full(N,-np.inf);w[st]=rad[0,-1];heap=[(-w[st],st)]
    while heap:
        val,i=heapq.heappop(heap);val=-val
        if val<w[i]-1e-13:continue
        if i==end:break
        for j,cap,cost in edges(i):
            nw=min(val,cap)
            if nw>w[j]+1e-13:w[j]=nw;heapq.heappush(heap,(-nw,j))
    threshold=min(.1*D0+.010,w[end]-1e-8);assert threshold>0
    dist=np.full(N,np.inf);dist[st]=0.;parent=np.full(N,-1,int);heap=[(0.,st)]
    while heap:
        val,i=heapq.heappop(heap)
        if val>dist[i]+1e-13:continue
        if i==end:break
        for j,cap,cost in edges(i):
            if cap<threshold:continue
            x=val+cost
            if x<dist[j]-1e-13:dist[j]=x;parent[j]=i;heapq.heappush(heap,(x,j))
    route=[]
    while end!=st:
        assert parent[end]>=0;route.append(divmod(end,na+1));end=parent[end]
    route.append((0,na));route=np.array(route[::-1])/np.array([nt,na]);return route,w[point(nt,na)],threshold

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    get=lambda z:np.load(next(root.rglob(z)))
    path=get('actual-time-dependent-physical-coefficient-bridge.npz');v=path['donor'];target=float(path['target']);ref=path['reference'];delta=float(path['delta'])
    base=path['base'];old=path['old'];dc=path['end_correction'];axes=get('analytic-reciprocal-sphere-6-0.npz')['axes']
    end=get('new-terminal-physical-sphere-and-registered-clock.npz');h=get('complete-sampled-physical-bridge-and-new-material-layers.npz')
    par=get('changed-complete-registered-three-integral-movie.npz');cur=get('complete-three-integral-contact-corrected-spherical-motion.npz');bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    oldval=get('complete-new-physical-curvature-stations-and-metric-validation.npz')['rows']
    m=joint.Model(6);m.centers=list(np.split(axes,np.cumsum([2*j+1 for j in range(6)])))
    app=Surface(axes,cfg['quadrature'],cfg['geometry'],base,old,dc,v,target,ref,delta)
    nt=cfg['time_cells'];na=cfg['amplitude_cells'];grid=np.full((2*nt+1,2*na+1,8),np.nan)
    lastb=0.
    for i,t in enumerate(np.linspace(0,1,2*nt+1)):
        F=app.data(t);b=lastb
        for j,a in enumerate(np.linspace(0,1,2*na+1)):
            q=app.eval(F,a,b)
            if q is None:continue
            grid[i,j]=q;b=q[3]
            if j==0:lastb=b
    D0=8.245090603834353;path0,bottleneck,threshold=connect(np.min(grid[:,:,:3],axis=2),grid[:,:,3],D0)
    print('ACTUAL CORRECTED SPHERES AND CONNECTED CURVATURE GRAPH',grid.shape,len(path0),bottleneck,threshold,'failed roots',int(np.sum(~np.isfinite(grid[:,:,0]))),'baseline and far path minima',np.nanmin(grid[:,0,:3],axis=0),np.nanmin(grid[:,-1,:3],axis=0),flush=True)
    np.savez_compressed(out/'actual-spherical-root-and-signed-curvature-graph.npz',table=grid,path=path0,bottleneck=bottleneck,threshold=threshold)
    del app
    # Evaluate the previous most costly stations in the fine rule to identify which physical guard failed.
    app=Surface(axes,cfg['fine'],cfg['fine_geometry'],base,old,dc,v,target,ref,delta);diagnostic=[]
    for it in np.unique(np.argmin(oldval[:,4:7],axis=0)):
        t,a=oldval[it,:2];y=app.eval(app.data(t),a,0.);diagnostic.append([t,a,*oldval[it,4:7],*y[:3],y[3],y[4]])
    # The path is traversed at constant positive piecewise speed in its own time; vertical and backward moves are permitted.
    dt=np.linalg.norm(np.diff(path0,axis=0)*[1.,.2],axis=1);tt=np.r_[0.,np.cumsum(dt)];tt/=tt[-1]
    es=[];bad=[];chosen=[];lastb=0.;segs=cfg['subedges']
    for i,(start,finish) in enumerate(zip(path0,path0[1:])):
        for k in range(segs+int(i==len(path0)-2)):
            mu=k/segs;t,a=(1-mu)*start+mu*finish;z=app.eval(app.data(t),a,lastb)
            assert z is not None,(t,a,lastb)
            lastb=z[3];s=(1-mu)*tt[i]+mu*tt[i+1];es.append([s,t,a,*z])
    eig=[];evs=np.array(es);ang,w=joint.quad(cfg['fine']);tab=m.tab(ang);n=joint.sphere(cfg['metric'])[0];C0=h['centers']
    inds=np.unique(np.r_[np.linspace(0,len(es)-1,cfg['metric_times']).astype(int),np.argmin(evs[:,3:6],axis=0)])
    def raw(t,a):return (1-a)*last.mix(t,base)+a*(last.mix(t,old)+last.late(t)*dc)
    c0=raw(0.,1.)+evs[0,6]*v;sec0=prev.Section(m,c0,delta,tab,w,v,ref);g0,x0,_=sec0.metric(n);L=np.linalg.inv(np.linalg.cholesky(g0))
    for ii in inds:
        ss,t,a,_,_,_,b,der,scale,d,pe=es[ii];sc=prev.Section(m,raw(t,a)+b*v,delta,tab,w,v,ref)
        assert abs(sc.s-scale)<2e-8 and abs(sc.d-d)<2e-8
        pp,jj=pair.maps(par,cur,bal,n,t);j=min(31,int(t*32));x=t*32-j
        pp,jj=joint.fixed_layers(pp,jj,C0,h[f'layer_{j}'],1-x);pp,jj=joint.fixed_layers(pp,jj,C0,h[f'layer_{j+1}'],x);pp,jj=joint.fixed_layers(pp,jj,end['centers'],end['steps'],last.late(t))
        H,Y,_=sc.metric(pp);B=joint.gram(joint.local_frame(pp),jj)@L.transpose(0,2,1);e=np.linalg.eigvalsh(joint.gram(B,H@B));eig.append([ss,t,a,e.min(),e.max()])
    marks,mag=actual.measures(x0,Y,240);D0=sec0.s*actual.diameter(m,sec0.c,ang)[0]+2*sec0.d;D1=sc.s*actual.diameter(m,sc.c,ang)[0]+2*sc.d
    eig=np.array(eig);print('INDEPENDENT PHYSICAL CONNECTED SPHERE PATH',json.dumps(dict(D0=D0,Dend=D1,required=.1*D0,signs=mag.tolist(),macro=.3*D0,real_times=len(es),metric_times=len(eig),radii=evs[:,3:6].min(0).tolist(),min_time=evs[np.argmin(evs[:,3:6].min(1)),:3].tolist(),spectrum=[eig[:,3].min(),eig[:,4].max()],prior_worst=np.asarray(diagnostic).tolist())),flush=True)
    np.savez_compressed(out/'whole-sphere-motion-along-the-geometrically-connected-physical-level-set.npz',records=evs,metric=eig,weights=marks,material=n,physical_time=tt,route=path0,diagnostic=diagnostic)
if __name__=='__main__':main()

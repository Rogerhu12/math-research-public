"""New signed Darboux collars. Physical normals and both fundamental forms are reconstructed from XYZ."""
from pathlib import Path
import sys,json,numpy as np
from scipy.spatial import cKDTree,distance
import physical
R=.43;A=.35;H=-2.;OUT=Path('out')
def dn(x,n=1):
    u=x.shape[-2];k=np.fft.fftfreq(u,1/u)
    return np.fft.ifft((1j*k[:,None])**n*np.fft.fft(x,axis=-2),axis=-2).real
def dot(a,b):return np.einsum('...i,...i->...',a,b)
def norm(a):return np.linalg.norm(a,axis=-1)
def unit(a):return a/np.maximum(1.e-15,norm(a))[:,None]
def nm(t,u,n0,m0,par):
    peak,skew,bias,scale=par
    z=np.clip(t/scale,0,1);g=z**3*(10-15*z+6*z*z)
    # The originally positive second-form branch is used literally at t=0.
    # New meridian curvature changes sign around the rim and is independent of the signed mixed turn.
    n=(1-g)*n0+g*(peak*np.cos(2*u)+.10*np.cos(4*u)-.10)
    m=(1-g)*m0+g*(skew*np.sin(2*u)+bias)
    return n,m
def march(data,par,nu,nrad,sub):
    stride=len(data['u'])//nu;u=data['u'][::stride];rw=data['six'][-1,::stride]
    N=data['normal'][-1,::stride];S=data['shape'][-1,::stride]
    n0=S[:,0,0];m0=S[:,0,1]
    F=np.stack((rw[:,0],rw[:,1],rw[:,2]/float(data['P'][-1]),N),axis=1)
    def rhs(t,F):
        n,m=nm(t,u,n0,m0,par);n=n[:,None];m=m[:,None]
        _,T,B,N=F.transpose(1,0,2)
        return np.stack((T,n*N,m*N,-n*T-m*B),axis=1)
    step=1.20/(nrad*sub);Y=[];Nphys=[];K=[];frame=[];merr=[]
    for j in range(nrad*sub+1):
        t=j*step
        if j%sub==0:
            x,T,B,N=F.transpose(1,0,2);xu=dn(x);num=unit(np.cross(T,xu));nu0,_=nm(t,u,n0,m0,par)
            W=np.stack((x,T,xu,nu0[:,None]*N,dn(T),dn(x,2)),axis=1)
            g11=dot(T,T);g12=dot(T,xu);g22=dot(xu,xu);det=norm(np.cross(T,xu))**2
            b0=dot(W[:,3],num);b1=dot(W[:,4],num);b2=dot(W[:,5],num)
            tr=(b0*g22+b2*g11-2*g12*b1)/det;dk=(b0*b2-b1**2)/det
            diff=np.sqrt(np.maximum(0,tr*tr-4*dk));K.append(np.stack(((tr-diff)/2,(tr+diff)/2),axis=1))
            Y.append(W);Nphys.append(num);frame.append(F.copy());merr.append(norm(N-num))
        if j==nrad*sub:break
        a=rhs(t,F);b=rhs(t+step/2,F+step*a/2);c=rhs(t+step/2,F+step*b/2);d=rhs(t+step,F+step*c)
        F=F+step*(a+2*b+2*c+d)/6
    return u,np.linspace(0,1.20,nrad+1),np.array(Y),np.array(Nphys),np.array(K),np.array(frame),np.array(merr)
def hard_points(data,u,step):
    su=len(data['u'])//len(u);X=data['six'][::step,::su,0];N=data['normal'][::step,::su]
    rr=np.linspace(0,A,5)[:,None];q=np.stack((rr*np.cos(u),rr*np.sin(u),H+rr*0+u[None,:]*0),axis=-1)
    q=q.reshape(-1,3);qn=q*0;qn[:,2]=-1
    return np.vstack((X.reshape(-1,3),q)),np.vstack((N.reshape(-1,3),qn)),q
def chord(data,u,v,W,q):
    n=len(u);m=len(data['u']);rim=data['six'][-1,:,0];dmax=np.zeros((n,len(q)))
    for j in range(0,m//8+1,4):
        t=2*np.pi*j/m;Y=np.roll(rim,-j,axis=0)[::m//n].copy()
        re=np.cos(t)*Y[:,0]+np.sin(t)*Y[:,1];im=-np.sin(t)*Y[:,0]+np.cos(t)*Y[:,1];Y[:,0]=re;Y[:,1]=im
        dmax=np.maximum(dmax,distance.cdist(Y,q))
    worst=[]
    for s,Y in zip(v,W[:,:,0]):
        target=2*R*np.sin(np.minimum(np.pi/2,np.maximum(0,.999998*dmax-s)/(2*R)))
        error=target-distance.cdist(Y,q)
        i,j=np.unravel_index(np.argmax(error),error.shape)
        worst.append([float(error[i,j]),int(i),int(j),float(dmax[i,j])])
    return np.array(worst)
def check_prefix(X,N,K,f,hx,hn,LEN,cloudstep):
    # Positive ordinary and opposite numbers are penetrations in distance units.
    xf=X[:LEN+1:cloudstep,:,0].reshape(-1,3);nf=N[:LEN+1:cloudstep].reshape(-1,3)
    x=np.vstack((xf,hx));n=np.vstack((nf,hn))
    plus=x+R*n;minus=x-R*n;balls=[]
    for A,B,d in ((plus,x,R),(minus,x,R),(plus,minus,2*R)):
        dist,idx=cKDTree(B).query(A);j=int(np.argmin(dist));balls.append([float(d-dist[j]),j,int(idx[j])])
    # Only check pairs involving a new point; previously priced hard/hard pairs stay in the hard bill.
    dlim=-np.inf;pair=None
    for j in range(0,len(xf),96):
        d=distance.cdist(minus[j:min(j+96,len(xf))],minus,'sqeuclidean')
        i,k=np.unravel_index(np.argmax(d),d.shape)
        if d[i,k]>dlim:dlim=d[i,k];pair=[j+int(i),int(k)]
    return dict(focal=float(np.max(np.abs(K[:LEN+1]))),balls=balls,D=float(np.sqrt(dlim)+2*R),Dpair=pair,
        dynamic_chord=float(np.max(f[:LEN+1,0])))
def main():
    OUT.mkdir(exist_ok=True);cfg=json.loads(Path('input.json').read_text());phase=int(sys.argv[1]);par=cfg['variants'][phase]
    D=np.load(next(Path('retained').rglob('actual-positive-exit-complete-disk.npz')))
    for mode,nu,steps,sub,skip in [('work',64,24,8,8),('held',128,48,12,8)]:
        u,v,W,N,K,frm,nd= march(D,par,nu,steps,sub)
        x,n,q=hard_points(D,u,skip);cd=chord(D,u,v,W,q)
        s0=D['six'][-1,::len(D['u'])//nu];err=float(np.abs(W[0]-s0).max())
        rows=[]
        times=[.10,.20,.30,.40,.50,.60,.80,1.00,1.20]
        for L in times:
            i=int(np.argmin(abs(v-L)));ans=check_prefix(W,N,K,cd,x,n,i,2 if mode=='held' else 1)
            ans.update(v=float(v[i]),max_frame_normal_change=float(nd[:i+1].max()));rows.append(ans)
        print('SIGNED_PREFIX',mode,phase,err,json.dumps(rows),flush=True)
        (OUT/f'{mode}-{phase}-prefix-table.json').write_text(json.dumps(dict(par=par,edge_error=err,rows=rows),indent=1))
        np.savez_compressed(OUT/f'{mode}-{phase}-complete-signed-darboux-collar.npz',u=u,v=v,six=W,outward_normal=N,
                principal=K,frame=frm,dynamic_price=cd,angle_between_parameter_normals=nd,parameter_controls=par)
if __name__=='__main__':main()

"""Search actual finite amplitudes of the high-excess annulus at the frozen reference metric."""
import hashlib
import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.spatial import ConvexHull, cKDTree
from scipy.spatial.distance import cdist
from scipy.special import expit
from r940_build_and_enclose_a_new_high_excess_outward_lid_with_a_short_high_q_two_mode_core import Profile


def smoothstep(q):
    q = np.clip(q,0,1)
    out = np.zeros_like(q)
    out[q==1] = 1
    use = (q>0)&(q<1)
    out[use] = expit(-1/q[use]+1/(1-q[use]))
    return out


class FrozenProfile:
    def __init__(self, path, parameter_path):
        if hashlib.sha256(path.read_bytes()).hexdigest() != 'ae311a18009a3a78704bcd538dac5468cb660cd44cb9de52aec7897f953b9bc9':
            raise ValueError('This work starts at the saved high-excess full profile')
        raw = Path(parameter_path).read_bytes()
        if hashlib.sha256(raw).hexdigest() != '55faac162067cdad5dfc5dbf8414d1ba3c9b2465f2e44ac9f6e66b1656c6c8ad':
            raise ValueError('The actual radial parameter definition changed')
        data = np.load(path)
        self.r,self.z = data['r'],data['z']
        self.true = Profile(json.loads(raw))
        self.den = 1.0-.02+float(self.z[0])
        self.q = (1-self.r+self.z)/self.den
        self.total_length = 2.7086299348
        self.cache = {}
        self.nodes,self.weights = np.polynomial.legendre.leggauss(12)
        self.nodes=(self.nodes+1)/2;self.weights=self.weights/2

    def data(self,rad):
        rr,ii=np.unique(np.asarray(rad),return_inverse=True)
        for rv in rr:
            rv=float(rv)
            if rv in self.cache:continue
            at=min(np.searchsorted(self.r,rv,side='right')-1,len(self.r)-1)
            lower=self.r[at]
            n,dn=self.true.at(rv)
            du=-n/math.sqrt(1-n*n)
            ddu=-dn/(1-n*n)**1.5
            piece=0.
            if rv!=lower:
                for node,weight in zip(self.nodes,self.weights):
                    val,_=self.true.at(float(lower+(rv-lower)*node))
                    piece+=weight*(-val/math.sqrt(1-val*val))
            self.cache[rv]=(float(self.z[at]+(rv-lower)*piece),du,ddu)
        out=np.array([self.cache[float(v)] for v in rr])[ii]
        return out.reshape(np.asarray(rad).shape+(3,))

    def h(self,r):return self.data(r)[...,0]
    def dh(self,r):return self.data(r)[...,1]
    def ddh(self,r):return self.data(r)[...,2]

    def bank(self, n, m, phase):
        q = np.linspace(0,1,n)
        q[1:-1] += phase*np.sin(np.arange(1,n-1)*1.618)/(n-1)
        r = np.r_[np.interp(q,self.q[::-1],self.r[::-1]),np.linspace(.0201,.9999,n//2),
                  .02,.022,.026,.418,.4356,.47549,.51,.54694,.58242,.994,.996,.998,1.]
        r = np.unique(np.clip(r,.02,1))
        angles = np.arange(m)[None,:]+phase*np.sin(np.arange(len(r))[:,None]*.871)
        return np.repeat(r,m), (2*np.pi/m*angles).reshape(-1)


def bending(ref,r,t,a,d):
    h,w,w2 = ref.h(r),ref.dh(r),ref.ddh(r)
    ct,st = np.cos(t),np.sin(t)
    x,z = r*ct,r*st
    angle = a*d*h
    c,s = np.cos(angle),np.sin(angle)
    zero = np.zeros_like(c)
    hor = np.stack((c,-s,zero),axis=1)
    up = np.stack((s,c,zero),axis=1)
    ez = np.array([0.,0.,1.])
    stretch = d*(1-a*x)
    pos = np.stack((2*np.sin(angle/2)**2/a+x*c,s/a-x*s,z),axis=1)
    radial = ct[:,None]*hor+(stretch*w)[:,None]*up+st[:,None]*ez
    angular = -z[:,None]*hor+x[:,None]*ez
    rr = (stretch*w2-2*a*d*ct*w)[:,None]*up+(a*d*w*w*stretch)[:,None]*hor
    rt = -st[:,None]*hor+ct[:,None]*ez+(a*d*z*w)[:,None]*up
    tt = -x[:,None]*hor-z[:,None]*ez
    return np.stack((pos,radial,angular,rr,rt,tt),axis=1)


def shell(angles):
    rho,eta = .4,.001
    u = np.linspace(0,1,257)
    theta = np.pi/2*smoothstep(u)
    c,s = np.cos(theta),np.sin(theta)
    b = .0004
    radius = 1+eta/4 + np.r_[0,np.cumsum((c[1:]+c[:-1])/2)*b/256]
    height = -.4-np.r_[0,np.cumsum((s[1:]+s[:-1])/2)*b/256]
    # The fixed shallow convex meridian is rounded before adding the normal ball.
    corner = np.unique(np.r_[np.arange(0,257,8),256])
    rad = radius[corner]+rho*s[corner]
    y = height[corner]+rho*c[corner]
    rs = np.r_[np.linspace(1,1+eta/4,4),rad,rad[-1],rad[::-1],np.linspace(radius[0],0,30)]
    ys = np.r_[np.zeros(4),y,-.81-height[-1],-.81-y[::-1],np.full(30,-.81)]
    nr = np.r_[np.zeros(4),s[corner],1,s[corner][::-1],np.zeros(30)]
    ny = np.r_[np.ones(4),c[corner],0,-c[corner][::-1],-np.ones(30)]
    t = np.arange(angles)*2*np.pi/angles
    def rev(h,v):
        return np.stack(np.broadcast_arrays(h[:,None]*np.cos(t),v[:,None],
                                            h[:,None]*np.sin(t)),axis=2).reshape(-1,3)
    return rev(rs,ys),rev(nr,ny),float(rad[-1]),-.405


def witness(height,a,d,A,anchor_height):
    ang = a*d*height
    B = 2*np.sin(ang/2)**2/a
    y = np.sin(ang)/a
    H = y-anchor_height
    p = np.arange(1,100)/100
    v = 2*(1-p)*(A*A+p*(B*B+H*H)-np.hypot(A*A+p*(H*H-B*B),2*p*B*H))
    return B,y,float(np.sqrt(np.maximum(v,0).max()))


def evaluate(jets,r,w):
    metric_scale = np.stack((np.sqrt(1+w*w),r),axis=1)
    T = jets[:,1:3,:]/metric_scale[:,:,None]
    g = T@T.swapaxes(1,2)
    area_vector = np.cross(T[:,0],T[:,1])
    area = np.linalg.norm(area_vector,axis=1)
    N = area_vector/np.maximum(area[:,None],1e-12)
    # The Cartesian signs r,theta have downward normal on a flat upper disk.
    normalized = jets[:,3:]/np.stack((metric_scale[:,0]**2,
                   metric_scale[:,0]*metric_scale[:,1],r*r),axis=1)[:,:,None]
    ii = np.einsum('nki,ni->nk',normalized,N)
    II = np.stack((ii[:,0],ii[:,1],ii[:,1],ii[:,2]),axis=1).reshape(-1,2,2)
    lam,v = np.linalg.eigh(g)
    damp = np.maximum(lam,1e-12)**-.5
    whitening = (v*damp[:,None,:])@v.swapaxes(1,2)
    curv,cn = np.linalg.eigh(whitening@II@whitening)
    cn = whitening@cn
    return dict(T=T,g=g,lam=lam,v=v,N=N,normalized=normalized,curv=curv,cn=cn,scale=metric_scale,area=area)


def diameter(P):
    h = P[ConvexHull(P).vertices]
    top = max(np.max(cdist(h[i:i+360],h)) for i in range(0,len(h),360))
    s = np.hypot(P[:,0],P[:,2])
    dz = np.maximum(abs(P[:,1]+.4),abs(P[:,1]+.41))
    cross = .4+np.hypot(1.001+s,dz).max()
    return float(max(top,cross,.8+np.hypot(2.002,.01)))


def ball_defect(P,N,fixed,normals,rho):
    X = np.concatenate((P,fixed))
    n = np.concatenate((N,normals))
    tree = cKDTree(X)
    defects = []
    for sign in [-1,1]:
        dist,near = tree.query(X+sign*rho*n,k=1)
        defects.append(float((rho-dist).max()))
    return max(defects)


def make_columns(ref,r,t,nbase,nmode):
    h = ref.h(r);w = ref.dh(r);w2 = ref.ddh(r)
    y = (1-r+h)/ref.den
    yr = (w-1)/ref.den
    yrr = w2/ref.den
    left = float((1-.997+ref.h(.997))/ref.den)
    right = float((1-.021+ref.h(.021))/ref.den)
    knots = np.r_[[left]*3,np.linspace(left,right,nbase+1),[right]*3]
    eye = np.eye(len(knots)-4)
    items = []
    for i in range(3,len(eye)-3):
        ix = np.flatnonzero((y>=knots[i])&(y<knots[i+4]))
        spl = BSpline(knots,eye[i],3)
        val = spl(y[ix])
        first = spl(y[ix],1)*yr[ix]
        second = spl(y[ix],2)*yr[ix]**2+spl(y[ix],1)*yrr[ix]
        for mode in range(nmode+1):
            c,s = np.cos(mode*t[ix]),np.sin(mode*t[ix])
            for axis in (0,1,2):
                if axis==2 and mode==0:continue
                f,ft = (s,mode*c) if axis==2 else (c,-mode*s)
                data = np.stack((val*f,first*f,val*ft,second*f,first*ft,-mode*mode*val*f),axis=1)
                items.append((ix,axis,data))
    return items


def delta(jets,cols,co):
    out = np.zeros_like(jets)
    for k,(ix,axis,values) in enumerate(cols):
        out[ix,:,axis] += co[k]*values
    return out


def calc_values(met,rho):
    return np.column_stack((met['lam'][:,1]-1,1-met['lam'][:,0],
                            rho*met['curv'][:,1],-rho*met['curv'][:,0]))


def selected(values,r,t,keep,imax=85):
    ids=[]
    group = np.minimum(11,(12*r).astype(int))*10+np.minimum(9,(10*(t%(2*np.pi))/(2*np.pi)).astype(int))
    for j in range(4):
        top = np.argpartition(values[:,j],-imax)[-imax:]
        chosen = []
        for g in np.unique(group):
            ix = np.flatnonzero(group==g)
            chosen.append(ix[np.argmax(values[ix,j])])
        ids.append(np.unique(np.r_[top,chosen,np.array(sorted(keep[j]),dtype=int)]))
    return ids


def row_kernels(met,indices,j,rho):
    K = np.zeros((len(indices),6,3))
    T = met['T'][indices]; scale=met['scale'][indices]
    if j<2:
        u=met['v'][indices,:,1-j]
        D=np.einsum('ni,nij->nj',u,T)
        K[:,1:3]=2*(1 if j==0 else -1)*(u/scale)[:,:,None]*D[:,None,:]
        return K
    slot=1 if j==2 else 0
    sign=1 if j==2 else -1
    u=met['cn'][indices,:,slot]
    k=met['curv'][indices,slot]
    N=met['N'][indices];z=met['normalized'][indices]
    mult=np.stack((u[:,0]**2,2*u[:,0]*u[:,1],u[:,1]**2),axis=1)
    h=np.einsum('ni,nij->nj',mult,z)
    tg=np.einsum('nij,nj->ni',T,h)
    v=np.linalg.solve(met['g'][indices],tg[...,None])[...,0]
    d=np.einsum('ni,nij->nj',u,T)
    K[:,1:3]=-(v/scale)[:,:,None]*N[:,None,:]-2*k[:,None,None]*(u/scale)[:,:,None]*d[:,None,:]
    den=np.stack((scale[:,0]**2,scale[:,0]*scale[:,1],scale[:,1]**2),axis=1)
    K[:,3:]=(mult/den)[:,:,None]*N[:,None,:]
    return rho*sign*K

def ball_rows(P,m,fixed,nfix,rho,limit):
    X=np.concatenate((P,fixed));N=np.concatenate((m['N'],nfix))
    tree=cKDTree(X)
    pairs=[]
    for sign in (-1,1):
        d,q=tree.query(X+sign*rho*N,k=1)
        score=(rho*rho-d*d)/(2*rho)
        mask=(score>3e-9)&((np.arange(len(X))<len(P))|(q<len(P)))
        hits=np.flatnonzero(mask)
        if len(hits)>limit:hits=hits[np.argpartition(score[hits],-limit)[-limit:]]
        for i in hits:pairs.append((i,q[i],sign,float(score[i])))
    return X,N,pairs


def scatter(cols,ix,K):
    M=np.zeros((len(ix),len(cols)))
    order=np.argsort(ix);ii=ix[order]
    for col,(idx,axis,b) in enumerate(cols):
        if not len(idx):continue
        loc=np.searchsorted(idx,ii)
        ok=loc<len(idx)
        ok[ok]=idx[loc[ok]]==ii[ok]
        if np.any(ok):
            dst=order[ok]
            M[dst,col]=np.sum(b[loc[ok]]*K[dst,:,axis],axis=1)
    return M


def pair_matrix(cols,P,met,fixed,nfix,rho):
    X,N,pairs=ball_rows(P,met,fixed,nfix,rho,100)
    if not pairs:return np.empty((0,len(cols))),np.empty(0)
    i=np.array([a for a,b,c,d in pairs]);j=np.array([b for a,b,c,d in pairs])
    sig=np.array([c for a,b,c,d in pairs]);value=np.array([d for a,b,c,d in pairs])
    v=X[j]-X[i]-rho*sig[:,None]*N[i]
    K=np.zeros((len(i),6,3));K[:,0]=v/rho
    varying=i<len(P);iv=i[varying]
    T=met['T'][iv];g=met['g'][iv]
    dot=np.einsum('nij,nj->ni',T,v[varying])
    a=np.linalg.solve(g,dot[...,None])[...,0]/met['scale'][iv]
    K[varying,1:3]=-sig[varying,None,None]*a[:,:,None]*met['N'][iv,None,:]
    M=scatter(cols,i,K)
    K[:]=0;K[:,0]=-v/rho
    return M+scatter(cols,j,K),value


def measure(j,R,ref,dlim,F,S,nn,rho):
    met=evaluate(j,R,ref.dh(R)); vals=calc_values(met,rho)
    P=j[:,0]
    D=diameter(P)
    debt=ball_defect(P,met['N'],S,nn,rho)
    g=float(vals[:,:2].max());focus=float(vals[:,2:].max())
    geom=max(0.,focus-.985,4*debt/rho-.00008,D/dlim-.998)
    return met,vals,dict(gram=g,upper=float(vals[:,0].max()),lower=float(vals[:,1].max()),
                         focal=focus,ball=debt,diameter=D,macro=F/D,rank=float(met['area'].min()),
                         geom=geom,score=g+7*geom)


def main():
    cfgpath,member,out=map(Path,sys.argv[1:])
    out.mkdir(exist_ok=True)
    cfg=json.loads(cfgpath.read_text())
    ref=FrozenProfile(member,cfg['reference_parameters'])
    S,nn,A,ah=shell(cfg['shell_angles'])
    height=float(ref.h(.02))
    rs,ts=ref.bank(26,40,.24)
    small_shell,small_norms,_,_=shell(48)
    candidates=[]
    for a in cfg['turns']:
        for d in cfg['vertical_scales']:
            if a*d*height>=3.10:continue
            B,h,lower=witness(height,a,d,1.4,ah)
            climit=min(4.,lower/.301)
            if climit<2.82:continue
            ang=np.arange(80)*2*np.pi/80.
            inner=bending(ref,np.full(len(ang),.02),ang,a,d)[:,0]
            outer=np.stack((np.cos(ang),ang*0,np.sin(ang)),axis=1)
            longest=float(np.linalg.norm(inner-outer,axis=1).max())
            if longest>ref.total_length:continue
            jets=bending(ref,rs,ts,a,d)
            rho=.1002*climit
            _,_,m=measure(jets,rs,ref,climit,lower,small_shell,small_norms,rho)
            candidates.append((m['score'],a,d,B,h,lower,climit,longest,m))
    if not candidates:raise ArithmeticError('no trial met the endpoint motion and chord budget')
    candidates.sort(key=lambda z:z[0])
    print('NEW_FINITE_BENDS',len(candidates),json.dumps(candidates[:3]),flush=True)
    _,a,d,B,h,F,dlim,clen,_=candidates[0]
    rho=.1002*dlim
    r,t=ref.bank(cfg['radial'],cfg['angles'],.319)
    base=bending(ref,r,t,a,d);w=ref.dh(r);j=base.copy()
    cols=make_columns(ref,r,t,cfg['radial_spans'],cfg['angular_modes'])
    coefficients=np.zeros(len(cols));kept=[set() for _ in range(4)]
    met,v,m=measure(j,r,ref,dlim,F,S,nn,rho)
    print('TRUE_FIXED_ENDS',a,d,B,h,F,dlim,rho,clen,'start',json.dumps(m),flush=True)
    history=[]
    for it in range(cfg['iterations']):
        ids=selected(v,r,t,kept)
        matrices=[]; rhs=[]
        for col,ii in enumerate(ids):
            K=row_kernels(met,ii,col,rho)
            mat=scatter(cols,ii,K)
            M=np.zeros((len(ii),len(cols)+2));M[:,:-2]=mat
            M[:,-2 if col<2 else -1]=-1
            matrices.append(M);rhs.append(-v[ii,col]+(0 if col<2 else .985))
        bm,bv=pair_matrix(cols,j[:,0],met,S,nn,rho)
        if len(bv):
            M=np.zeros((len(bv),len(cols)+2));M[:,:-2]=4*bm/rho;M[:,-1]=-1
            matrices.append(M);rhs.append(.00008-4*bv/rho)
        P=j[:,0];s=np.hypot(P[:,0],P[:,2]);dz1=P[:,1]+.4;dz2=P[:,1]+.41
        dz=np.where(abs(dz1)>abs(dz2),dz1,dz2)
        ell=np.hypot(1.001+s,dz)
        di=np.argpartition(ell,-60)[-60:]
        K=np.zeros((len(di),6,3))
        for ax in (0,2):K[:,0,ax]=(1.001+s[di])*P[di,ax]/np.maximum(s[di],1e-12)/ell[di]/dlim
        K[:,0,1]=dz[di]/ell[di]/dlim
        M=np.zeros((len(di),len(cols)+2));M[:,:-2]=scatter(cols,di,K);M[:,-1]=-1
        matrices.append(M);rhs.append(.998-(.4+ell[di])/dlim)
        trust=cfg['trust']
        result=linprog(np.r_[np.zeros(len(cols)),1.,7.],A_ub=np.vstack(matrices),
                       b_ub=np.concatenate(rhs),bounds=[(-trust,trust)]*len(cols)+[(0,None),(0,None)],
                       method='highs',options={'time_limit':100.})
        if not result.success:
            print('LP_RESULT',result.message,flush=True);break
        dd=result.x[:-2];change=delta(j,cols,dd);ok=False
        for k in range(11):
            q=2.**(-k)
            trial=j+q*change
            tm,tv,mm=measure(trial,r,ref,dlim,F,S,nn,rho)
            for k0 in range(4):
                tops=np.argpartition(tv[:,k0],-4)[-4:]
                kept[k0].update(map(int,tops))
            if mm['rank']<.05 or mm['score']>=m['score']-2e-6:continue
            j,met,v,m=trial,tm,tv,mm
            coefficients+=q*dd
            history.append([q,*[m[k1] for k1 in ('gram','focal','ball','diameter','macro','geom')]])
            print('NONLINEAR_WHOLE_WORLD_STEP',len(history),q,json.dumps(m),flush=True)
            ok=True;break
        if not ok:
            missing=sum(len(kept[k0]-set(map(int,ids[k0]))) for k0 in range(4))
            if missing==0:break
    R,T=ref.bank(cfg['check_radial'],cfg['check_angles'],.671)
    baseline=bending(ref,R,T,a,d);c2=make_columns(ref,R,T,cfg['radial_spans'],cfg['angular_modes'])
    J=baseline+delta(baseline,c2,coefficients)
    shell2,n2,_,_=shell(cfg['check_angles'])
    _,_,end=measure(J,R,ref,dlim,F,shell2,n2,rho)
    state=out/'first-finite-amplitude-high-excess-world-with-fixed-port-witness.npz'
    np.savez_compressed(state,coefficients=coefficients,turn=a,vertical_scale=d,
                        witness=F,diameter_budget=dlim,normal_radius=rho,history=history)
    print('INDEPENDENT_FINITE_AMPLITUDE',len(history),len(R),json.dumps(end),hashlib.sha256(state.read_bytes()).hexdigest(),flush=True)


if __name__=='__main__':
    main()

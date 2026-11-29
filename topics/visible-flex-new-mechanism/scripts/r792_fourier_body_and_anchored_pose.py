"""True native collar and finite three-dimensional Fourier-Hermite shape on the same source material."""
import numpy as np
from scipy.interpolate import BSpline,BPoly
from r785_saved_bridge_rows import LEFT,RIGHT,B,RHO,native_address
from r785_cartesian_two_cap_join import step
from r773_true_double_valley_height_space import mesh,Space,Prepared


def coeff(grid,k):
    half=np.fft.rfft(grid,axis=1)/grid.shape[1];out=np.empty((len(half),2*k+1,3))
    out[:,0]=half[:,0].real;out[:,1::2]=2*half[:,1:k+1].real;out[:,2::2]=-2*half[:,1:k+1].imag
    return out


def trig(phi,k):
    angle=np.arange(1,k+1)[:,None]*phi;out=np.empty((2*k+1,len(phi)))
    out[0]=1;out[1::2]=np.cos(angle);out[2::2]=np.sin(angle);return out


def grid_input(donor,shell,level,amp,kseed):
    key=('prepared_8_32_5_1_6','prepared_8_32_6_2_9','prepared_8_32_7_4_13')[level]
    p=Prepared.__new__(Prepared);vars(p).update(donor.load(key));p.space=Space(32,8)
    rr=mesh(32,(5,6,7)[level],(1,2,4)[level])
    if not np.array_equal(np.array(list(map(float,rr))),p.r):raise ValueError('Wrong original radial mesh.')
    ctx=p.evaluate(shell.x,np.array([0.]));ids=[];mid=[];weights=[]
    anchors={s:rr.index(rho*(B-s*LEFT)) for s,rho in RHO.items()}
    for i,ri in enumerate(rr):
        side=-1 if ri<(RHO[-1]*B+B)/2 else 1;rho=RHO[side];x=side*(B-ri/rho)
        if 0<x<LEFT:continue
        ids.append(i);c=np.zeros((3,2*kseed+1,3));mid.append(c)
        if x>RIGHT:weights.append([1.,0.,0.]);continue
        jets={}
        for j in (2,3):
            if x==0:jets[j]=[0.]*3;continue
            label,key=native_address(side,j,ri);orig=donor.load(key)
            if orig['key']!=label:raise ValueError('Original native physical radius differs.')
            jets[j]=np.asarray(orig['value'][0],float).mean(axis=1)*np.asarray(amp[str((side,j))],float).mean()
        Z=0. if x==0 else ctx['source_z'][i]-ctx['source_z'][anchors[side]]
        for d,val in enumerate((Z,ctx['w'][i],ctx['wp'][i])):
            c[d,0,2]=val
            for j in (2,3):c[d,2*j-1,2]=jets[j][d]
        c[0,1,0]=c[0,2,1]=float(ri);c[1,1,0]=c[1,2,1]=1.
        if side==-1:
            co=np.cos(shell.x[0]);si=np.sin(shell.x[0]);X=c[...,0].copy();Z=c[...,2].copy()
            c[...,0]=co*X+si*Z;c[...,2]=-si*X+co*Z;c[0,0]+=shell.center
        q,qr,qrr=step(float((x-LEFT)/(RIGHT-LEFT)));h=float(rho*(RIGHT-LEFT))
        weights.append([q,-side*qr/h,qrr/h**2])
    ix=np.asarray(ids);r=p.r[ix];ww=np.asarray(weights).T[:,:,None,None]
    knots=np.stack([coeff(shell.base[j],kseed) for j in (0,1,3)],axis=1)
    poly=BPoly.from_derivatives(shell.r,knots)
    seed=np.stack([poly(r,nu=j) for j in range(3)]);native=np.stack(mid,axis=1);dif=seed-native
    result=native+ww[0]*dif;result[1]+=ww[1]*dif[0];result[2]+=2*ww[1]*dif[1]+ww[2]*dif[0]
    return dict(r=r,E=ctx['E'][ix],Ep=ctx['Ep'][ix],raw=result,origin=shell.center,oldtheta=shell.x[0],
                target_length=ctx['target_length'],zerr=max(ctx['source_z_quadrature_error_bound'],shell.ctx['source_z_quadrature_error_bound']))


def restricted_master(data,level):
    # The finest original knots and their literal three radial traces define a single
    # quintic C2 curve on the ordinary closed annulus for all three observations.
    full=np.asarray(data['r']);rr=mesh(32,(5,6,7)[level],(1,2,4)[level])
    want=[float(y) for y in rr if all(y==rho*B or s*(B-y/rho)>=LEFT for s,rho in RHO.items())]
    ix=np.searchsorted(full,want)
    if np.any(ix>=len(full)) or not np.array_equal(full[ix],want):raise ValueError('Ordinary physical knots must nest in the one master surface.')
    return {**data,'r':full[ix],'E':data['E'][ix],'Ep':data['Ep'][ix],'raw':data['raw'][:,ix]}


def spline(spans):
    lo=float(RHO[-1]*(B+LEFT));hi=float(B-LEFT);breaks=np.linspace(lo,hi,spans+1)
    t=np.r_[[lo]*5,breaks,[hi]*5];n=len(t)-6
    return BSpline(t,np.eye(n)[:,3:-3],5,extrapolate=False),n-6


class Design:
    def __init__(self,stage):
        self.k=stage['angular_degree'];self.ks=stage['seed_degree'];self.columns=max(self.k,self.ks)
        self.bs,self.n=spline(stage['spans']);self.m=stage['sqrt_order'];self.size=4+6*self.n+3*self.n*(2*self.k+1)
    def split(self,x):
        if x.shape!=(self.size,):raise ValueError('Incomplete shape and pose vector.')
        n=self.n;return x[:4],x[4:4+6*n].reshape(n,6),x[4+6*n:].reshape(n,2*self.k+1,3)
    def expand(self,old,x):
        p,a,b=old.split(x);out=np.zeros(self.size);pn,an,bn=self.split(out);pn[:]=p
        def insert(y):
            c=np.zeros((len(old.bs.c),)+y.shape[1:]);c[3:-3]=y
            s=BSpline(old.bs.t,c,5,extrapolate=False)
            for r in self.bs.t[6:-6]:
                if not np.any(np.isclose(s.t,r,rtol=0.,atol=2e-15)):s=s.insert_knot(float(r))
            if len(s.c)!=len(self.bs.c) or np.max(abs(s.t-self.bs.t))>3e-15:raise ValueError('Non-nested actual radial space.')
            return s.c[3:-3]
        an[:]=insert(a);bn[:,:2*old.k+1]=insert(b);return out


def rotation(angle,first,second,axis):
    v=np.zeros(3);v[axis]=1;I=np.eye(3);S=np.cross(v,I).T;S2=S@S
    Q=I+np.sin(angle)[:,None,None]*S+(1-np.cos(angle))[:,None,None]*S2;QS=Q@S
    return Q,first[:,None,None]*QS,second[:,None,None]*QS+(first*first)[:,None,None]*(QS@S)


def chain(A,B):
    a,ar,arr=A;b,br,brr=B
    return a@b,ar@b+a@br,arr@b+2*ar@br+a@brr


class Grid:
    def __init__(self,data,design,detail):
        self.r=np.asarray(data['r']);self.E=data['E'];self.Ep=data['Ep'];self.D=design;self.detail=detail
        self.seed=data['raw'];self.origin=data['origin'];self.theta0=float(data['oldtheta']);self.zerr=float(data['zerr']);self.length=float(data['target_length'])
        self.b=np.nan_to_num(np.stack([design.bs(self.r,nu=i) for i in range(3)]));L=.215-.080
        c,cp,cpp=step((.215-self.r)/L);self.w=np.stack((c,-cp/L,cpp/L**2))
        self.order=design.m;self.N=4*design.columns*design.m+1+detail*2*(design.columns+1)
        self.phi=np.arange(self.N)*2*np.pi/self.N;self.T=trig(self.phi,design.columns)
    def inputs(self,x,theta):
        static,pose,body=self.D.split(x);z=np.einsum('drb,bv->drv',self.b,pose);q=z[:,:,:3].copy()
        q[:,:,1]+=theta*self.w;q[:,:,2]+=static[0]*self.w
        Q=chain(chain(chain(rotation(*q[:,:,1],1),rotation(*q[:,:,0],0)),rotation(*q[:,:,2],2)),rotation(*(-self.theta0*self.w),1))
        t,tr,trr=(z[:,:,3:]+self.w[:,:,None]*static[None,None,1:]);t=t+self.origin
        c=np.zeros((3,len(self.r),2*self.D.columns+1,3),dtype=np.result_type(x,float))
        c[:,:,:self.seed.shape[2]]=self.seed;c[0,:,0]-=self.origin
        corr=np.einsum('drb,buf->druf',self.b,body);c[:,:,:corr.shape[2]]+=corr
        return [np.einsum('ruf,up->rpf',v,self.T,optimize=True) for v in c],tuple(Q)+(t,tr,trr)

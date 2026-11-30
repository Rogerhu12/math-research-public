"""Continuous single-direction spectral updates for actual immersed positions, at each physical phase."""
import numpy as np


def dot(v,w):
    return np.einsum('ij,ij->i',v,w)


def whiten(x,o,z,e,k,d):
    return np.array([x/e,(o-k*x)/np.sqrt(e*d),(z-2*k*o+k*k*x)/d])


def hi(v):
    return .5*(v[0]+v[2]+np.hypot(v[0]-v[2],2*v[1]))


def norm(v):
    return np.maximum(hi(v),hi(-v))


def forms(v,u,dv,du,e,k,d):
    linear=whiten(2*dot(v,dv),dot(v,du)+dot(u,dv),2*dot(u,du),e,k,d)
    quad=whiten(dot(dv,dv),dot(dv,du),dot(du,du),e,k,d)
    return linear,quad


class PhysicalLine:
    def __init__(self,j,new,g,gate=9.033):
        _,v,u,a,b,c=j;_,dv,du,da,db,dc=new-j
        e,f,gg=dot(v,v),dot(v,u),dot(u,u);k=f/e;d=gg-f*k
        self.gate=gate
        refk=g.f/g.e;refd=g.g-g.f*refk
        self.A0=whiten(e-g.e,f-g.f,gg-g.g,g.e,refk,refd)
        self.J,self.Q=forms(v,u,dv,du,g.e,refk,refd)
        self.peak=float(norm(self.A0).max())
        self.GJ,Qp=forms(v,u,dv,du,e,k,d)
        N=np.cross(v,u);N/=np.linalg.norm(N,axis=1)[:,None]
        self.B0=whiten(dot(a,N),dot(b,N),dot(c,N),e,k,d)
        residual=[]
        for old,delta in zip((a,b,c),(da,db,dc)):
            zu=(dot(old,u)-k*dot(old,v))/d
            zv=dot(old,v)/e-k*zu
            residual.append(delta-zv[:,None]*dv-zu[:,None]*du)
        ax,ay,az=residual
        self.B1=whiten(dot(ax,N),dot(ay,N),dot(az,N),e,k,d)
        h2=np.zeros(len(e))
        for i in range(3):
            p=whiten(ax[:,i],ay[:,i],az[:,i],e,k,d)
            h2+=p[0]**2+2*p[1]**2+p[2]**2
        h1=np.sqrt(np.maximum(hi(Qp),0.))
        self.max_step=min(1.,.2/max(h1.max(),1e-25))
        self.radius=norm(self.B0)*h1*h1/.8**2+np.sqrt(2.)/ .8*h1*np.sqrt(h2)

    def spectral(self,s):
        hi_true=hi(self.A0+s*self.J+s*s*self.Q)
        lo_upper=hi(-self.A0-s*self.J)
        return float(np.maximum(hi_true,lo_upper).max())

    def curvature_permitted(self,s):
        # At every site bound both signed forms by gate times the true Gram.
        T=self.B0+s*self.B1
        B=self.gate*s*self.GJ
        upper=np.maximum(hi(T-B),hi(-T-B))+s*s*self.radius
        return np.max(upper)<=self.gate

    def curvature_step(self):
        if not self.curvature_permitted(0.):return 0.
        s=self.max_step
        if self.curvature_permitted(s):return s
        l,r=0.,s
        for _ in range(32):
            h=(l+r)*.5
            if self.curvature_permitted(h):l=h
            else:r=h
        return l


def minimize(lines,ridge=2e-4):
    bound=.98*min(v.curvature_step() for v in lines)
    peaks=[max(l.peak,1e-14) for l in lines]
    def f(x):
        return max(l.spectral(x)/p for l,p in zip(lines,peaks))+ridge*x*x
    lo,hi0=0.,bound
    tau=(np.sqrt(5.)-1)/2
    a=hi0-tau*(hi0-lo);b=lo+tau*(hi0-lo);fa,fb=f(a),f(b)
    for _ in range(30):
        if fa<=fb:
            hi0,b,fb=b,a,fa;a=hi0-tau*(hi0-lo);fa=f(a)
        else:
            lo,a,fa=a,b,fb;b=lo+tau*(hi0-lo);fb=f(b)
    trials=[(f(0.),0.),(fa,a),(fb,b),(f(bound),bound)]
    val,s=min(trials)
    return s,dict(scale=s,curvature_endpoint=bound,relative_upper=val,original=peaks,
                  predicted=[l.spectral(s) for l in lines])


def fixture():
    from types import SimpleNamespace
    v=np.array([[1.,.003,.011],[1.002,.001,.02]])
    u=np.array([[.002,1.001,.035],[-.002,1.005,-.04]])
    n=np.cross(v,u);n/=np.linalg.norm(n,axis=1)[:,None]
    a=np.array([[1.,.2,.4],[-.4,.2,-.2]])
    b=np.array([[-.4,.3,.2],[.4,-.2,-.015]])
    c=np.array([[.11,.03,8.7],[-.2,.13,-8.6]])
    j=np.array([0*v,v,u,a,b,c])
    dd=np.array([0*v,-.0011*v+.0001*u,-.002*u-.0001*v,.02*n,.03*n,.42*n])
    g=SimpleNamespace(e=np.full(2,1.),f=np.zeros(2),g=np.full(2,1.))
    M=PhysicalLine(j,j+dd,g,8.9);s,report=minimize([M])
    if not s>0:raise ArithmeticError(('nonzero physical test',report))
    for r in np.r_[np.linspace(0,M.curvature_step(),51),s]:
        q=j+r*dd
        vv,uu=q[1:3];N=np.cross(vv,uu);N/=np.linalg.norm(N,axis=1)[:,None]
        e,f,z=dot(vv,vv),dot(vv,uu),dot(uu,uu);k=f/e;d=z-f*k
        principal=norm(whiten(*(dot(p,N) for p in q[3:]),e,k,d))
        gram=norm(whiten(e-g.e,f-g.f,z-g.g,g.e,np.zeros(2),g.g))
        if principal.max()>M.gate+1e-12 or gram.max()>M.spectral(r)+1e-13:raise ArithmeticError((r,principal,gram,M.spectral(r)))
    return report


if __name__=='__main__':
    import json
    print(json.dumps(fixture()))

"""Additional physical curvature rays at both outer shoulders of fixed R453."""
import numpy as np
from scipy.sparse import csr_matrix


class ShoulderSites:
    def __init__(self,C,space):
        self.C,self.space=C,space
        self.regions=[]
        end=space.time_endpoint
        if space.basis_rotation_rate!=1.:
            raise ValueError('R453 marker and curvature locations require rate one')
        for j in (0,5):
            for mid,phi,taus in ((5717/32000,4127*np.pi/6144,
                    [0,5/16,23/64,49/128,13/32,7/16,1/2,1]),
                                 (.5227,-np.pi/3+.0098,[0,.5,1])):
                local=mid+np.array([-.010,-.004,0.,.004,.010])
                xx=1-local if j==0 else local
                angles=np.mod(phi+2*np.pi*np.arange(3)[:,None]/3+
                              np.array([-.047,-.016,0.,.016,.047])[None,:],2*np.pi).ravel()
                r=space.factors(j,xx)
                ang=[C.B.angular(angles,space.modes,k) for k in range(3)]
                for tau in taus:
                    h=tau*end
                    u=np.mod(angles+h,2*np.pi)
                    T=space.time([h])[0]
                    co,si=np.cos(h),np.sin(h)
                    Q=np.array([[co,-si,0.],[si,co,0.],[0.,0.,1.]])
                    base=np.stack(space.parent.six(j,xx,u,h),axis=-2)
                    self.regions.append((j,xx,u,h,r,ang,T,Q,base))
        self.last=None

    def six(self,c,region):
        _,_,_,_,r,ang,T,Q,base=self.regions[region]
        tensor=np.tensordot(T,c,axes=(0,0))
        out=base.copy()
        for k,(a,b) in enumerate(self.C.B.JET):
            out[...,k,:]+=np.einsum('xr,rfc,uf->xuc',r[a],tensor,ang[b],optimize=True)@Q.T
        return out

    def scan(self,c):
        if self.last is not None and np.array_equal(c,self.last[0]):
            return self.last[1],self.last[2]
        rows=[];peak=-1.;point=None;count=0
        for region,(j,x,u,h,*_) in enumerate(self.regions):
            P=self.six(c,region)
            V,U,A,M,D=[P[...,i,:] for i in range(1,6)]
            dot=self.C.B.dot
            W=-np.cross(V,U);area=np.linalg.norm(W,axis=-1);n=W/area[...,None]
            E,F=dot(V,V),dot(V,U)
            a=1/np.sqrt(E);b=-F*a/area;r=1/(area*a)
            aa,mm,dd=[dot(n,z) for z in (A,M,D)]
            e=a*a*aa;f=a*b*aa+a*r*mm;g=b*b*aa+2*b*r*mm+r*r*dd
            k=.5*(abs(e+g)+np.hypot(e-g,2*f))
            if not np.isfinite(k).all():
                raise ArithmeticError('nonfinite true shoulder curvature')
            ix,iu=np.unravel_index(k.argmax(),k.shape)
            if k[ix,iu]>peak:
                peak=float(k[ix,iu]);point=[j,float(x[ix]),float(u[iu]),h]
            count+=k.size
            # Keep each phase/chart's two largest physical rays. Later
            # exchange rounds retain all old planes and inspect the full strip again.
            for flat in np.argsort(k.ravel())[-2:]:
                i,t=np.unravel_index(flat,k.shape)
                rows.append((float(k[i,t]),region,int(i),int(t),P[i,t]))
        report=dict(shoulder_curvature=peak,shoulder_at=point,shoulder_positions=count)
        self.last=(c.copy(),report,rows)
        return report,rows

    def gradient(self,region,ix,iu,cov):
        _,_,_,_,r,ang,T,Q,_=self.regions[region]
        # Delay multiplying by the time axis until after the spatial sum.
        spatial=np.zeros(self.space.shape[1:])
        for k,v in cov:
            a,b=self.C.B.JET[k]
            spatial+=np.einsum('i,j,k->ijk',r[a][ix],ang[b][iu],v@Q)
        return csr_matrix((T[:,None,None,None]*spatial).reshape(1,-1))


def install(C,sliced):
    original=sliced.Grid
    old_contacts=C.Contacts

    def sites(space):
        if not hasattr(space,'r453_shoulder_sites'):
            space.r453_shoulder_sites=ShoulderSites(C,space)
        return space.r453_shoulder_sites

    class Grid(original):
        def evaluate(self,c,details=False):
            result=super().evaluate(c,details)
            row=result[0] if details else result
            report,_=sites(self.s).scan(c)
            row.update(report)
            if report['shoulder_curvature']>row['K']:
                row['K']=report['shoulder_curvature'];row['K_at']=report['shoulder_at']
            return result

    class Contacts(old_contacts):
        def add(self,candidate):
            super().add(candidate)
            collar=sites(self.gs[0].s)
            _,nominees=collar.scan(candidate)
            cache={}
            for estimate,region,ix,iu,trial in nominees:
                if estimate<self.cap-.04:continue
                if region not in cache:cache[region]=collar.six(self.c,region)
                current=cache[region][ix,iu]
                values,directions=C.principal(trial)
                k=int(abs(values).argmax());sg=float(np.sign(values[k]))
                cov,value,pq=C.curvature_covectors(current,directions[:,k],sg)
                key=('r453-external-shoulder',region,ix,iu,sg,*np.round(np.outer(pq,pq).ravel(),9))
                self.walls[key]=(collar.gradient(region,ix,iu,cov),value-self.cap)
    sliced.Grid=Grid;C.Contacts=Contacts


def fixture(C,s,c):
    ss=ShoulderSites(C,s)
    rep,rows=ss.scan(c)
    worst=max(rows,key=lambda x:x[0])
    rng=np.random.default_rng(71);dc=rng.normal(0,3e-5,size=c.shape);err=[];obs=[];single=[]
    for estimate,region,ix,iu,trial in rows[::7]+[worst]:
        j,xx,u,h,*_=ss.regions[region];kvals,dirs=C.principal(trial);k=int(np.abs(kvals).argmax());sg=float(np.sign(kvals[k]))
        cov,value,pq=C.curvature_covectors(trial,dirs[:,k],sg);g=ss.gradient(region,ix,iu,cov)
        def score(t):
            return C.curvature_functional(ss.six(c+t*dc,region)[ix,iu],pq,sg)
        d=(score(.0001)-score(-.0001))/.0002
        err.append(abs(d-float((g@dc.ravel())[0])))
        obs.append(abs(estimate-max(abs(kvals))))
        actual=s.points(c,j,[xx[ix]],[u[iu]],h)[0,0]
        single.append(max(abs(actual-trial[0])))
    assert max(err)<2e-8 and max(obs)<2e-12 and max(single)<2e-12
    return dict(field=C.R.sha(c),
        maximum_curvature=max(obs),position=max(single),gradient=max(err),rows=len(err),**rep)

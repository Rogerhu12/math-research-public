"""Enclose smooth physical spherical charts, their orientation, first and second moments and integrated conformal error."""
import sys,json,math
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r940_enclose_the_implicit_positive_gauss_mass_parameter_over_the_complete_spherical_movie as mass

dy=mass.dy
N=64
L=18
PAD=5e-12


def table(degree,coeff,nodes=None):
    node_count=N if nodes is None else nodes
    a=2*arb.pi()/node_count
    trig=[((a*i).cos(),(a*i).sin()) for i in range(node_count)]
    # Exact integer/rational Legendre polynomial coefficients by Bonnet's recurrence.
    pol=[[arb(1)],[arb(0),arb(1)]]
    for j in range(1,degree):
        t=[arb(0)]+[(2*j+1)*b for b in pol[j]]
        for i,b in enumerate(pol[j-1]):t[i]-=j*b
        pol.append([b/(j+1) for b in t])
    deriv=lambda a:[i*b for i,b in enumerate(a) if i]
    cs=[[dy(v) for v in row] for row in coeff];out=np.empty((node_count,node_count,9))
    for i,(ct,st) in enumerate(trig):
        rings=[[[arb(0) for b in range(9)] for s in (0,1)] for m in range(degree+1)];idx=0
        for j,P in enumerate(pol):
            q=P
            for m in range(j+1):
                h=sum(c*ct**k for k,c in enumerate(q));qd=deriv(q);dh=sum(c*ct**k for k,c in enumerate(qd))
                fac=((-1)**m)*(arb((2*j+1)*(2 if m else 1))*math.factorial(j-m)/math.factorial(j+m)).sqrt()
                val=fac*st**m*h;dt=-fac*st**(m+1)*dh
                az=arb(0)
                if m:az=fac*m*st**(m-1)*h;dt+=az*ct
                for k in range(2 if m else 1):
                    for b,v in enumerate(cs[idx]):
                        rings[m][k][b]+=val*v;rings[m][k][b+3]+=dt*v
                        rings[m][1-k][b+6]+=(1 if k else -1)*az*v
                    idx+=1
                q=qd
        for j in range(node_count):
            for b in range(9):
                val=sum(x[b]*trig[(j*m)%node_count][0]+y[b]*trig[(j*m)%node_count][1] for m,(x,y) in enumerate(rings))
                out[i,j,b]=mass.sm(val)
    return out


def raster(ax,raw,don,cf):
    a=table(L,cf);v=mass.build_samples(ax,np.array([raw,don]))
    ww=mass.WorldGrid.axes(None,N,False,False)
    p=mass.grid(v[:,:,0],ww).transpose(1,2,0);q=mass.grid(v[:,:,1],ww).transpose(1,2,0)
    v=np.concatenate((a,p,q),axis=2)
    assert np.max(abs(v))<10
    freq=np.arange(-L,L+1);cs=np.array([mass.sm((2*arb.pi()*j/N).cos()) for j in range(N)])
    sn=np.array([mass.sm((2*arb.pi()*j/N).sin()) for j in range(N)])
    ix=(-freq[:,None]*np.arange(N))%N;T=(cs[ix]+1j*sn[ix])/N
    C=np.einsum('ai,ijv->ajv',T,v,optimize=True);C=np.einsum('bj,ajv->abv',T,C,optimize=True)
    # For harmonic inputs use 1369 direct length-64 complex dot pairs. The
    # seed/weight errors for the raw degree-six interpolation are handled separately below.
    err=np.full(21,PAD);err[9:]=2.0e-10
    return C,err


class I:
    __array_priority__=1001
    def __init__(self,l,h=None):self.l=l;self.h=l if h is None else h
    @classmethod
    def rounded(cls,l,h):
        d=3e-14*(1+np.maximum(abs(l),abs(h)));return cls(l-d,h+d)
    def __add__(self,b):
        if isinstance(b,J):return NotImplemented
        b=it(b);return I.rounded(self.l+b.l,self.h+b.h)
    __radd__=__add__
    def __neg__(self):return I(-self.h,-self.l)
    def __sub__(self,b):
        if isinstance(b,J):return NotImplemented
        return self+-it(b)
    def __rsub__(self,b):return it(b)+-self
    def __mul__(self,b):
        if isinstance(b,J):return NotImplemented
        b=it(b);a=self.l*b.l;h=self.h*b.h;c=self.h*b.l;d=self.l*b.h
        return I.rounded(np.minimum(np.minimum(a,h),np.minimum(c,d)),np.maximum(np.maximum(a,h),np.maximum(c,d)))
    __rmul__=__mul__
    def inv(self):
        if np.any(self.l<=0):raise ValueError(('positive reciprocal',np.min(self.l)))
        return I.rounded(1/self.h,1/self.l)
    def sqrt(self):
        if np.any(self.l<=0):raise ValueError(('positive square root',np.min(self.l)))
        return I.rounded(np.sqrt(self.l),np.sqrt(self.h))
    def sq(self):
        lo=np.maximum(0,np.maximum(self.l,-self.h));hi=np.maximum(abs(self.l),abs(self.h))
        return I.rounded(lo*lo,hi*hi)
    def ab(self):return np.maximum(abs(self.l),abs(self.h))


def it(a):return a if isinstance(a,I) else I(a)


class J:
    def __init__(self,x,d=0,t=0):self.x,self.d,self.t=it(x),it(d),it(t)
    def __add__(self,b):
        b=jet(b);return J(self.x+b.x,self.d+b.d,self.t+b.t)
    __radd__=__add__
    def __neg__(self):return J(-self.x,-self.d,-self.t)
    def __sub__(self,b):return self+-jet(b)
    def __rsub__(self,b):return jet(b)+-self
    __array_priority__=1100
    def __mul__(self,b):
        b=jet(b);return J(self.x*b.x,self.d*b.x+self.x*b.d,self.t*b.x+2*self.d*b.d+self.x*b.t)
    __rmul__=__mul__
    def inv(self):
        r=self.x.inv();return J(r,-r.sq()*self.d,(2*r*self.d.sq()-self.t)*r.sq())
    def sq(self):return J(self.x.sq(),2*self.x*self.d,2*(self.d.sq()+self.x*self.t))
    def sqrt(self):
        r=self.x.sqrt();d=.5*r.inv()*self.d;return J(r,d,.5*r.inv()*(self.t-2*d.sq()))


def jet(x):return x if isinstance(x,J) else J(x)
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def cross(x,y):return [x[(i+1)%3]*y[(i+2)%3]-x[(i+2)%3]*y[(i+1)%3] for i in range(3)]
def norm(x):return sum(a.sq() for a in x)
def boost_b(a):return sum(dy(v)*dy(v) for v in a)
def enclosure(a):
    l,h=float(a.lower()),float(a.upper());return I.rounded(l,h)


def system(F,s,d,boost,o,db):
    # I for vertices, J for box derivatives. Initial donor uncertainty is common to all six fields.
    Z,P,Q=F[:3],F[3:6],F[6:9]
    U,x,y,a,b,c=[F[9+i]+F[15+i]*db for i in range(6)]
    w2=U.sq()+x.sq()+y.sq();wi=w2.sqrt().inv();wi2=wi.sq();ui=U.inv()
    aa=a*x+b*y;bb=b*x+c*y
    tr=U*wi*(a+c-wi2*(x*aa+y*bb));kk=(U.sq()*wi2).sq()*(a*c-b.sq())
    AR=w2.sqrt()*ui*ui.sq()*(s*s+tr*(s*d)+kk*(d*d))
    G=(1+(x*ui).sq())*ui.sq()*(s*s)+a*(ui*wi)*(2*s*d)+(a.sq()+b.sq()-aa.sq()*wi2)*wi2*(d*d)
    F12=(x*y)*ui.sq().sq()*(s*s)+b*(ui*wi)*(2*s*d)+(a*b+b*c-aa*bb*wi2)*wi2*(d*d)
    nrm=norm(Z).sqrt().inv();v=[q*nrm for q in Z]
    vv=dot(v,P);ww=dot(v,Q);p=[(z-u*vv)*nrm for z,u in zip(P,v)]
    q=[(z-u*ww)*nrm for z,u in zip(Q,v)]
    vp=cross(v,p);jac=o*dot(vp,q);a2=enclosure(boost_b(boost));ba=dot(v,boost);inv=(1+2*ba+a2).inv()
    bscale=inv*(1-a2);Y=[((1-a2)*z+2*(1+ba)*b)*inv for z,b in zip(v,boost)]
    R=[(G*qq-F12*pp-o*AR*cc)*bscale for qq,pp,cc in zip(q,p,vp)]
    # Positive round-area densities. Orthogonal-frame residual is divided by G*AR.
    return [AR]+[AR*t for t in Y]+[AR*Y[i]*Y[j] for i in range(3) for j in range(i,3)]+R,[G,AR,jac,jac*bscale.sq()]


def weight_tables(n):
    a=arb.pi()/n;wt=np.empty((n,2))
    for i in range(n):
        s,t=((i+1)*a).sin()-(i*a).sin(),(i*a).cos();z=s/a
        wt[i]=[mass.sm((t-z)/(4*n)),mass.sm((z-((i+1)*a).cos())/(4*n))]
    return wt


def sides(v):
    w=np.roll(v,-1,axis=1);return [v[:-1],v[1:],w[:-1],w[1:]]


def synth(n,C,er):
    k=np.arange(-L,L+1);K,H=np.meshgrid(k,k,indexing='ij')
    trig=[(mass.sm((arb.pi()*i/n).cos()),mass.sm((arb.pi()*i/n).sin())) for i in range(2*n)]
    C0,S0=np.array(trig).T;ix=(np.arange(2*n)[:,None]*k[None,:])%(2*n);T=C0[ix]+1j*S0[ix]
    values=[];deltas=[];f2=[];h=np.pi/n
    for a,b in ((0,0),(1,0),(2,0),(0,1),(0,2)):
        D=C*((1j*K)**a*(1j*H)**b)[:,:,None]
        # Delta also includes coefficient extraction, input tabulation, twiddle centers and two matrix products.
        eps=(np.abs(K)**a*np.abs(H)**b)[:,:,None]*er[None,None,:]
        rr=np.sum(eps+6e-13*(abs(D)+eps),axis=(0,1))+2e-10
        der=np.sum((abs(D)+eps)*(K*K+H*H)[:,:,None],axis=(0,1))*(1+2e-10)+2e-9
        vals=np.einsum('bj,ajv->abv',T,D,optimize=True)
        values.append(vals);deltas.append(rr);f2.append(der*h*h/8)
    return T,values,deltas,f2



def vertex_truth(F,s,d,boost,o,db):
    # Eliminate the absolute scale from the physical conformal data. The two
    # remaining real scalar uncertainties are recentered with their true joint physical derivatives.
    dm=(float(d.l)+float(d.h))/2;bm=(float(db.l)+float(db.h))/2
    dh=max(dm-d.l,d.h-dm)+2e-14;bh=max(bm-db.l,db.h-bm)+2e-14
    vals,_=system(F,s,it(dm),boost,o,it(bm));V=[J(v) for v in F]
    y,_=system(V,J(s),J(d,1),boost,o,J(db))
    z,_=system(V,J(s),J(d),boost,o,J(db,1))
    out=[]
    for v,yd,zd in zip(vals,y,z):
        rad=(dh*yd.d.ab()+bh*zd.d.ab())*(1+1e-12)+1e-13
        out.append(I.rounded(v.l-rad,v.h+rad))
    return out


def covariance(record):
    l,h=record['lower'],record['upper'];tot=dy(l[0]).union(dy(h[0]))
    Z=[dy(a).union(dy(b))/tot for a,b in zip(l[1:],h[1:])];gam=sum(v.abs_upper()**2 for v in Z[:3]).sqrt()
    a,b,c,d,e,f=Z[3:];A=[[a,b,c],[b,d,e],[c,e,f]]
    numeric=np.array([[float(v.mid()) for v in row] for row in A])
    _,P=np.linalg.eigh(numeric);v=list(map(dy,P[:,-1]));lower=sum(v[i]*v[j]*A[i][j] for i in range(3) for j in range(3))/sum(q*q for q in v)
    upper=dy(float(np.linalg.eigvalsh(numeric)[-1]))
    for i in range(1,5001):
        z=upper+arb(i)/10000;u,vv,w=z-a,z-d,z-f
        determinant=u*vv*w-2*b*c*e-u*e*e-vv*c*c-w*b*b
        if u>0 and u*vv-b*b>0 and determinant>0:return lower.lower(),z.upper(),gam.upper()
    raise ValueError('could not bound the covariance')


def transport(a,b,eps):
    al,au,ga=covariance(a);bl,bu,gb=covariance(b);I=1-bu
    ka=(1+eps)/(1-eps)
    sup=lambda v:dy(v['max_density_times_area'])/dy(v['lower'][0])
    inf=lambda v:dy(v['min_density_times_area'])/dy(v['upper'][0])
    M=ka*sup(b)/inf(a);Mp=ka*sup(a)/inf(b)
    e=ka.sqrt()-1/ka.sqrt()+ka.sqrt()*((dy(a['Kmax'])*dy(b['energy'])).sqrt()+(Mp*dy(a['energy'])).sqrt())
    rho=dy(a['rhoL2']);C=((1+arb(3).sqrt())**2*5/8+arb(1)/4).sqrt();pp=1-1/(3*M).sqrt()
    for i in range(16):
        T=2*eps+C*rho*e*(1+pp)/(1-pp);bb=(T+ga+gb)/I
        if not bb<arb(1)/2:break
        pp=min(pp.upper(),(bb/(1-bb+(1-2*bb).sqrt())).upper())
    gap=max((al-bu).lower(),(bl-au).lower())
    return str(gap),str((T+2*pp).upper()),bool(gap>T+2*pp),[str(x) for x in [al,au,ga,bl,bu,gb,rho,e,M,Mp,pp]]


def stage(n,cf,er,s,d,boost,o,db,correlated=False):
    T,rows,delta,rs=synth(n,cf,er);wt=weight_tables(n);h=np.pi/n
    lo=np.zeros(10);hi=np.zeros(10);E=0.;mins=np.full(4,np.inf);densmax=0.;densmin=1e99;relmax=0.;rho2=0.
    for ii in range(0,n,6):
        m=min(6,n-ii);val=[];box=[]
        for k in range(5):
            a=np.einsum('ia,ajv->ijv',T[ii:ii+m+1],rows[k],optimize=True).real
            vals=[I(v-delta[k][i],v+delta[k][i]) for i,v in enumerate(a.transpose(2,0,1))]
            val.append(vals)
            box.append([I(np.minimum.reduce(sides(w.l))-rs[k][i],np.maximum.reduce(sides(w.h))+rs[k][i]) for i,w in enumerate(vals)])
        if correlated:vq=vertex_truth(val[0],s,d,boost,o,db)
        else:vq,_=system(val[0],s,d,boost,o,db)
        bound=[]
        for ider in (1,3):
            q,geo=system([J(x,j,k) for x,j,k in zip(box[0],box[ider],box[ider+1])],s,d,boost,o,db)
            bound.append([v.t.ab() for v in q])
        ms=[np.min(z.x.l) for z in geo];mins=np.minimum(mins,ms)
        if min(ms)<=0:raise ValueError(('signed chart',ii,ms))
        den=geo[1].x*geo[3].x.inv();densmax=max(densmax,np.max(den.h));densmin=min(densmin,np.min(den.l))
        wl=wt[ii:ii+m,0,None];wr=wt[ii:ii+m,1,None];area=wl+wr
        res=[]
        for j,v in enumerate(vq):
            e=(bound[0][j]+bound[1][j])*(1+1e-10)*h*h/8+4e-12
            if j>=10:
                res.append(np.maximum.reduce(sides(v.ab()))+e);continue
            a,b,c,dv=sides(v.l);l=(a+c)*wl/2+(b+dv)*wr/2-area*e
            a,b,c,dv=sides(v.h);u=(a+c)*wl/2+(b+dv)*wr/2+area*e
            # Each mass weight is centred to 2e-15. Allow these errors per cell.
            e0=(8e-15+3e-13*area)*(1+np.maximum.reduce(sides(v.ab()))+e)
            lo[j]+=np.sum(l-e0);hi[j]+=np.sum(u+e0)
        per=sum(t*t for t in res)/(geo[0].x.l*geo[1].x.l);E+=np.sum((area+5e-15)*per)
        relmax=max(relmax,float(np.max(per/geo[3].x.l)))
        rho2+=np.sum((area+5e-15)*geo[1].x.h*geo[1].x.h/geo[3].x.l)
    rnd=(1+np.maximum(abs(lo),abs(hi)))*(2e-11+n*n*1e-15)
    rr=dy(relmax*(1+3e-11)+2e-12);K=(2+rr+(rr*(4+rr)).sqrt())/2
    l2=dy(rho2*(1+2e-10+n*n*1e-15)+2e-9).sqrt()/dy(lo[0]-rnd[0])
    return lo-rnd,hi+rnd,E*(1+2e-10+n*n*1e-15)+3e-11,mins,densmin,densmax,float(K.upper())+2e-12,float(l2.upper())+2e-12


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=176
    get=lambda name:np.load(next(root.rglob(name)))
    ch=json.loads(next(root.rglob('a-concrete-initial-mass-station-and-two-physical-macro-marks.json')).read_text())['chosen']
    ep=json.loads(next(root.rglob('true-steiner-corrected-terminal-geometry.json')).read_text())
    world=get('actual-physical-spherical-changes-and-linear-Steiner-clock.npz');old=get('complete-three-integral-contact-corrected-spherical-motion.npz');ax=world['axes']
    records=[]
    for e,rec in enumerate((ch,ep)):
        ck=get('complete-smooth-chart-and-centered-area-moments-'+str(e)+'.npz')
        c=ck['physical_coeff'];b=ck['boost'];s=enclosure(arb(rec['s']));d=enclosure(arb(rec['d']));db=I(0.)
        donor=old['donor'] if not e else np.zeros_like(c)
        if not e:
            j,t=ch['interval'],ch['local_time'];lo,hi=ch['beta'];bm=(lo+hi)/2;db=I.rounded(lo-bm-2e-12,hi-bm+2e-12)
            base=(1-t)*old['coeff'][j]+t*old['coeff'][j+1]+bm*donor
            assert np.max(abs(c-base))<1e-14
        correlated=bool(cfg.get('correlated_parameters',False))
        if correlated:d=d*s.inv();s=I(1.)
        print('TRUE BETA AND OFFSET OVER SCALE WINDOWS',e,db.l,db.h,d.l,d.h,flush=True)
        cc,er=raster(ax,c,donor,ck['coefficients'])
        # Gather both endpoint results even if a coarse grid admits singular interval arithmetic.
        for n in cfg['grids']:
            try:
                l,h,E,mm,dl,dh,kk,rr=stage(n,cc,er,s,d,b,float(ck['orientation']),db,correlated)
            except ValueError as ex:
                print('COARSE CHART BOX REQUIRES SUBDIVISION',e,n,repr(ex),flush=True);continue
            print('ENCLOSED FULL PHYSICAL ANGULAR CHART',e,n,mm,E,dl,dh,l,h,flush=True)
            records.append(dict(which=e,order=n,lower=l.tolist(),upper=h.tolist(),energy=E,Kmax=kk,rhoL2=rr,positive=mm.tolist(),min_density_times_area=dl,max_density_times_area=dh))
            (out/'whole-sphere-directed-physical-chart-and-moment-enclosures.json').write_text(json.dumps(records))
    for a in [max((x for x in records if x['which']==0),key=lambda z:z['order'])]:
        b=max((x for x in records if x['which']==1),key=lambda z:z['order'])
        for eps in cfg.get('epsilons',[1e-6]):
            res=[transport(a,b,dy(eps)),transport(b,a,dy(eps))]
            print('DIRECTED SPHERICAL ORBIT GAP, UPPER AND EXCLUSION',eps,res,flush=True)
            (out/('centered-two-sided-wasserstein-comparison-'+str(eps)+'.json')).write_text(json.dumps(res))
if __name__=='__main__':main()

"""Solve for both coordinates of a true material map using the full surface strain operator."""
from functools import lru_cache

from scipy import sparse
from scipy.sparse.linalg import splu

from r940_replay_a_two_component_material_chart_at_the_true_displaced_feet_of_the_eleven_patch_motion import *
from r940_replay_a_two_component_material_chart_at_the_true_displaced_feet_of_the_eleven_patch_motion import screen

MU = 1.e-6
ROOT2 = np.sqrt(2.)


def angle_basis(angle, spans, odd):
    """Cardinal cubics reflected with the parity of the material component."""
    x = 2 * spans * np.asarray(angle) / np.pi
    matrix = np.zeros((len(x), spans + 1))
    derivative = np.zeros_like(matrix)
    for k in range(-2, spans + 3):
        distance = x - k
        radius = abs(distance)
        value = (np.maximum(2. - radius, 0.) ** 3 - 4 * np.maximum(1. - radius, 0.) ** 3) / 6
        slope = (-np.maximum(2. - radius, 0.) ** 2 + 4 * np.maximum(1. - radius, 0.) ** 2) * np.sign(distance) / 2
        j = (k % (2 * spans))
        j = min(j, 2 * spans - j)
        if odd and j in (0,spans):
            continue
        sign = -1 if odd and (k < 0 or k > spans) else 1
        matrix[:,j] += sign * value
        derivative[:,j] += sign * slope * 2 * spans / np.pi
    return (matrix[:,1:-1], derivative[:,1:-1]) if odd else (matrix, derivative)


class SmoothChart:
    def __init__(self,sites,spans=20):
        self.spans = spans
        self.knots = np.r_[[0.] * 4, sites[1:-1:4][sites[1:-1:4]<.94], [1.] * 4]
        self.spline = BSpline(self.knots,np.eye(len(self.knots)-4),3)
        n = len(self.knots)-4
        self.transforms=[]
        for axis in (0,1):
            if axis == 0:
                # Odd across the waist. Set the value and second derivative to zero.
                keep = np.r_[1,np.arange(3,n)]
                J=np.eye(n)[:,keep]
                second=self.spline(0.,nu=2)
                J[2,0] = -second[1]/second[2]
            else:
                # Even across the waist. Equate the first two control values.
                J=np.eye(n)[:,1:]
                J[0,0]=1.
            self.transforms.append(J)
        self.coefficients=None

    def rows(self,v,theta,axis):
        a,da=angle_basis(theta,self.spans,axis==1)
        z=self.spline(v) @ self.transforms[axis]
        dz=self.spline(v,nu=1) @ self.transforms[axis]
        chi,dc=cutoff(v)
        return chi[:,None]*z, dc[:,None]*z+chi[:,None]*dz, a, da

    def operators(self,v,theta,axis):
        z,dz,a,da=map(sparse.csr_matrix,self.rows(v,theta,axis))
        return tuple(sparse.kron(l,r,format='csr') for l,r in ((z,a),(dz,a),(z,da)))

    def set(self,coeff):
        self.coefficients=[]
        start=0
        bound=[]
        for axis in (0,1):
            width=self.spans+(1 if axis==0 else -1)
            J=self.transforms[axis]
            size=J.shape[1]*width
            c=MU * coeff[start:start+size].T.reshape(len(coeff.T),J.shape[1],width)
            start+=size
            self.coefficients.append(c)
            radial=np.einsum('kl,tlm->tkm',J,c)
            rad_grad=3*np.diff(radial,axis=1)/(self.knots[4:-1]-self.knots[1:-4])[None,:,None]
            maxval=np.abs(radial).max()
            # Even and odd reflected cardinal splines have controls of absolute value <=maxval.
            # The angular derivative is a convex combination of first differences.
            bound.append(np.max(np.abs(rad_grad))+(1.875/.18+4*self.spans/np.pi)*maxval)
        assert start==len(coeff)
        scale=min(1.,.35/max(max(bound),1.e-30))
        self.coefficients=[scale*c for c in self.coefficients]
        print('COORDINATE_DIFFEO',bound,scale,flush=True)

    def jets(self,v,theta,clock,step):
        t=clock*4
        k=min(283,int(np.floor(t)));a=t-k
        out=[]
        for axis in (0,1):
            c=(1-a)*self.coefficients[axis][k]+a*self.coefficients[axis][k+1]
            z,dz,b,db=self.rows(v,theta,axis)
            out.append([step*((r@c)*s).sum(1) for r,s in ((z,b),(dz,b),(z,db))])
        r,g=out
        return (v+r[0],theta+g[0]),(1+r[1],r[2],g[1],1+g[2])


def prepare_operator(chart,v,theta,Y,L,C):
    scale=(1-v[:,None])*C
    U,V,UU,UV,VV=Y[1]*L,Y[2]*scale,Y[3]*L**2,Y[4]*L*scale,Y[5]*scale**2
    dot=lambda a,b:np.einsum('crp,crp->rp',a,b).ravel()
    e=np.sqrt(dot(U,U));h=dot(U,V)/e;d=np.sqrt(dot(V,V)-h*h)
    W=[]
    for axis in (0,1):
        z,dz,da=chart.operators(v,theta,axis)
        X=U if axis==0 else V
        Xu=UU if axis==0 else UV
        Xv=UV if axis==0 else VV
        row=lambda a,Z:Z.multiply(a[:,None]).tocsr()
        E=2*(row(dot(U,Xu),z)+row(dot(U,X),dz))
        F=row(dot(Xu,V)+dot(U,Xv),z)+row(dot(X,V),dz)+row(dot(U,X),da)
        G=2*(row(dot(V,Xv),z)+row(dot(V,X),da))
        a=row(1/e**2,E)
        b=row(1/(e*d),F)-row(h/d,a)
        c=row(1/d**2,G)-row(h*h/d**2,a)-row(2*h/d,b)
        W.append(sparse.vstack((a,ROOT2*b,c),format='csr'))
    return sparse.hstack(W,format='csr'),e,h,d


def symmetric(data,nr,na):
    fields=data.reshape(3,nr,na,-1)
    sign=np.array([1.,-1.,1.])[:,None,None,None]
    return (.5*(fields+sign*fields[:,:,::-1])).reshape(data.shape)


def spectral(data,limit):
    a,b,c=data.reshape(3,-1,data.shape[-1])
    mean=(a+c)/2;dx=(a-c)/2;dy=b/ROOT2
    norm=np.hypot(dx,dy)
    l=mean-norm;u=mean+norm
    peak=np.maximum(-l,u)
    lc=np.clip(l,-limit,limit);uc=np.clip(u,-limit,limit)
    mc=(uc+lc)/2;fac=(uc-lc)/(2*np.maximum(norm,1.e-30))
    return np.stack((mc+fac*dx,fac*b,mc-fac*dx)).reshape(data.shape),peak


def training_domain(setup):
    s=np.array(setup.sites)
    cells=[(6,50),(93,60),(30,50),(95,55),(99,60),(3,60),(96,55),(99,76),(96,92),(118,50),(97,92),(31,50),(41,58),(46,58),(93,92),(40,60),(94,60),(92,92),(111,58),(103,59),(104,59),(46,22),(66,58)]
    left=set(np.linspace(0,np.pi/4,46))
    v=set(s[:-1])
    for j,k in cells:
        v.add(.5*(s[k]+s[k+1]))
        left.add((j+.5)*np.pi/480)
    left.add((6+(1-.306890212)/2)*np.pi/480)
    v.add(s[50]+.103048978*(s[51]-s[50]))
    ang=np.array(sorted(left))
    ph=np.r_[ang,np.pi/2-ang[-2::-1]]
    raw=geometry.Nodes.__init__
    b=textwrap.dedent(inspect.getsource(raw))
    marker='self.phi=phi=np.linspace(0.,np.pi/2,st["az"]+1)'
    assert b.count(marker)==1
    ns=dict(raw.__globals__,angles=ph)
    exec(b.replace(marker,'self.phi=phi=angles.copy()'),ns)
    geometry.Nodes.__init__=ns['__init__']
    try:
        D=Domain(setup,np.r_[np.array(sorted(v)),1.],len(ph)-1,1)
    finally:
        geometry.Nodes.__init__=raw
    return D,cells


def solve(D,trace,chart):
    A,e,b,d=prepare_operator(chart,D.N.v,D.N.phi,trace[-1],D.N.L,D.N.C)
    nr=len(D.N.v);na=len(D.N.phi);nt=len(trace);n=nr*na
    raw=np.empty((3*n,nt))
    for t,Y in enumerate(trace):
        U=Y[1].reshape(3,n)*D.N.L
        V=(Y[2]*((1-D.N.v[:,None])*D.N.C)).reshape(3,n)
        P=U/e;Q=(V-P*b)/d
        raw[:,t]=np.r_[np.einsum('cn,cn->n',P,P)-1,ROOT2*np.einsum('cn,cn->n',P,Q),np.einsum('cn,cn->n',Q,Q)-1]/MU
    weight=np.ones(n)
    Id=np.arange(0,285,8)
    clocks=np.unique(np.r_[Id,4*np.array([1,5,12,13,20,21,26,35,39,43,44,45,46,47,49,52,55,57,59,68]),86,186,284]).astype(int)
    rho=raw[:,clocks]
    rs=rho.reshape(3,nr,na,-1)
    exchange=(rs[:,:,::-1]*np.array([1,-1,1])[:,None,None,None]).reshape(rho.shape)
    H=(np.maximum(rho.max(1),exchange.max(1))+np.minimum(rho.min(1),exchange.min(1)))[:,None]/2
    # The center field is constrained by the exchange, while both material coordinates
    # are allowed to vary independently at each selected time.
    H=symmetric(H,nr,na)
    dual=np.zeros_like(rho)
    Z,_=spectral(rho-H,70.)
    best=None
    for it in range(28):
        if it in (0,7,15):
            ws=np.sqrt(np.tile(weight,3))
            Aw=A.multiply(ws[:,None]).tocsr()
            M=(Aw.T@Aw).tocsc()
            diag=np.maximum(M.diagonal(),1.)
            fact=splu(M+sparse.diags(3.e-5*diag,format='csc'))
        rhs=Z-dual-rho+H
        W=fact.solve(Aw.T@(ws[:,None]*rhs))
        W[:,-1]=0.
        B=rho+A@W
        H=symmetric((B-Z+dual).mean(1)[:,None],nr,na)
        residual=B-H
        Z,peak=spectral(residual,70.)
        dual+=residual-Z
        value=float(peak.max())
        if best is None or value<best[0]:
            best=(value,W.copy())
        if it in (6,14):
            peakfield=peak.max(1)
            weight=np.minimum(100.,1.+(np.maximum(peakfield-65.,0.)/4.)**3)
            weight=.5*(weight.reshape(nr,na)+weight.reshape(nr,na)[:,::-1]).ravel()
        print('PULLBACK_FIT',it,value,float(np.quantile(peak,.999)),best[0],flush=True)
    W=best[1]
    mins=np.arange(nt)
    table=np.array([np.interp(mins,clocks,row) for row in W])
    chart.set(table)
    return best[0],clocks.tolist()


def main():
    cfg,af = [json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
    setup = Files(cfg,af); plan=[]
    for name in sys.argv[3:6]:plan.extend(json.loads(Path(name).read_text()))
    raw=np.load('lifted-pressure.npz',allow_pickle=False)['x']
    assert hashlib.sha256(raw.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
    x=np.zeros((143,raw.shape[1])); x[::2]=raw; x[1::2]=.5*(raw[:-1]+raw[1:])
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    ids=sorted(set(ids+[(i+j)//2 for i,j in zip(ids,ids[1:]) if j-i>2]))
    old=dict(knots=[setup.sites[i] for i in ids],angular=40)
    records=None
    if Path('belt-quartic.npz').is_file():
        from r940_recover_all_eleven_quartic_footprints_and_enumerate_dominant_actual_material_pressure_directions import restore
        x=np.load('belt-quartic.npz',allow_pickle=False)['x']
        assert x.shape==(285,5649)
        assert hashlib.sha256(x.astype('<f8').tobytes()).hexdigest()=='214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe'
        records=restore()
        assert len(records)==11 and sum(map(len,records.values()))==68
    D,cells=training_domain(setup)
    trace=stored(D,old,plan,x,records,4,6,'two-coordinate-training.npy')
    chart=SmoothChart(np.array(setup.sites))
    best,clocks=solve(D,trace,chart)
    np.savez_compressed('full-chart-controls.npz',radial=chart.coefficients[0],angular=chart.coefficients[1],
                        knots=chart.knots,spans=chart.spans)
    del trace
    Path('two-coordinate-training.npy').unlink()
    sites=np.asarray(setup.sites)
    points=[(sites[50]+.103048978*(sites[51]-sites[50]),(6+.5*(1-.306890212))*np.pi/480)]
    for j,k in cells:
        points.append((.5*(sites[k]+sites[k+1]),(j+.5)*np.pi/480))
    for j,k in ((35,72),(45,46),(96,51),(5,51),(93,59),(111,75),(2,49),(7,50),(96,56)):
        points.append((.37*sites[k]+.63*sites[k+1],(j+.62)*np.pi/480))
    results=screen(setup,old,plan,x,records,chart,points)
    Path('full-chart-price.json').write_text(json.dumps(dict(linear=best,clocks=clocks,actual=results),default=float))


if __name__=='__main__':
    main()

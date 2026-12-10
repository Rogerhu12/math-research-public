"""A moving immersion and a nonradial material metric on the signed sphere.

The angle used by the spatial basis has advanced by tau. The spatial law
uses one or more harmonics in psi=2*tau. The target translates exactly in this frame.
"""
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import splu
from scipy.interpolate import BSpline
import hashlib,json,sys,time
from pathlib import Path
import r940_put_an_open_circular_sweep_in_the_actual_tilted_two_lid_seam_with_analytic_spatial_second_derivatives as seat
from r940_put_an_open_circular_sweep_in_the_actual_tilted_two_lid_seam_with_analytic_spatial_second_derivatives import piece,norm,weighted,disk,both,W,Smooth,Rim,log
from r940_join_the_alternating_flat_screw_strip_to_two_true_poles_and_solve_the_signed_closed_metric_in_physical_positions import proj,hits
pi=np.pi
order=seat.order

def angular(x,num,left,right):
    B=BSpline.basis_element(np.arange(-2.,3.),extrapolate=False)
    first=1 if left<0 else 0
    last=num-1 if right<0 else num
    grid=num*x/2
    result=[]
    for der in range(3):
        v=np.zeros((len(x),last-first+1))
        for j in range(-1,num+2):
            k=-j if j<0 else 2*num-j if j>num else j
            if not first<=k<=last:continue
            s=left if j<0 else right if j>num else 1.
            v[:,k-first]+=s*(num/2)**der*np.nan_to_num(B(grid-j,der))
        result.append(sp.csr_matrix(v))
    return result

def step(t):
    return np.logaddexp(t,0.),np.exp(-np.logaddexp(-t,0.))

def symnorm(a,b,c):
    return .5*(abs(a+c)+np.hypot(a-c,2*b))

def focal(jets,r):
    X,X1,X2,H11,H12,H22=jets
    e=norm(X1)
    U=X1/e[:,None];b=proj(X2,U);w=X2-b[:,None]*U
    k=norm(w)
    if min(e.min(),k.min())<1.e-9:raise ValueError("singular")
    V=w/k[:,None]
    N=np.cross(U,V)
    a=1/e;j=-b/(e*k);d=1/k
    p,q,s=[-r*proj(N,z) for z in (H11,H12,H22)]
    m=p*a*a;h=a*(p*j+q*d);n=p*j*j+2*q*j*d+s*d*d
    t=np.arctan2(2*h,m-n)/2
    top=(m+n+np.hypot(m-n,2*h))*.5
    dx=a[:,None]*U+j[:,None]*V
    dy=d[:,None]*V
    return N,top,m+n-top,t,a,j,d,dx,dy

class Chart:
    def __init__(self,cfg,rim,initial,y,ix):
        self.cfg=cfg;self.rim=rim;self.y=y;self.ix=ix
        self.n=n=len(y)*len(ix);self.side=rim.h
        fixed=seat.Grid(rim,rim.cfg,y,ix,False)
        self.origin,self.J,self.D=fixed.jets(initial)
        self.height=initial[0]
        self.travel=cfg['pole_path'][0 if self.side==1 else 1]
        self.shift=np.zeros_like(self.origin)
        # Keep both time harmonics exactly zero on the whole protected band.
        start=cfg['moving_start']
        for j,k in [(0,0),(1,2),(2,5)]:
            q=np.clip((1-y)/(1-start),0.,1.)
            self.shift[k,:,2]=self.travel*(-1/(1-start))**j*np.repeat(piece(q,0,j),len(ix))
        self.pole=initial[:3]
        del fixed
        x=ix*8./rim.n
        self.phi=np.tile(W*x,len(y))
        # Zero through second order at both boundaries. Suppress all moving
        # controls and metric changes in an open radial neighborhood of the seat.
        r=np.asarray(cfg['freedom'])
        spline=BSpline(np.r_[[r[0]]*5,r,[1.]*5],np.eye(len(r)+4)[:,3:-3],5)
        S=lambda t,j=0:spline(np.maximum(t,r[0]),j)
        self.BB=sp.csr_matrix(S(y).repeat(len(x),axis=0))
        self.k=S(y).shape[1]
        # The stationary position may change on the complement of the seat,
        # right up to the seam. Refine these coefficients, too, in any limit.
        rr=np.asarray(cfg['stationary'])
        raw=BSpline(np.r_[[0.]*5,rr,[1.]*5],np.eye(len(rr)+4)[:,3:-3],5)
        z=np.clip((y*rim.cfg['scale']-cfg['depth'])/cfg['exit'],0.,1.)
        h=np.clip(((1.-x)*rim.j-cfg['inside'])/cfg['taper'],0.,1.)
        rest=-np.stack([np.outer(piece(z,0,j)*(rim.cfg['scale']/cfg['exit'])**j,
                         piece(h,0,i)*(-rim.j/cfg['taper'])**i).ravel() for i,j in order])
        rest[0]+=1.
        self.ops=[];self.sizes=[]
        self.H=cfg['harmonics']
        for mode,sign in enumerate([1]+[1,-1]*self.H):
            group=[]
            for left,right in [(1,-1),(-1,1),(1,1)]:
                u=angular(x,cfg["controls"],sign*left,sign*right)
                P=raw if mode==0 else S
                jets=[sp.kron(sp.csr_matrix(P(y,j)),u[i],format="csr") for i,j in order]
                if mode==0:jets=seat.multiply(jets,rest)
                group.append(jets)
            self.ops.append(group)
        self.fields=self.ops
        self.sizes=[A[0].shape[1] for mode in self.fields for A in mode]
        self.ng=(2+6*self.H)*self.k
        self.total=self.ng+sum(self.sizes)
    def terms(self,x):
        # target coefficients in the order (11-0,22-0,11-1,12-1,22-1,11-2,12-2,22-2)
        beta=self.BB@x[:self.ng].reshape(2+6*self.H,-1).T
        ptr=self.ng;motion=[]
        for fields in self.fields:
            T=np.zeros_like(self.origin)
            for a,ops in enumerate(fields):
                N=ops[0].shape[1]
                for j,m in enumerate(ops):T[j,:,a]=m@x[ptr:ptr+N]
                ptr+=N
            motion.append(T)
        motion[0]+=self.origin;motion[1]+=self.shift
        return beta,motion
    def target(self,beta,psi):
        u=2*self.phi-psi
        w=beta.T
        e=1+w[0];h=np.zeros_like(e);g=1+w[1];cs=[]
        for k in range(1,2*self.H+1):
            a=np.cos(k*u);b=np.sin(k*u)
            e+=w[3*k-1]*a;h+=w[3*k]*b;g+=w[3*k+1]*a
            cs.append((a,b))
        return e,h,g,cs
    def amps(self,psi):
        return [1.]+[a for k in range(1,self.H+1) for a in (np.cos(k*psi),np.sin(k*psi))]
    def sample(self,terms,psi):
        b,T=terms
        return sum(w*p for w,p in zip(self.amps(psi),T)),self.target(b,psi)
    def assemble(self,z,d,psi,cs):
        zero=sp.csr_matrix(self.BB.shape)
        if d is None:parts=[sp.csr_matrix((self.n,self.ng))]
        else:
            u,v,w=d
            scalars=[u,w]
            for a,b in cs:
                scalars.extend([v0*q if v0 is not None else None for v0,q in ((u,a),(v,b),(w,a))])
            parts=[weighted(self.BB,g) if g is not None else zero for g in scalars]
        for group,amp in zip(self.fields,self.amps(psi)):
            for j,ops in enumerate(group):
                if abs(amp)<1.e-14:
                    parts.append(sp.csr_matrix(ops[0].shape));continue
                parts.append(sum(weighted(ops[k],amp*co[:,j]) for k,co in z.items()))
        M=sp.hstack(parts,format="csr");M.eliminate_zeros()
        return M

    def residual(self,terms,psi,jac=False):
        cfg=self.cfg
        jets,(g,h,j,cs)=self.sample(terms,psi)
        X,X1,X2,H11,H12,H22=jets
        J=self.J;D=self.D;r=cfg['R']
        U=X1/J[:,None];V=X2/D[:,None]
        E=proj(U,U)-g;F=proj(U,V)-h;G=proj(V,V)-j
        if np.min(g+j-np.hypot(g-j,2*h))<1.:raise ValueError('metric')
        N,top,bot,t,a,b,d,dx,dy=focal(jets,r)
        cost=0.;adj=0.;normal=0.
        def add(v,Z,U0=None,scale=None):
            nonlocal cost,adj,normal
            cost+=float(v@v)
            if jac:
                q=self.assemble(Z,U0,psi,cs)
                if scale is not None:q=weighted(q,scale)
                adj=adj+q.T@v
                normal=normal+(q.T@q)
        wt=cfg["metric"]
        o=-np.ones(self.n)
        add(wt*E,{1:(2/J)[:,None]*U},(o,None,None),-wt*o)
        add(wt*np.sqrt(2.)*F,{1:V/J[:,None],2:U/D[:,None]},(None,o,None),-np.sqrt(2.)*wt*o)
        add(wt*G,{2:(2/D)[:,None]*V},(None,None,o),-wt*o)
        if cfg['extra']>0:
            th=.5*np.arctan2(2*F,E-G)
            for sign in (1,-1):
                p,q=np.cos(th),np.sin(th)
                if sign<0:p,q=-q,p
                Z=p[:,None]*U+q[:,None]*V
                val=p*p*E+2*p*q*F+q*q*G
                val,fac=step((sign*val-cfg['limit'])/.004)
                add(cfg['extra']*.004*val,{1:(2*p/J)[:,None]*Z,2:(2*q/D)[:,None]*Z},
                    (-p*p,-2*p*q,-q*q),sign*cfg['extra']*fac)
        for sign,k in [(1,top),(-1,bot)]:
            p,q=np.cos(t),np.sin(t)
            if sign<0:p,q=-q,p
            f=p*a+q*b;z=q*d
            T=X1*f[:,None]+X2*z[:,None]
            H=H11*(f*f)[:,None]+H12*(2*f*z)[:,None]+H22*(z*z)[:,None]
            val,fac=step((sign*k-cfg['focus'])/.011)
            add(cfg['bend']*.011*val,{1:(r*proj(H,dx))[:,None]*N-(2*k*f)[:,None]*T,
                2:(r*proj(H,dy))[:,None]*N-(2*k*z)[:,None]*T,
                3:-r*(f*f)[:,None]*N,4:-r*(2*f*z)[:,None]*N,5:-r*(z*z)[:,None]*N},
                scale=sign*cfg['bend']*fac)
        flow=proj(X,N)
        val,fac=step((cfg['flow']-flow)/.008)
        add(cfg['star']*.008*val,{0:N,1:-proj(X,dx)[:,None]*N,2:-proj(X,dy)[:,None]*N},
                 scale=-cfg['star']*fac)
        # Only the initial diameter normalizes all phases. Use the circumscribed
        # sphere at the initial time and relax it later.
        rad=norm(X)
        target=cfg['radius']+cfg['later']*(1.-np.cos(psi))
        val,fac=step((rad-target)/.003)
        add(cfg['outer']*.003*val,{0:X/rad[:,None]},scale=cfg['outer']*fac)
        return cost,adj,normal
    def objective(self,x,jac=False):
        fc=0.;ad=0.;H=0.;cfg=self.cfg
        terms=self.terms(x);m=cfg["times"]
        for psi in np.arange(m)*(2*pi/m):
            f,g,Q=self.residual(terms,psi,jac)
            fc+=f/m
            if jac:
                ad=ad+g/m;H=H+Q/m
                del Q
        coeff=np.r_[np.full(self.ng,cfg["regular_g"]),np.full(self.total-self.ng,cfg["regular_x"])]
        weight=self.n*coeff**2
        fc+=float(weight@(x*x))
        if jac:return fc,ad+weight*x,(H+sp.diags(weight)).tocsc()
        return fc
    def summary(self,x,m,geometry=True):
        terms=self.terms(x)
        entries={k:[-1.] for k in ['spec','defect','target','focus','radius','initial','negative_flow']}
        def record(key,v,psi):
            q=int(v.argmax())
            if entries[key][0]<v[q]:
                i,j=divmod(q,len(self.ix))
                entries[key]=[float(v[q]),float(self.y[i]),float(self.phi[j]),float(psi)]
        for k in range(m):
            psi=2*pi*k/m
            jets,(a,b,c,_)=self.sample(terms,psi)
            X,X1,X2=jets[:3]
            U=X1/self.J[:,None];V=X2/self.D[:,None]
            g=proj(U,U)-a;h=proj(U,V)-b;j=proj(V,V)-c
            record("target",symnorm(a-1,b,c-1),psi)
            record("defect",symnorm(g,h,j),psi)
            det=a*c-b*b
            if det.min()<=0 or a.min()<=0:raise ValueError('lost SPD')
            tr=(g*c+j*a-2*h*b)/det
            record("spec",.5*abs(tr)+np.sqrt(np.maximum(0.,.25*tr*tr-(g*j-h*h)/det)),psi)
            if geometry:
                N,hi,lo=focal(jets,self.cfg["R"])[:3]
                record('focus',np.maximum(hi,-lo),psi)
                record('radius',norm(X),psi)
                record('negative_flow',-proj(X,N),psi)
                if k==0:record('initial',norm(X),psi)
        return entries

def minimize(obj,x):
    cfg=obj.cfg;mu=cfg['mu'];start=time.monotonic()
    for i in range(cfg["steps"]):
        fc,g,H=obj.objective(x,True)
        if not i:
            d=np.random.default_rng(8419).normal(size=len(x))
            d/=np.linalg.norm(d)
            h=2.e-7
            fd=(obj.objective(x+h*d)-obj.objective(x-h*d))/(4*h)
            log("TIME_JACOBIAN",fd=float(fd),ad=float(g@d),columns=len(x),nnz=H.nnz)
        diag=np.maximum(H.diagonal(),obj.n*1.e-5)
        accepted=False
        for trial in range(6):
            v=splu(H+sp.diags(mu*diag,format="csc"),permc_spec="MMD_AT_PLUS_A",diag_pivot_thresh=0.).solve(-g)
            for j in range(9):
                alpha=.5**j
                t=x+alpha*v
                try:c=obj.objective(t)
                except ValueError:continue
                if c<fc:
                    u=v*alpha
                    ratio=(fc-c)/max(1.e-18,-(2*g+H@u)@u)
                    mu=max(1.e-8,mu*(.46 if ratio>.73 else 1.08 if ratio>.22 else 4.8))
                    accepted=True;break
            if accepted:break
            mu*=9.
        if not accepted:break
        x=t
        if not i or i%6==5 or i==cfg['steps']-1:
            log('TIME_STEP',step=i+1,seconds=time.monotonic()-start,rms=(c/obj.n)**.5,mu=mu,
                alpha=alpha,**obj.summary(x,8))
        del H
    return x

def holdout(rim,cfg,initial,x):
    n=rim.n;m=cfg['check_times']
    r=np.unique(np.r_[cfg['knots'],cfg['freedom']])
    y=disk.hits(r,[.032,.179,.369,.55,.739,.928])
    y=np.unique(np.r_[y,np.geomspace(2.e-6,.006,9),1.-np.geomspace(2.e-5,.012,8)])
    report={};points=0
    for k,yy in enumerate(np.array_split(y,14)):
        ix=np.unique(np.r_[0,n//4,np.arange((k*5+3)%16,n//4,16),np.arange(0,n//80,3),
                n//4-np.arange(0,n//120,3)])
        o=Chart(cfg,rim,initial,yy,ix)
        points+=o.n
        q=o.summary(x,m)
        for tag,v in q.items():
            if tag not in report or report[tag][0]<v[0]:report[tag]=v
        del o
    h=2*(cfg["harmonics"]*pi/m)**2
    u=report['target'][0]/(1-h)
    if u<1 and h*(1+u)<1-u:
        report["time_bound"]=report['spec'][0]/(1-h*(1+u)/(1-u))
    report["sites"]=points
    report["times"]=m
    return report

def geometry(cfg,rims,initial,x):
    n=cfg['nodes']
    y=np.linspace(.00002,.99998,28)
    ix=np.rint(np.linspace(0,n//4,23)).astype(int)
    grids=[Chart(cfg,r,t,y,ix) for r,t in zip(rims,initial)]
    terms=[o.terms(v) for o,v in zip(grids,x)]
    rows=[]
    for phase in np.linspace(0.,pi,cfg["contacts"]):
        zones=[]
        for o,t in zip(grids,terms):
            P=[];M=[]
            for s in (1,-1):
                jets,_=o.sample(t,s*phase)
                X=jets[0];N=focal(jets,cfg['R'])[0]
                for sign in (1,-1):
                    w=np.array([sign,sign*s,o.side])
                    P.append(X*w);M.append(N*w)
            P.append([[0.,0.,o.side*(o.height+o.travel*np.cos(phase))]])
            M.append([[0.,0.,o.side]])
            for flip in [[1,1,o.side],[1,-1,o.side],[-1,1,o.side],[-1,-1,o.side]]:
                P.append(o.rim.X[::64]*flip);M.append(o.rim.N[::64]*flip)
            zones.append((np.vstack(P),np.vstack(M)))
        a=both.pairs(zones,[[1,1,1]])
        rows.append(dict(psi=float(phase),diameter=max(t["diameter"] for t in a),
            radii=[t["contact"] for t in a]))
    return rows

def volumes(cfg,rims,initial,x):
    n=cfg['nodes']
    intervals=np.unique(np.r_[cfg['knots'],cfg['freedom']])
    z,w=np.polynomial.legendre.leggauss(5)
    h=np.diff(intervals)
    y=(intervals[:-1,None]+.5*h[:,None]*(1+z)).ravel()
    ww=(.5*h[:,None]*w).ravel()
    ix=np.arange(8,n//4,16)
    v=np.zeros(17)
    for r,p,b in zip(rims,initial,x):
        for group in np.array_split(np.arange(len(y)),10):
            o=Chart(cfg,r,p,y[group],ix)
            terms=o.terms(b)
            for j,a in enumerate(np.linspace(0.,pi,len(v))):
                for sign in [1.,-1.]:
                    X,X1,X2=o.sample(terms,sign*a)[0][:3]
                    f=proj(X,np.cross(X1,X2)).reshape(len(group),-1)
                    v[j]+=4*(ww[group]@f.mean(axis=1))/3
    return v.tolist()

# Time enclosures on fixed moving-coordinate sites, with ordinary floating-point
# extrema. Angular endpoints are included once when reflecting a sector.
from scipy.spatial.distance import cdist

def spread(s,S,d,m):
    h=(d*np.pi/m)**2/4.
    upper=S/(1.-h)
    lower=s-h*upper
    with np.errstate(divide='ignore',invalid='ignore'):
        return np.where(lower>0,upper/lower,np.inf)

def tube(cfg,rims,initial,x):
    n=cfg['nodes']
    y=np.r_[.00092,.00178,.00242,.007,.024,.052,.1,.145,.202,.266,.338,.426,.522,.614,.698,.777,.856,.917,.966,.99]
    ix=np.rint(np.linspace(0,n//4,cfg['tube_angles']+1)).astype(int)
    grids=[Chart(cfg,r,t,y,ix) for r,t in zip(rims,initial)]
    terms=[o.terms(v) for o,v in zip(grids,x)]
    m=cfg["tube_time"];r=cfg["R"]
    # A pi shift is represented by flipping both horizontal signs. The other
    # pair of quadrants have phase -psi in the intrinsic computation.
    def frame(psi):
        P=[];M=[];G=[]
        for o,t in zip(grids,terms):
            sel=np.arange(o.n).reshape(len(y),-1)
            for s in (1,-1):
                u=o.sample(t,s*psi)[0]
                z=u[0]
                N,hi,lo=focal(u,r)[:3]
                A=u[1]/o.J[:,None];B=u[2]/o.D[:,None]
                e=proj(A,A);f=proj(A,B);g=proj(B,B)
                j=.5*(e+g+np.hypot(e-g,2*f))
                h=np.maximum(hi,-lo)
                q=np.column_stack([e+g-j,j,e*g-f*f,h])
                pick=(sel[:,:-1] if s==1 else sel[:,1:]).ravel()
                for sign in (1,-1):
                    flip=np.array([sign,sign*s,o.side])
                    P.append(z[pick]*flip);M.append(N[pick]*flip);G.append(q[pick])
            P.append([[0.,0.,o.side*(o.height+o.travel*np.cos(psi))]])
            M.append([[0.,0.,o.side]])
            G.append([[1.,1.,1.,float(r*abs(o.pole[1:3]).max())]])
        # Rim normals and positions independent of psi in the moving chart.
        o=grids[0];k=np.rint(np.linspace(0,n//4,2*cfg['tube_angles']+1)).astype(int)
        for s in (1,-1):
            pick=k[:-1] if s==1 else k[1:]
            for sign in (1,-1):
                flip=[sign,sign*s,1]
                P.append(o.rim.X[pick]*flip);M.append(o.rim.N[pick]*flip)
                edge=o.rim.src.at(pick*(2*pi/n),K=cfg['profiles'][0]['start_K'])
                cc,aa,mm=[edge[t] for t in ('k','n','m')]
                ratio=r*symnorm(cc,mm,aa)
                G.append(np.column_stack([np.ones((len(pick),3)),ratio]))
        return np.vstack(P),np.vstack(M),np.vstack(G)
    for i in range(m):
        P,M,H=frame(i*2*np.pi/m)
        d=cdist(P,P,'sqeuclidean')
        np.fill_diagonal(d,1.)
        w=M@P.T
        w-=proj(M,P)[:,None];np.fill_diagonal(w,0.)
        w=np.abs(w)*(2*r)/np.maximum(d,1.e-30)
        if not i:
            ini=float(d.max()**.5);q=w;u=H;v=H.copy();a=d;b=d.copy()
        else:
            np.maximum(w,q,out=q)
            np.minimum(d,a,out=a);np.maximum(d,b,out=b)
            np.minimum(H,u,out=u);np.maximum(H,v,out=v)
    np.fill_diagonal(a,1.);np.fill_diagonal(b,1.)
    d0=cfg["harmonics"]
    rho=spread(u[:,2],v[:,2],4*d0,m)
    rate=spread(u[:,0],v[:,1],2*d0,m)
    ratio=spread(a,b,2*d0,m)
    h=(8*d0*pi/m)**2/4.
    def enclosure(w,k):
        active=1.-h*k
        return None if active.min()<=0 else float((w/np.sqrt(active)).max())
    return dict(spatial=len(P),phases=m,initial=ini,minimum_chord=float(np.sqrt(a.min())),
                focal=float(v[:,3].max()),pair=float(q.max()),
                focal_all=enclosure(v[:,3],rho*rate**2),pair_all=enclosure(q,rho[:,None]*ratio**2))

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    parent=cfg['sources'][0]
    assert hashlib.sha256(Path(parent['input']).read_bytes()).hexdigest()==parent['sha']
    data=np.load(parent['input'],allow_pickle=False)
    assert np.array_equal(data['knots'],cfg['knots']) and int(data['na'])==cfg['na']
    if 'tilt' in data:
        initial=np.split(data['x'],2);Smooth.current=float(data['tilt'])
    else:
        initial=np.split(data['x'][:-1],2);Smooth.current=float(data['x'][-1])
    disk.Source=Smooth
    rims=[Rim(dict(s,**{k:v for k,v in cfg.items() if k!='profiles'})) for s in cfg["profiles"]]
    x=[None,None];n=cfg['nodes'];reports=[];old_ng=[0,0]
    for k,level in enumerate(cfg['schedule']):
        cfg.update(level)
        rows=[]
        for j,r in enumerate(rims):
            ix=np.unique(np.r_[np.rint(np.linspace(0,n//4,cfg['angles']+1)),
                    np.rint(np.asarray(cfg['xs'])*n/8)]).astype(int)
            y=np.unique(np.r_[hits(np.asarray(cfg["freedom"]),cfg['off']),cfg['ys']])
            o=Chart(cfg,r,initial[j],y,ix)
            if x[j] is None:x[j]=np.zeros(o.total)
            elif len(x[j])<o.total:
                q=np.zeros(o.total);k0=old_ng[j]
                q[:k0]=x[j][:k0];q[o.ng:o.ng+len(x[j])-k0]=x[j][k0:]
                x[j]=q
            old_ng[j]=o.ng
            test=seat.verify(r,r.cfg,initial[j])
            assert test['spec'][0]<5.e-8
            log("SWEEP_CHECK",stage=k,side=j,relative=test["spec"][0])
            log("START_MOTION",stage=k,side=j,total=o.total,before=o.summary(x[j],8))
            x[j]=minimize(o,x[j])
            log("MOTION_FIT",stage=k,side=j,fit=o.summary(x[j],16))
            del o
            report=holdout(r,cfg,initial[j],x[j])
            for key in ("spec","focus","initial"):
                _,a,b,_=report[key]
                cfg["ys"].append(a);cfg["xs"].append(b/W)
            log("MOVING_CHART",stage=k,side=j,independent=report)
            rows.append(report)
        output=dest/f"physical-motion-{k}.npz"
        np.savez_compressed(output,north=x[0],south=x[1],tilt=Smooth.current,
            initial=np.concatenate(initial),knots=cfg["knots"],freedom=cfg['freedom'],harmonics=cfg['harmonics'])
        sha=hashlib.sha256(output.read_bytes()).hexdigest()
        log("MOTION_SHA",stage=k,sha=sha)
        g=geometry(cfg,rims,initial,x)
        v=volumes(cfg,rims,initial,x)
        test=tube(cfg,rims,initial,x)
        row=dict(stage=k,sha=sha,geometry=g,volumes=v,charts=rows,tube=test)
        log("MOVING_BODY",**row)
        reports.append(row)
        (dest/'physical-motion.json').write_text(json.dumps(reports,indent=2))
if __name__=='__main__':main()

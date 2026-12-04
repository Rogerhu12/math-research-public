"""One coherent full Cartesian bridge from convex support centers, with exact saved hard collars."""
import hashlib,json,sys,time
from pathlib import Path
from math import factorial
import numpy as np
from scipy.interpolate import BPoly
from scipy.special import ellipeinc,logsumexp
from r938_continue_the_complete_native_shoulder_spectrum_and_evaluate_all_mixed_ruling_jets_at_original_labels import NativeRuling,jet,mul,power,log

TAU=2*np.pi
ORD=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
def dot(a,b):return np.sum(a*b,axis=-1)
def norm(a):return np.linalg.norm(a,axis=-1)
def plain(a):
    if isinstance(a,np.ndarray):return a.tolist()
    if isinstance(a,np.generic):return a.item()
    if isinstance(a,dict):return {k:plain(v) for k,v in a.items()}
    if isinstance(a,(list,tuple)):return [plain(v) for v in a]
    return a
def info(p):
    with p.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
    return dict(name=p.name,bytes=p.stat().st_size,sha256=h)
def exp(A):
    a=A[0,0];D=A.copy();D[0,0]=0;term=jet(np.ones_like(a));out=term.copy()
    for k in range(1,5):term=mul(term,D)/k;out+=term
    return np.exp(a)*out
def sin(A):return exp(1j*A).imag
def cos(A):return exp(1j*A).real
def elliptic_height(Z,h):
    z=Z[0,0];m=h*h;q=np.sqrt((1-m*z*z)/(1-z*z))
    L=z/(1-z*z)-m*z/(1-m*z*z)
    L1=(1+z*z)/(1-z*z)**2-m*(1+m*z*z)/(1-m*z*z)**2
    L2=2*z*(3+z*z)/(1-z*z)**3-2*m*m*z*(3+m*z*z)/(1-m*z*z)**3
    derivatives=[ellipeinc(np.arcsin(z),m),q,q*L,q*(L*L+L1),q*(L**3+3*L*L1+L2)]
    D=Z.copy();D[0,0]=0;term=jet(np.ones_like(z));out=jet(derivatives[0])
    for k in range(1,5):term=mul(term,D);out+=derivatives[k]*term/factorial(k)
    return out
def core_nine(par,s,u):
    S,h,H,alpha=[par[k] for k in ('S','h','H','alpha')]
    A=jet(np.zeros_like(u)+alpha-s/S);A[1,0]=-1/S
    U=jet(u);U[0,1]=1
    sa,ca=sin(A),cos(A);z=mul(sa,sin(U));d=power(jet(np.ones_like(u))-mul(z,z),.5)
    phase=log(ca+1j*mul(sa,cos(U))).imag/h
    X=S*h*mul(d,sin(phase));Y=S*elliptic_height(z,h);Z=jet(np.zeros_like(u)+H)+S*h*(mul(d,cos(phase))-jet(np.ones_like(u)))
    factors=np.array([1,1,2])
    return np.stack((X,Y,Z),axis=-1)*factors[:,None,None,None]*factors[None,:,None,None]
def unit_jet(q,qt,qtt):
    h=norm(q)
    if h.min()<1e-8:raise ArithmeticError('The full normal interpolation crosses zero')
    n=q/h[:,None];ht=dot(n,qt);nt=(qt-n*ht[:,None])/h[:,None]
    htt=dot(n,qtt)+h*dot(nt,nt)
    ntt=(qtt-n*htt[:,None]-2*nt*ht[:,None])/h[:,None]
    return n,nt,ntt
def cutoff(s,width):
    z=np.asarray(s)/width;inside=(z>0)&(z<1);x=np.clip(z,0,1)
    c=1-x**3*(10-15*x+6*x*x)
    d=np.where(inside,-30*x*x*(1-x)**2/width,0.)
    dd=np.where(inside,-60*x*(1-x)*(1-2*x)/width**2,0.)
    return c,d,dd
def cardinal(t,width,side):
    sign=1 if side==0 else -1;c,d,dd=cutoff(sign*t,width);d*=sign
    return np.array([[c,t*c,t*t*c/2],[d,c+t*d,t*c+t*t*d/2],
        [dd,2*d+t*dd,c+2*t*d+t*t*dd/2]])
def coefficients(values):
    n=values.shape[-2];c=np.fft.rfft(values,axis=-2)/n;c[...,1:-1,:]*=2
    return c
class Ports:
    def __init__(self,state,par,L,distance):
        with np.load(state,allow_pickle=False) as d:self.left=NativeRuling.restore(d)
        self.par=par;self.L=L;self.distance=distance;self.cache={}
    def nine(self,side,u,offset=0.):
        key=(side,float(offset),hashlib.sha256(np.asarray(u).tobytes()).hexdigest())
        if key not in self.cache:self.cache[key]=self.left.rectangle(self.distance+offset,u)[0] if side==0 else core_nine(self.par,offset,u)
        return self.cache[key]
class Rim:
    def __init__(self,ports,side,u,offset):
        W=ports.nine(side,u);X,T,U,A,M,D=[W[i,j] for i,j in ORD]
        self.X,self.T,self.U,self.A,self.M,self.D=X,T,U,A,M,D
        cross=np.cross(U,T);N=cross/norm(cross)[:,None]
        cross_u=np.cross(D,T)+np.cross(U,M)
        Nu=(cross_u-N*dot(N,cross_u)[:,None])/norm(cross)[:,None]
        e=U/norm(U)[:,None];shift=dot(T,e);a=norm(T-shift[:,None]*e);hu=norm(U)
        n=-(dot(A,N)-2*shift/hu*dot(M,N)+(shift/hu)**2*dot(D,N))/a**2
        m=-(dot(M,N)-shift/hu*dot(D,N))/(a*hu);ell=-dot(D,N)/hu**2
        self.N=N;self.Aaux=A-offset*N
        self.Aaux_u=W[2,1]-offset*Nu;self.normal=self.normal_at(0.)
        self.report=dict(original_curvature_min=float(np.min((n+ell)/2-np.hypot((n-ell)/2,m))),
            original_curvature_max=float(np.max((n+ell)/2+np.hypot((n-ell)/2,m))),
            auxiliary_radial_acceleration=offset,
            auxiliary_curvature_max=float(np.max((n+ell+offset/a**2)/2+np.hypot((n+offset/a**2-ell)/2,m))))
    def sample(self,t):return self.X+t*self.T+.5*t*t*self.Aaux
    def normal_at(self,t):
        U=self.U+t*self.M+.5*t*t*self.Aaux_u;T=self.T+t*self.Aaux;Ut=self.M+t*self.Aaux_u
        q=np.cross(U,T);qt=np.cross(Ut,T)+np.cross(U,self.Aaux)
        qtt=np.cross(self.Aaux_u,T)+2*np.cross(Ut,self.Aaux)
        return unit_jet(q,qt,qtt)
class Support:
    def __init__(self,ports,u,cfg,temperature,previous=None):
        self.L=ports.L;self.width=cfg['normal_window'];self.tau=temperature;self.radius=cfg['auxiliary_radius']
        if previous is not None:self.rims=previous.rims;self.centers=previous.centers;return
        self.rims=[Rim(ports,0,u,cfg['left_convexification']),Rim(ports,1,u,0.)]
        step=len(u)//cfg['center_angles']
        if len(u)%cfg['center_angles']:raise ValueError('The center samples must nest the source angular grid')
        clouds=[]
        for side,R in enumerate(self.rims):
            for t in cfg['center_offsets']:
                t*=1 if side==0 else -1
                clouds.append((R.sample(t)-self.radius*R.normal_at(t)[0])[::step])
        self.centers=np.vstack(clouds)
    def normal(self,t):
        a,b=self.rims[0].normal,self.rims[1].normal
        f=t/self.L;slope=(b[0]-a[0])/self.L
        q=np.array([(1-f)*a[0]+f*b[0],slope,np.zeros_like(slope)])
        for side,j in enumerate((a,b)):
            q+=np.einsum('ij,juk->iuk',cardinal(t-side*self.L,self.width,side),np.array([np.zeros_like(slope),j[1]-slope,j[2]]))
        return unit_jet(*q)
    def world(self,t):
        n,v,a=self.normal(t);C=self.centers;b=self.tau;out=np.empty((3,len(n),3))
        for first in range(0,len(n),48):
            sl=slice(first,first+48);x=n[sl];q=v[sl];f=a[sl]
            d=x@C.T/b;lg=logsumexp(d,axis=1);w=np.exp(d-lg[:,None])
            raw=q@C.T;av=np.sum(w*raw,axis=1);du=raw-av[:,None];ds=f@C.T
            w1=w*du/b
            w2=w*((du/b)**2+(ds-np.sum(w*ds,axis=1)[:,None]-np.sum(w*du**2,axis=1)[:,None]/b)/b)
            c=w@C;c1=w1@C;c2=w2@C
            gap=self.radius+b*lg-dot(x,c);g1=-dot(c1,x);g2=-dot(c2,x)-dot(c1,q)
            out[:,sl]=[c+gap[:,None]*x,c1+g1[:,None]*x+gap[:,None]*q,
                c2+g2[:,None]*x+2*g1[:,None]*q+gap[:,None]*f]
        return out
class Position:
    def __init__(self,ports,x,raw_coeff,hard_coeff,width,cfg):
        self.ports=ports;self.L=ports.L;self.x=x
        self.low=BPoly.from_derivatives(x,[[row[i] for i in range(3)] for row in raw_coeff])
        self.k=np.arange(hard_coeff.shape[-2]);self.lowk=np.arange(raw_coeff.shape[-2])
        self.delta=hard_coeff.copy()
        self.delta[:,:,:len(self.lowk)]-=raw_coeff[[0,-1]]
        self.extent=np.maximum(cfg['minimum_boundary_extension'],width/(1+cfg['boundary_frequency_decay']*self.k))
        self.open=cfg['exact_open_collar'];self.raw=raw_coeff;self.width=width;self.hard=hard_coeff
    def rectangles(self,s,u):
        s=np.asarray(s);u=np.asarray(u);out=np.zeros((3,3,len(s),len(u),3))
        E=np.exp(1j*np.outer(u,self.k));EL=E[:,:len(self.lowk)]
        for i in range(3):
            co=self.low(s,nu=i)
            for j in range(3):out[i,j]=np.einsum('um,rmc->ruc',EL,co*(1j*self.lowk)[None,:,None]**j).real
        for side in range(2):
            for ix,t in enumerate(s-side*self.L):
                card=cardinal(t,self.extent,side)
                for i in range(3):
                    co=np.sum(card[i,:, :,None]*self.delta[side],axis=0)
                    for j in range(3):out[i,j,ix]+=(E@(co*(1j*self.k[:,None])**j)).real
        # A true open hard collar is installed as a physical position, with its own full derivatives.
        for side in range(2):
            ds=s-side*self.L;dist=ds if side==0 else -ds
            for ix in np.flatnonzero(dist<2*self.open):
                true=self.ports.nine(side,u,float(ds[ix]));old=out[:,:,ix].copy()
                if dist[ix]<=self.open:out[:,:,ix]=true;continue
                c,d,dd=cutoff(dist[ix]-self.open,self.open)
                if side:d=-d
                out[0,:,ix]=old[0]+c*(true[0]-old[0])
                out[1,:,ix]=old[1]+c*(true[1]-old[1])+d*(true[0]-old[0])
                out[2,:,ix]=old[2]+c*(true[2]-old[2])+2*d*(true[1]-old[1])+dd*(true[0]-old[0])
        return out
    def field(self,s,u):
        W=self.rectangles(s,u);return np.array([W[i,j] for i,j in ORD])
    def save(self,p,cfg):
        np.savez_compressed(p,x=self.x,primary_coefficients=self.raw,hard_coefficients=self.hard,
            width=self.width,L=self.L,minimum_boundary_extension=cfg['minimum_boundary_extension'],
            boundary_frequency_decay=cfg['boundary_frequency_decay'],exact_open_collar=self.open)
def metric_report(W,P):
    X,T,U,A,M,D=W;p=P[:,None,None]
    E=np.stack((T,U/p),axis=-2);I=E@E.swapaxes(-2,-1);g=np.linalg.eigvalsh(I)
    area=norm(np.cross(U,T));N=np.cross(U,T)/np.maximum(area,1e-30)[...,None]
    II=np.stack((dot(A,N),dot(M,N)/p[:,:,0],dot(D,N)/p[:,:,0]**2),axis=-1)
    Q=np.stack((II[...,0],II[...,1],II[...,1],II[...,2]),axis=-1).reshape(I.shape)
    if np.min(g)<=1e-10:
        return dict(metric_error=float(np.max(abs(g-1))),minimum_metric_eigenvalue=float(np.min(g)),immersion=False),N
    inv=np.linalg.inv(np.linalg.cholesky(I));k=np.linalg.eigvalsh(inv@Q@inv.swapaxes(-2,-1))
    return dict(metric_error=float(np.max(abs(g-1))),minimum_metric_eigenvalue=float(np.min(g)),immersion=True,
        maximum_principal_curvature=float(np.max(abs(k))),gauss_range=[float(np.min(np.prod(k,axis=-1))),float(np.max(np.prod(k,axis=-1)))],
        origin_radius=float(np.max(norm(X))),minimum_height=float(np.min(X[...,2]))),N
def balls(X,N,r,batch):
    best=[-np.inf,-np.inf];pairs=[None,None]
    for first in range(0,len(X),batch):
        xx=X[first:first+batch];nn=N[first:first+batch]
        delta=X[None,:,:]-xx[:,None,:];d2=np.sum(delta*delta,axis=-1)
        signed=np.einsum('ic,ijc->ij',nn,delta)
        for k,sign in enumerate((1.,-1.)):
            value=2*r*sign*signed-d2
            idx=np.arange(first,min(first+batch,len(X)));value[np.arange(len(idx)),idx]=-np.inf
            i,j=np.unravel_index(np.argmax(value),value.shape)
            if value[i,j]>best[k]:best[k]=float(value[i,j]);pairs[k]=[int(first+i),int(j)]
    return dict(maximum_signed_ball_defect=best,pairs=pairs,points=len(X))
def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',candidates=[],old_shoulder_developments=0,
        old_spatial_steps=0,old_metric_clocks=0)
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        p=out/'summary.tmp';p.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:
        state=tmp/'native'/cfg['paid_native_state']['name']
        if info(state)!=cfg['paid_native_state']:raise ValueError('Changed native finite source')
        cp=tmp/'core'/cfg['paid_new_core']['name']
        if info(cp)!=cfg['paid_new_core']:raise ValueError('Changed new supported core')
        with np.load(cp,allow_pickle=False) as a:
            par={k:float(a[k]) for k in ('S','h','H','alpha','a','b','cut','P','t')}
            core_u=a['u'];core_w=a['six_physical_jets']
        ports=Ports(state,par,cfg['physical_length'],cfg['flat_distance'])
        original=core_w[:,-1];new=core_nine(par,0.,core_u)
        delta=np.array([np.max(norm(new[i,j]-original[k])) for k,(i,j) in enumerate(ORD)])
        doc['analytic_core_ninejet_six_check']=delta
        if max(delta)>3e-10:raise ValueError('New rectangular core derivatives differ from the actual hard core')
        n=cfg['support_source_angles'];u=TAU*np.arange(n)/n
        uh=TAU*np.arange(cfg['hard_coefficient_angles'])/cfg['hard_coefficient_angles']
        hard=coefficients(np.array([ports.nine(side,uh)[:,0] for side in range(2)]))
        hp=out/'whole-supported-core-hard-primary-coefficients.npz';np.savez_compressed(hp,u=uh,coefficients=hard)
        doc['hard_primary_object']=info(hp);save()
        x=ports.L*(1-np.cos(np.linspace(0,np.pi,cfg['radial_knots'])))/2
        p0=ports.left.p0+ports.left.v*cfg['flat_distance']
        pref=BPoly.from_derivatives([0.,ports.L],[[p0,ports.left.v,0.],[par['P'],-par['t'],-par['P']/par['S']**2]])
        doc['provisional_reference']=dict(L=ports.L,left=[p0,ports.left.v,0.],right=[par['P'],-par['t'],-par['P']/par['S']**2],
            scope='One provisional new reference for this spatial-seed comparison, not the failed previous two-moment clock.')
        previous=None;defs=[]
        for temp in cfg['new_temperatures']:
            source=Support(ports,u,cfg,temp,previous);previous=source
            raw=coefficients(np.array([source.world(float(t)) for t in x]))
            for width in cfg['new_boundary_widths']:
                candidate=Position(ports,x,raw,hard,width,cfg)
                rec=dict(temperature=temp,width=width,center_count=len(source.centers),
                    maximum_center_radius=float(np.max(norm(source.centers))),rims=[r.report for r in source.rims],layouts=[])
                for nr,nu,shift in cfg['new_layouts']:
                    s=ports.L*(np.arange(nr)+.371)/nr
                    s=np.unique(np.r_[s,cfg['exact_open_collar']*.371,cfg['exact_open_collar']*1.371,
                        ports.L-cfg['exact_open_collar']*1.731,ports.L-cfg['exact_open_collar']*.531])
                    ang=TAU*(np.arange(nu)+shift)/nu
                    W=candidate.field(s,ang);p=pref(s)
                    if min(p)<=0:raise ValueError('The provisional polar radius is nonpositive')
                    report,N=metric_report(W,p);report.update(radial_points=len(s),angles=nu)
                    rec['layouts'].append(report)
                qs=ports.L*(np.arange(cfg['ball_radial'])+.419)/cfg['ball_radial'];qu=TAU*(np.arange(cfg['ball_angles'])+.273)/cfg['ball_angles']
                W=candidate.field(qs,qu);_,N=metric_report(W,pref(qs))
                X=W[0].reshape(-1,3);N=N.reshape(-1,3)
                X=np.vstack((X,[0.,0.,par['H']]));N=np.vstack((N,[0.,0.,1.]))
                reflect=np.array([1.,1.,-1.]);X=np.vstack((X,X*reflect));N=np.vstack((N,N*reflect))
                rec['tail_reflection_balls']=balls(X,N,cfg['original_tube_radius'],cfg['ball_batch'])
                rec['scope']='Same actual finite annulus and its exact open saved hard collars; balls here contain the annulus, its reflection and poles, not every protected shoulder or core point.'
                file=out/('new-supported-core-whole-cartesian-annulus-'+str(len(doc['candidates']))+'.npz')
                candidate.save(file,cfg);rec['definition']=info(file)
                doc['candidates'].append(rec);defs.append(candidate);save()
        scores=[max(r['metric_error'] for r in c['layouts'])+max(0,max(r.get('maximum_principal_curvature',1e9) for r in c['layouts'])-4)
                for c in doc['candidates']]
        index=int(np.argmin(scores));doc['selected_index']=index
        doc['hard_collar_identity']='On each specified open collar the position is the actual stored ruling or analytic noncircular core, with derivatives from that same function. The sampled spatial tests include both open collars and their blending regions.'
        doc['pole_diameter_lower_bound']=2*par['H']
        doc['status']='complete_new_supported_core_cartesian_annuli_with_true_saved_open_collars'
    finally:
        save();print('NEW_SUPPORTED_CORE_CARTESIAN_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)
if __name__=='__main__':main()

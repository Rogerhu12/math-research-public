"""Match intrinsic and physical Gaussian curvature after both chart functions have changed."""
from pathlib import Path
import json,sys,hashlib,time
import numpy as np
from scipy.interpolate import BSpline
from scipy import sparse as sp
from scipy.special import betainc,betaln
def prod_diagonal(A,q):return A.multiply(q[:,None]).tocsr()
import r940_solve_the_full_periodic_nonmirror_disk_in_actual_material_with_a_free_spatial_pole_and_signed_jacobi_law as first
from r940_release_the_signed_radial_density_of_the_full_disk_using_the_018_true_rim_and_all_preserved_layers import samples,out,solve

def additional(z,cfg):
    a=first.Layer(*z['grid'])
    a.coef=z['u'][len(z['u'])-len(a.coef):]
    r=np.unique(np.r_[a.r,cfg["interior"]])
    b=first.Layer(len(r)-1,int(z['grid'][1])*cfg['multiple'])
    b.r=r
    b.rad=BSpline(np.r_[[0.]*5,r,[1.]*5],np.eye(len(r)+4)[:,3:-3],5)
    y=samples(r,[.07,.28,.48,.65,.89],False)
    t=samples(b.a,[.043,.448,.724,.92],False)
    L=np.linalg.pinv(b.rad(y))@a.rad(y)
    R=np.linalg.pinv(b.ang[0](t))@a.ang[0](t)
    b.coef=np.hstack([(L@d.reshape(len(a.r)-2,-1)@R.T).ravel() for d in np.split(a.coef,3)])
    y=samples(r,[.367,.96],False);t=samples(b.a,[.197,.71],False)
    check=a.jets(a.ops(y,t))-b.jets(b.ops(y,t))
    out(insert=np.max(abs(check),axis=(1,2)).tolist())
    return b

class Grid:
    def __init__(self,cfg,curve,rho,b,y,ia):
        self.raw=first.Grid(dict(cfg,gauss=1.,gram_cap=10.,gram_weight=0.),rho,curve,b,y,ia)
        self.cfg=cfg;self.y=y;self.a=self.raw.a
        self.n=len(y)*len(ia)
        t=np.linspace(0,1,cfg['rates']+1)
        phi=BSpline(np.r_[[0.]*3,t,[1.]*3],np.eye(len(t)+2)[:,2:-3],3)
        self.h=phi(y*y);self.hp=phi(y*y,1)*(2*y[:,None])
        self.k=self.h.shape[1]
        self.nu=self.raw.nu+2*self.k
    def eval(self,x,jac=False,detail=False):
        raw=self.raw;n=self.n;k=self.k;cfg=self.cfg
        q=np.r_[x[:raw.nu],x[self.nu:]]
        l,u=np.split(x[raw.nu:self.nu],2)
        v=self.h@l;w=self.h@u
        if not detail and (np.max(abs(v))>1.6 or np.max(abs(w))>1.2):raise ValueError("chart")
        L=np.exp(v).repeat(len(self.a));t=w.repeat(len(self.a))
        ev=raw.eval(q,jac)
        r,M=ev if jac else (ev,None)
        A=r[:n]+1;B=r[n:n*2]/np.sqrt(2);C=r[n*2:n*3]+1
        E=(A-2*t*B+t*t*C)/L**2
        F=(B-t*C)/L
        G=C
        p=.5*np.hypot(E-G,2*F)
        # In the new radius dr=L exp(v) dy, J=L(y-Mw), with w independent of y.
        # M' is the regularized incomplete beta function. Recover physical K from
        # the unnormalized determinant equation assembled by the Cartesian layer.
        rho=raw.rho
        S,J,ds,dj,beta=rho.values(x[:raw.nu],raw.M,self.y)
        yy=self.y[:,None]
        dM=betainc(rho.a,rho.b,yy**2)
        ddM=2*yy*np.exp((rho.a-1)*np.log(yy*yy)+(rho.b-1)*np.log1p(-yy*yy)-betaln(rho.a,rho.b))
        slope=1.-dM@beta
        dv=self.hp@l
        R2=cfg['R']**2
        amp=R2/(S*J)
        den=A*C-B*B
        repeat=lambda u:u.repeat(len(self.a),axis=0)
        old=amp*(ddM@beta)
        new=np.exp(-2*v)*(old+amp*dv*slope)
        ge=r[-n:]/den+repeat(old-new)
        if jac:
            denJ=prod_diagonal(M[:n],C)+prod_diagonal(M[n:2*n],-np.sqrt(2.)*B)+prod_diagonal(M[2*n:3*n],A)
            geJ=prod_diagonal(M[-n:],1./den)-prod_diagonal(denJ,r[-n:]/den**2)
            A0=amp[:,None]*(ddM@rho.dw)-old[:,None]*(ds+dj)
            U=amp*np.exp(-2*v)
            A1=U[:,None]*((ddM-dv[:,None]*dM)@rho.dw)-new[:,None]*(ds+dj)
            A2=(U*slope)[:,None]*self.hp-2*new[:,None]*self.h
            extra=sp.hstack([sp.csr_matrix(repeat(A0-A1)),sp.csr_matrix((n,M.shape[1]-raw.nu))],format='csr')
            geJ=geJ+extra
        if detail:
            d=raw.eval(q,detail=True)
            err=p+.5*abs(E+G-2)
            i,j=np.unravel_index(err.argmax(),(len(self.y),len(self.a)))
            def where(z):
                p,q=np.unravel_index(z.argmax(),(len(self.y),len(self.a)))
                return [float(z.max()),float(self.y[p]),float(self.a[q])]
            d.update(uncorrected_gauss=d["gauss"],gauss=where(abs(ge)),
                  min_target=float(new.min()/R2),max_target=float(new.max()/R2),
                  measured_peak=where(abs(ge+repeat(new))),
                  min_signed_slope=float((slope*np.exp(-v)).min()),
                  max_signed_slope=float((slope*np.exp(-v)).max()),
                  before=d["spec"],spec=[float(err.max()),float(self.y[i]),float(self.a[j])],
                  relative_area=float((np.sqrt(np.maximum(0.,A*C-B*B))/L).min()),
                  rate_range=[float(L.min()),float(L.max())],shear=float(abs(t).max()),
                  rms=float(np.mean(err**2)**.5))
            return d
        rt=np.sqrt(2.)
        rows=[E-1,rt*F,G-1,r[3*n:-n],cfg["couple"]*ge,(cfg['rate_price']*np.sqrt(n))*x[raw.nu:self.nu]]
        if jac:
            def aff(mat,dl,du):
                return sp.hstack([mat[:,:raw.nu],sp.csr_matrix(dl),sp.csr_matrix(du),mat[:,raw.nu:]],format="csr")
            def prod(z,v):return z.multiply(v[:,None]).tocsr()
            H=self.h.repeat(len(self.a),axis=0)
            D=aff(prod(M[:n],1/L**2)+prod(M[n:2*n],-rt*t/L**2)+prod(M[2*n:3*n],t*t/L**2),
                   -2*E[:,None]*H,(-2*F/L)[:,None]*H)
            Q=aff(prod(M[n:2*n],1/L)+prod(M[2*n:3*n],-rt*t/L),
                  -rt*F[:,None]*H,(-rt*G/L)[:,None]*H)
            Z=sp.csr_matrix((M.shape[0]-3*n,k))
            rest=aff(M[2*n:-n],Z,Z)
            gauss=aff(geJ,-repeat(A2),sp.csr_matrix((n,k)))
            R=rest[:n]
            small=sp.hstack([sp.csr_matrix((2*k,raw.nu)),sp.eye(2*k),sp.csr_matrix((2*k,len(x)-self.nu))],format="csr")
            deriv=[D,Q,rest,cfg["couple"]*gauss,small*(cfg['rate_price']*np.sqrt(n))]
        a=.5*np.arctan2(2*F,E-G)
        for s in (-1,1):
            value=(p+.5*s*(E+G-2)-cfg['limit'])/.003
            keep=value>-12
            z=value[keep]
            rows.append((cfg['boost']*.003)*np.logaddexp(z,0.))
            if jac:
                l=np.cos(a[keep]);u=np.sin(a[keep])
                if s<0:l,u=-u,l
                scale=s*cfg['boost']/(1+np.exp(-z))
                deriv.append(prod(D[keep],scale*l*l)+prod(Q[keep],scale*rt*l*u)+prod(R[keep],scale*u*u))
        f=np.concatenate(rows)
        if jac:return f,sp.vstack(deriv,format="csr")
        return f

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    start=time.monotonic()
    for item in cfg['sources']:
        assert hashlib.sha256(Path(item['input']).read_bytes()).hexdigest()==item['sha']
    z,w,saved=[np.load(item['input'],allow_pickle=False) for item in cfg['sources']]
    c=first.Material(z,cfg["nodes"])
    rho=first.Density(cfg,c)
    b=additional(w,cfg);k=cfg['rates']-2
    assert np.array_equal(b.r,saved["radial"]) and np.array_equal(b.a,saved["angular"])
    assert cfg["rates"]==int(saved["rates"])
    x=saved["x"].copy()
    assert len(x)==len(rho.start)+2*k+len(b.coef)
    reports=[]
    for lev,trial in enumerate(cfg['schedule']):
        cfg.update(trial)
        y=np.unique(np.r_[samples(b.r,cfg['off'],False),b.r[1:-1],cfg['ys']])
        a=np.arange(cfg['na'])*(c.n//cfg['na'])
        ia=np.unique(np.r_[a,np.rint(np.array(cfg['angles'])*c.n/(2*np.pi)).astype(int)%c.n])
        obj=Grid(cfg,c,rho,b,y,ia)
        out(begin=obj.eval(x,detail=True))
        hist=[]
        if cfg['steps']:
            x,hist=solve(obj,x,cfg['steps'],cfg['eta'])
        train=obj.eval(x,detail=True)
        if lev:
            file=dest/f'curved-material-{lev}.npz'
            np.savez_compressed(file,radial=b.r,angular=b.a,x=x,rates=cfg['rates'],history=np.array(hist))
            out(level=lev,sha=hashlib.sha256(file.read_bytes()).hexdigest())
        del obj
        fy=np.unique(np.r_[samples(b.r,[.012,.144,.328,.565,.76,.85,.965],False),b.r[1:-1],cfg['ys'],1-np.geomspace(1.e-6,.015,12)])
        checks=[]
        for j,row in enumerate(np.array_split(fy,24)):
            ia=(np.arange(2048)*(c.n//2048)+3*j+5)%c.n
            checks.append(Grid(cfg,c,rho,b,row,ia).eval(x,detail=True))
        for dy in (1.e-6,.00023,.00067,.00151,.00376):
            for i in (0,2):
                ia=np.arange(i,c.n,4)
                checks.append(Grid(cfg,c,rho,b,np.array([1-dy]),ia).eval(x,detail=True))
        N=cfg['rates']
        u,v=np.split(x[len(rho.start):len(rho.start)+2*k],2)
        r=np.linspace(0.,1.,N+1)
        T=BSpline(np.r_[[0.]*3,r,[1.]*3],np.eye(len(r)+2)[:,2:-3],3)
        y0=np.linspace(0,1,20001);T=T(y0*y0)
        rate=T@u
        ind=dict(actual_length=float(np.trapezoid(np.exp(rate),y0)*train["L"]),
                 high_at=float(y0[rate.argmax()]),low_at=float(y0[rate.argmin()]),
                 shear_at=float(y0[np.argmax(abs(T@v))]))
        for key in checks[0]:
            vals=[r[key] for r in checks]
            if key=='n':t=sum(vals)
            elif key in ['relative_area','area','min_target','smallest','flow','min_signed_slope']:t=min(vals)
            elif key=='rate_range':t=[min(v[0] for v in vals),max(v[1] for v in vals)]
            else:t=max(vals)
            ind[key]=t
        for name in ('focal','spec','gauss'):
            _,h,v=ind[name];cfg['ys'].append(h);cfg['angles'].append(v)
        cfg['ys'].extend([ind["high_at"],ind["low_at"],ind["shear_at"]])
        cfg['ys']=[t for t in cfg['ys'] if 0<t<1]
        reports.append(dict(stage=lev,train=train,independent=ind,seconds=time.monotonic()-start))
        out(**reports[-1])
        (dest/'coupled-curvature-tests.json').write_text(json.dumps(reports,indent=2))
if __name__=='__main__':main()

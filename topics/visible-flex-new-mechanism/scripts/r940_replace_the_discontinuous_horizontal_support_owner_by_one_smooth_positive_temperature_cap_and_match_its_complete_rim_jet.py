"""Construct an everywhere single-valued interior support with the full regular second trace of the parabolic rim."""
import hashlib,json,math,sys
from pathlib import Path
import numpy as np
from r940_fill_the_actual_chiral_gauss_domain_from_its_moving_spherical_contact_point_and_an_ordered_material_chart import ContactSupport,cutoff,sphere,smooth,dot,mul,jd,sq,inv,one,dx,unit,angular
from r940_raise_the_actual_inner_chiral_cap_with_a_convex_smooth_support_donor_and_restore_the_narrow_velocity_extrema import Samples,IntegralClock,Isothermal,TAU,quad

class SmoothCap(ContactSupport):
    def boundary(self,phi,from_u=None):
        b=super().boundary(phi,from_u)
        u=b['parameter']
        def series(f,off):
            return np.stack([f(u,off+i)/math.factorial(i) for i in range(5)])
        X=series(self.X,0);T=unit(series(self.X,1));raw=series(self.raw,0)
        N=unit(raw-mul(jd(raw,T),T));Y=X-self.r0*N
        nz=N[:,:,2:3];cv=sq(one(nz)-mul(nz,nz))
        ev=np.concatenate((-mul(mul(nz,N[:,:,:2]),inv(cv)),cv),axis=2)
        Nu=dx(N);speed=mul(mul(N[:,:,0:1],Nu[:,:,1:2])-mul(N[:,:,1:2],Nu[:,:,0:1]),inv(mul(cv,cv)))
        Y1=dx(Y);H=-jd(dx(Y1)[:3],N[:3])
        if np.any(H[0]<=0):raise ValueError('regular contact trace has a nonpositive stationary second derivative')
        t=jd(Y1[:3],ev[:3]);a=mul(mul(t,t),inv(H))
        b['moving_center']=angular(Y[:3],speed[:3])
        b['normal_correction']=angular(a,speed[:3])[:,:,0]
        return b

    @staticmethod
    def add_scalar(X,R,n,e,f,co,tan,b,coef,fun):
        a,ap,app=coef;g,gp,gpp=fun;bp=b['bp'];bpp=b['bpp']
        h=a*g;hv=a*gp;hp=ap*g-bp*hv;hvv=a*gpp
        X=X+h[:,None]*n+hv[:,None]*e+(hp/co)[:,None]*f
        R=R+np.stack((h+hvv,(ap*gp-bp*hvv+tan*hp)/co,
            h+(app*g-2*bp*ap*gp+bp**2*hvv-bpp*hv)/co**2-tan*hv),axis=1)
        return X,R

    def world(self,phi,y,bdy=None,regular=False):
        b=self.boundary(phi) if bdy is None else bdy
        v=b['b']+y;n,e,f=sphere(phi,v);co=np.cos(v);tan=np.tan(v)
        Xs=[];Rs=[]
        for i in range(0,len(v),128):
            sl=slice(i,i+128);_,X,R=smooth(self.Y,n[sl],e[sl],f[sl],self.temp,self.r0)
            Xs.append(X);Rs.append(R)
        X=np.concatenate(Xs);R=np.concatenate(Rs)
        bias=self.bias*self.temp*np.log(len(self.owner_angles));X+=bias*n;R+=bias*np.array([1.,0.,1.])
        start,width=self.blend
        ids=np.flatnonzero(y<start+width)
        if len(ids):
            j=ids;nj,ej,fj,cj,tj=n[j],e[j],f[j],co[j],tan[j];yy=y[j]
            s={key:b[key][j] for key in ('bp','bpp')}
            Y,P,PP=b['moving_center'][:,j];pn=dot(P,nj);pe=dot(P,ej);pf=dot(P,fj)
            Xl=Y+self.r0*nj+(pn/cj)[:,None]*fj
            Rl=np.stack((np.full(len(j),self.r0),(pe+pn*tj)/cj,self.r0+2*pf/cj+dot(PP,nj)/cj**2),axis=1)
            # The local graph is explicit even when horizontally exposed centers bifurcate.
            d=self.jet_scale
            if d>0:
                z=yy/d;fun=(d**2*(z+np.expm1(-z)), -d*np.expm1(-z), np.exp(-z))
            else:
                fun=(.5*yy**2,yy,np.ones_like(yy))
            Xl,Rl=self.add_scalar(Xl,Rl,nj,ej,fj,cj,tj,s,b['normal_correction'][:,j],fun)
            w,wp,wpp=cutoff(yy-start,width)
            V=Xl-X[j];Q=Rl-R[j];dh=dot(V,nj)
            wb=-s['bp']/cj;g=np.stack((np.ones(len(j)),wb),axis=1)
            der=g*wp[:,None];v1=dot(V,ej);v2=dot(V,fj)
            X[j]+=w[:,None]*V+(dh*der[:,0])[:,None]*ej+(dh*der[:,1])[:,None]*fj
            R[j]+=w[:,None]*Q
            R[j,0]+=2*der[:,0]*v1+dh*wpp
            R[j,1]+=der[:,0]*v2+der[:,1]*v1+dh*(wpp*wb+wp*wb*tj)
            R[j,2]+=2*der[:,1]*v2+dh*(wpp*wb**2+wp*(-s['bpp']/cj**2-tj))
        if not regular:
            # This singular positive term has the existing finite physical C2 boundary chart.
            d=self.delta;mask=y>0;w,wp,wpp=cutoff(y,self.width)
            val=1.5*np.sqrt(d)*(np.sqrt(y*(y+d))-d*np.arcsinh(np.sqrt(y/d)))
            dv=1.5*np.sqrt(y/(1+y/d));dd=np.zeros_like(y)
            dd[mask]=.75/np.sqrt(y[mask])/(1+y[mask]/d)**1.5
            # Evaluate only inside the cutoff, including its exact zero near the spherical pole.
            ix=np.flatnonzero(y<self.width)
            if len(ix):
                sb={key:b[key][ix] for key in ('bp','bpp')}
                z=(w*val,wp*val+w*dv,wpp*val+2*wp*dv+w*dd)
                X[ix],R[ix]=self.add_scalar(X[ix],R[ix],n[ix],e[ix],f[ix],co[ix],tan[ix],sb,b['C'][:,ix],[a[ix] for a in z])
        return X,n,R,e,f

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());p=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    def f(n):return next(p.rglob(n))
    fn=f('complete-physical-dirichlet-cap-and-invertible-material-chart.npz');mem=np.load(fn);x=mem['x'];layers=mem['layers']
    S=SmoothCap(np.load(f('actual-chiral-parabolic-port-for-the-positive-disk.npz')),np.load(f('actual-complete-spherical-support-cap-and-parabolic-boundary.npz')),cfg)
    import io
    bb=io.BytesIO();np.savez_compressed(bb,knots=S.X.t,position_controls=S.X.c,raw_normal_controls=S.raw.c,degree=9)
    spline_sha=hashlib.sha256(bb.getvalue()).hexdigest()
    print(json.dumps(dict(spline_sha=spline_sha,owned_input=(spline_sha=='0975d1ef696d58a6f07664f08fea363ef5600ac3f6b801fb48c97207f50a73f1'))),flush=True)
    choice=[1.35,.36,.145,.02,0.];trials=[]
    def setup(v):
        S.temp,v0,v1,S.jet_scale,S.bias=v;S.blend=(v0,v1)
    setup(cfg['true_interiors'][0]);C=IntegralClock(S,{**cfg,'velocity_width':.08});I=Isothermal(C.L,x[147:].reshape(-1,3))
    for lv,(nr,n,off) in enumerate(cfg['smooth_grids']):
        bank=cfg['true_interiors'] if lv==0 else list(dict.fromkeys(tuple(d['params']) for d in best))
        rows=[]
        for params in bank:
            setup(params);field=Samples(S,C,nr,n,off,lv>0)
            v0,v1=S.blend;worst=1e10;where=None
            a=(np.arange(n)+off)*TAU/n;b=S.boundary(a)
            for depth in np.unique(np.r_[0.,S.jet_scale*np.array([.5,1.,2.,4.]),v0+v1*np.linspace(0,1,21)]):
                X,N,R,ev,ep=S.world(a,np.full(n,depth),b,regular=depth==0.)
                eig=np.linalg.eigvalsh(quad(R))[:,0];k=eig.argmin()
                if eig[k]<worst:worst=float(eig[k]);where=[float(depth),float(a[k])]
            scales=cfg['physical_scales'] if lv==0 else [v['physical_scale'] for v in best if tuple(v['params'])==tuple(params)]
            if worst<=0:scales=[0.]
            for scale in scales:
                world=x.copy();world[:63]*=scale
                rec=dict(params=params,physical_scale=scale,blend_min=worst,where=where,physical=None)
                if worst>0:rec['physical']=field.price((field.X,field.R),choice,C,world,layers,I)
                if rec['physical']:
                    z=rec['physical'];rec['score']=z['log']+max(0.,z['focal']-.996)*70+max(0.,.282701-worst)*20+max(0.,-z['kmin']-.001)
                else:rec['score']=1e4-min(worst,0.)
                rows.append(rec)
        rows.sort(key=lambda v:v['score']);best=rows[:3];trials.append(rows)
        print(json.dumps(dict(level=lv,top=best,positive=sum(v['physical'] is not None for v in rows))),flush=True)
        (out/'single-smooth-interior-physical-prices.json').write_text(json.dumps(trials))
    world=x.copy();world[:63]*=best[0]['physical_scale']
    np.savez_compressed(out/'positive-temperature-chiral-cap-with-full-rim-trace.npz',chosen=json.dumps(best[0]),donor=choice,parent=x,x=world,layers=layers,cfg=json.dumps(cfg))
    print(json.dumps(dict(parent=hashlib.sha256(fn.read_bytes()).hexdigest(),winner=best[0])),flush=True)
if __name__=='__main__':main()

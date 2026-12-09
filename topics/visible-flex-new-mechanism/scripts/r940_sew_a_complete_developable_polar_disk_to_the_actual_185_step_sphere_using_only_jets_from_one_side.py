"""A complete exactly flat donor, the actual 185-step exterior, and one C2 position on their overlap."""
import sys,json,contextlib,io
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.special import fresnel
from r940_move_the_true_elliptic_sphere_in_its_frozen_intrinsic_coordinates_with_an_independent_second_material_chart import (
    J,jvars,step,spline_of,canonical_world,pack,unpack,cubic_modes,bent_flat_coordinates,
    fixed_target,Comparison,Ellipse,Developed,ShoulderEnd,measurements
)
from r940_fit_one_curvature_compatible_rotational_metric_and_two_certifiably_invertible_shears_on_the_real_elliptic_sphere import bfun,open_knots,monotone
from r940_continue_the_changed_elliptic_meridians_directly_from_the_true_shoulder_with_focal_support_and_full_angular_metric_cuts import radial_bas,nearworld

class Chart:
    def __init__(self,t,k,p):
        self.t=t;self.k=k
        self.R,self.T=[a.reshape(len(k)-10,-1) for a in np.split(p,2)]
        self.b=bfun(k,3)
        self.kr=2*np.arange(self.R.shape[1])
        self.kt=2*np.arange(1,self.T.shape[1]+1)
    def inverse(self,x,v):
        t=self.t;lo=np.zeros_like(x);hi=np.ones_like(x);s=np.clip(x,0.,1.)
        row=np.cos(v[:,None]*self.kr)@self.R.T
        for _ in range(30):
            ell,speed=t.base(s);B=self.b(s)[:,3:-3];Bp=self.b(s,nu=1)[:,3:-3]
            e=ell+(row*B).sum(1)-t.L*x
            if np.max(abs(e))<4e-14:break
            lo=np.where(e<0,s,lo);hi=np.where(e>0,s,hi)
            tmp=s-e/(speed+(row*Bp).sum(1))
            s=np.where((tmp>=lo)&(tmp<=hi),tmp,(lo+hi)/2)
        s=np.where(x==0,0.,np.where(x==1,1.,s))
        a=self.b(s)[:,3:-3]@self.T;u=v.copy()
        for _ in range(15):
            ph=u[:,None]*self.kt;e=u+np.sum(a*np.sin(ph),axis=1)-v
            if np.max(abs(e))<4e-14:break
            u-=e/(1+np.sum(a*np.cos(ph)*self.kt,axis=1))
        S,U=jvars(s,u)
        if hasattr(t,'ell'):X=spline_of(S,t.ell)-t.ell(0.)
        else:X=t.L*S
        V=U
        for j,f in enumerate(self.T.T):
            V=V+spline_of(S,BSpline(self.k,np.pad(f,(3,3)),3))*((2*j+2)*U).sin()
        for j,f in enumerate(self.R.T):
            X=X+spline_of(S,BSpline(self.k,np.pad(f,(3,3)),3))*(2*j*V).cos()
        X=X/t.L
        err=max(np.max(abs(X.v-x)),np.max(abs(V.v-v)))
        if err>1e-10:raise ArithmeticError('comparison inverse residual '+str(err))
        return s,u,X,V

def converted(w,x,y):
    with contextlib.redirect_stdout(io.StringIO()):
        return canonical_world(w,x,y)

class Actual:
    def __init__(self,sd,wd,td,cd):
        self.E=Ellipse(sd['shape']);self.S=ShoulderEnd(self.E,Developed(sd['meridian_arclength'],sd['angle'],sd['position_radial_jet']))
        self.t,self.c=fixed_target(td,self.E);self.C=Comparison(self.t)
        self.wd=wd;self.cd=cd;self.P=wd['base_coefficients'];self.A=wd['A']
        self.k=cd['second_knots'];self.z=cd['world_controls'];self.H=self.P[20]+self.z[1]
        self.first=Chart(self.t,wd['material_knots'],wd['shear_controls'])
        self.second=Chart(self.C,self.k,cd['second_chart'])
    def raw(self,s,u):
        wd=self.wd
        w=nearworld(self.E,s,u,self.P)
        ids=np.flatnonzero(s<.39)
        if len(ids):
            R,_=jvars(s[ids],u[ids]);chi=1-step(R,0.,.39)
            end=self.S.field(u[ids],self.P[21]*10.)
            for j,h in enumerate((chi,R*chi,.5*R**2*chi)):
                for k,(dr,du) in enumerate(((0,0),(1,0),(0,1),(3,0),(1,1),(0,2))):
                    w[ids,k]+=h.q[dr][:,None]*end[du][:,j]
        for name,count in [('coarse_physical','radial_count'),('fine_physical','fine_radial_count')]:
            mm=int(wd['modes']);cc=int(wd[count]);br=radial_bas(s,cc)
            coeff=wd[name].reshape(br[0].shape[1],3,mm)
            for axis in range(3):
                freq=2*np.arange(mm)+(0 if axis==1 else 1);angle=u[:,None]*freq
                if axis==2:tg=(np.sin(angle),np.cos(angle)*freq,-np.sin(angle)*freq**2)
                else:tg=(np.cos(angle),-np.sin(angle)*freq,-np.cos(angle)*freq**2)
                for j,(d,v) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                    w[:,j,axis]+=np.sum((br[d]@coeff[:,axis])*tg[v],axis=1)
        return w
    def world(self,x,angle):
        if len(x)>768:return np.concatenate([self.world(x[i:i+768],angle[i:i+768]) for i in range(0,len(x),768)])
        a,b,xi,th=self.second.inverse(x,angle);s,u,ra,rb=self.first.inverse(a,b)
        W=converted(self.raw(s,u),ra,rb)
        r,t=jvars(a,b);rad=.30+self.t.L*(1-r)
        dest=[rad*t.cos(),J(np.full_like(x,self.P[20])),rad*t.sin()]
        base=unpack(W);ch=step(r,float(self.cd['polar_start']),.95)
        W+=self.z[0]*pack([(f-g)*ch for f,g in zip(dest,base)])
        W[:,:,1]+=self.z[1]*np.stack(step(r,.12,.85).q,1)
        for j,(ax,kappa) in enumerate(((0,-1.),(0,1.),(2,-1.),(2,1.))):
            cx,cy=bent_flat_coordinates(dest[ax],kappa)
            W[:,:,ax]+=self.z[j+2]*np.stack(((cx-dest[ax])*ch).q,1)
            W[:,:,1]+=self.z[j+2]*np.stack((cy*ch).q,1)
        for weight,(ax,col) in zip(self.z[6:],cubic_modes(self.k,r,t)):
            if weight:W[:,:,ax]+=weight*col
        return converted(W,xi,th)

def donor(r,t,actual,kx,kz):
    c=.30+actual.t.L*(1-r);coord=[c*t.cos(),J(np.full_like(r.v,actual.H)),c*t.sin()]
    for axis,k in ((0,kx),(2,kz)):
        if not k:continue
        q=coord[axis];s=np.maximum(np.abs(q.v)-.41,0.)
        sign=np.sign(q.v);scale=np.sqrt(2*abs(k)/np.pi);sine,cosine=fresnel(scale*s)
        phase=k*s*s
        xx=np.where(s>0,sign*(.41+cosine/scale),q.v)
        y=np.sign(k)*sine/scale
        coord[axis]=q.lift(xx,np.cos(phase),-2*k*s*sign*np.sin(phase))
        coord[1]=coord[1]+q.lift(y,sign*np.sin(phase),2*k*s*np.cos(phase))
    return pack(coord)

def radial_compose(w,r):
    v=unpack(w);a=r.q[1];b=r.q[3]
    return pack([J.raw((z.q[0],z.q[1]*a,z.q[2],z.q[3]*a*a+z.q[1]*b,z.q[4]*a,z.q[5])) for z in v])

def times(w,j):
    return pack([v*j for v in unpack(w)])

class Grid:
    def __init__(self,A,rs,us):
        self.A=A;self.rs=rs;self.us=us;rg,tg=np.meshgrid(rs,us,indexing='ij')
        self.r,self.u=jvars(rg.ravel(),tg.ravel());self.base=A.world(self.r.v,self.u.v)
        self.zero=np.zeros(2*(len(A.k)-10)*6)
    def price(self,w):
        return measurements(w,self.r.v,self.u.v,self.A.C,self.A.c,self.A.k,self.zero,self.A.A)
    def prepare(self,seam,delta):
        self.seam=seam;self.i=np.flatnonzero(self.r.v<seam)
        self.e=np.flatnonzero(self.r.v>=seam)
        s,u=jvars(self.r.v[self.i],self.u.v[self.i]);self.uin=u
        self.h=seam-s;self.v=(1+(self.h/delta)**2)**.5
        self.d=self.h/self.v
        self.samples=[]
        for j in (0,1,2):
            z=seam+j*self.d
            if j==0:
                common=self.A.world(np.full(len(self.us),seam),self.us)
                w=np.tile(common,(len(self.i)//len(self.us),1,1))
            else:w=self.A.world(z.v,u.v)
            self.samples.append((z,w))
    def form(self,kx,kz):
        edges=[]
        for z,w in self.samples:
            Z,_=jvars(z.v,self.uin.v)
            dd=donor(Z,self.uin,self.A,kx,kz)-w
            edges.append(radial_compose(dd,z))
        self.edge=edges
        re,ue=jvars(self.r.v[self.e],self.u.v[self.e])
        self.face=donor(re,ue,self.A,kx,kz)
    def field(self,width,tension):
        w=self.base.copy();D0,D1,D2=self.edge;v=self.v
        dd=D0-times(D1-D0,v)+times(D2-2*D1+D0,.5*v*(v+1)/(1+(self.h/tension)**2))
        r=self.seam-self.h;ch=step(r,self.seam-width,self.seam)
        w[self.i]+=times(dd,ch);w[self.e]=self.face
        return w

class FreeWorld:
    def __init__(self,g,base,seam,k):
        self.base=base;self.s=g.r.v;self.u=g.u.v
        rr,tt=jvars(self.s,self.u)
        mask=rr.v<seam
        r=J.raw((np.minimum(1.,rr.v/seam),mask/seam,0.*rr.v,0.*rr.v,0.*rr.v,0.*rr.v))
        self.cols=list(cubic_modes(k,r,tt))
    def world(self,z):
        w=self.base.copy()
        for v,(axis,col) in zip(z,self.cols):
            if v:w[:,:,axis]+=v*col
        return w

def correct(A,g,fine,cfg,args,out,newgrid):
    from r940_release_the_actual_elliptic_polar_height_and_jointly_correct_both_grids_of_the_frozen_complete_metric import Collection,samples
    from r940_move_the_full_elliptic_annulus_and_its_two_material_shears_at_one_fixed_curvature_and_flux_screened_metric import metrics
    from scipy.optimize import linprog
    seam,kx,kz,width,ten=args
    k=open_knots(3,16);kc=open_knots(3,20);nx=len(kc)-10
    free=np.flatnonzero(np.tile(np.repeat(kc[np.arange(3,len(kc)-7)+4]<=seam,4),2))
    p=np.zeros(2*nx*4)
    def base(grid):
        grid.prepare(seam,(1-seam)*.40);grid.form(kx,kz)
        return FreeWorld(grid,grid.field(width,ten),seam,k)
    G=Collection([base(g),base(fine)]);z=np.zeros(len(G.sets[0].cols))
    def price(zz,pp):
        w=G.world(zz);return w,measurements(w,G.s,G.u,A.C,A.c,kc,pp,A.A)
    w,v=price(z,p);h=1e-6;done=0;keep=[set() for _ in range(6)];trust=1.;history=[]
    focal=max(v.max(0)[2:4]);limit=np.array([max(.990,focal+.0002)]*2+[max(.9995,v[:,4].max()+3e-5),max(-.024,.70*v[:,5].max())])
    def save(a):
        peak=[v[i:j].max(0).tolist() for i,j in zip(G.cuts,G.cuts[1:])]
        row=dict(steps=done,factor=a,peaks=peak,material_factors=monotone(kc,p,A.C.vs))
        print('NEW_FREE_ANNULUS_WITH_EXACT_PLANAR_METRIC',json.dumps(row),flush=True);history.append(row)
        np.savez_compressed(out/'remaining-annulus-physical-controls-and-third-material-chart.npz',world=z,material=p,world_knots=k,material_knots=kc)
        (out/'annulus-steps.json').write_text(json.dumps(history))
    save(0.)
    for it in range(cfg['iterations']):
        active=samples(v,G,keep);items=np.unique(np.concatenate(active));ss=G.s[items];uu=G.u[items]
        ids=[np.searchsorted(items,a) for a in active]
        def select(val):return np.concatenate([val[m,j] for j,m in enumerate(ids)])
        w0=w[items];old=select(v[items]);cols=[]
        for axis,col in G.directions(items):
            q=w0.copy();q[:,:,axis]+=h*col
            cols.append((select(measurements(q,ss,uu,A.C,A.c,kc,p,A.A))-old)/h)
        for j in free:
            q=p.copy();q[j]+=h;nv=v[items].copy()
            nv[:,:2]=metrics(w0,ss,uu,A.C,A.c,kc,q);cols.append((select(nv)-old)/h)
        jac=np.stack(cols,1);m=len(active[0])+len(active[1])
        rows=np.c_[jac,np.r_[-np.ones(m),np.zeros(len(old)-m)]]
        rhs=-old+np.r_[np.zeros(m),*[np.full(len(active[j+2]),l) for j,l in enumerate(limit)]]
        step=np.r_[np.full(len(z),.024),np.where(free<len(p)//2,.025,.009)]*trust
        lp=linprog(np.r_[np.zeros(len(step)),1.],A_ub=rows,b_ub=rhs,bounds=[(-d,d) for d in step]+[(0,None)],method='highs')
        if not lp.success:
            print('NO_ACCEPTED_LINEAR_PROPOSAL',lp.message,flush=True);break
        dp=np.zeros_like(p);dp[free]=lp.x[len(z):-1];accepted=False;initial=v[:,:2].max()
        for a in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625,.001953125):
            zz=z+a*lp.x[:len(z)];pp=p+a*dp
            if min(monotone(kc,pp,A.C.vs))<=.1:continue
            nw,nv=price(zz,pp);hi=nv.max(0)
            if max(hi[:2])<initial-1e-7 and np.all(hi[2:]<=limit+3e-12):
                z,p,w,v=zz,pp,nw,nv;done+=1;accepted=True;save(a);trust=min(1.,1.15*trust);break
            for j in range(6):keep[j].update(map(int,np.argpartition(nv[:,j],-6)[-6:]))
        if not accepted:
            trust*=.5
            if trust<.008:break
    del G
    last=newgrid(219,188,.183);f=base(last)
    final=measurements(f.world(z),f.s,f.u,A.C,A.c,kc,p,A.A).max(0)
    print('INDEPENDENT_FINAL_EXACT_POLAR_DISK',final.tolist(),flush=True)
    (out/'independent-final.json').write_text(json.dumps(final.tolist()))

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());sd,wd,td,cd=[np.load(f) for f in sys.argv[2:6]]
    A=Actual(sd,wd,td,cd);out=Path(sys.argv[6]);out.mkdir(exist_ok=True,parents=True)
    def newgrid(nr,nu,offset):
        focus=np.concatenate([seam+np.arange(-9,5)*(1-seam)/17 for seam in cfg['seams']])
        rad=np.unique(np.r_[np.linspace(0,1,31),np.arange(21)/20,(np.arange(nr)+offset)/nr,np.arange(950,1001,2)/1000,focus[(focus>=0)&(focus<=1)]])
        return Grid(A,rad,(np.arange(nu)+.31*offset)*2*np.pi/nu)
    from r940_move_the_true_elliptic_sphere_in_its_frozen_intrinsic_coordinates_with_an_independent_second_material_chart import Bank
    sr=np.array([0.,.031,.171,.389,.399,.555,.831,.965,1.])
    ur=np.arange(13)*2*np.pi/13
    rg,ug=np.meshgrid(sr,ur,indexing='ij')
    ref=Bank(A.E,A.S,A.P,sr,ur,int(wd['radial_count']),int(wd['modes'])).eval(wd['coarse_physical'])
    fine_ref=Bank(A.E,A.S,A.P,sr,ur,int(wd['fine_radial_count']),int(wd['modes']))
    for val,(axis,col) in zip(wd['fine_physical'],fine_ref.cols):ref[:,:,:,axis]+=val*col
    slip=np.max(abs(ref.reshape(-1,6,3)-A.raw(rg.ravel(),ug.ravel())),axis=(0,2))
    if max(slip)>1e-8:raise ArithmeticError('paired input disagrees with original raw world '+str(slip))
    print('ORIGINAL_SIX_VERSUS_POINTWISE',slip.tolist(),flush=True)
    g=newgrid(77,88,.27)
    bv=g.price(g.base).max(0);print('SAME_185_ACTUAL_COMPARISON_FRAME',bv.tolist(),flush=True)
    best=None;rows=[];sizes=[]
    for seam in cfg['seams']:
        g.prepare(seam,(1-seam)*.40)
        choices=[]
        for kx,kz in cfg['bends']:
            g.form(kx,kz)
            for width in cfg['widths']:
                for ten in cfg['tension']:
                    w=g.field(width,ten)
                    try:v=g.price(w).max(0)
                    except (FloatingPointError,ValueError):v=np.full(6,1e5)
                    q=[seam,kx,kz,width,ten,*v.tolist()];rows.append(q)
                    violation=max(0.,max(v[2:5])-.998,v[5]+.025)
                    choices.append((violation,max(v[:2]),q))
        winner=min(choices,key=lambda t:(t[0],t[1]));sizes.append(winner[2])
        print('TRUE_COMPLETE_POLAR_CAP_CANDIDATE',winner[2],flush=True)
    # Only choose a completely priced candidate. Prefer the entire intrinsic flat disk if feasible.
    order=sorted(rows,key=lambda r:(max(0.,max(r[7:10])-.998,r[10]+.025),r[0],max(r[5:7])))
    short=order[:10]+sizes
    fine=newgrid(167,166,.631);current=None;reports=[]
    for rec in sorted(short,key=lambda r:r[0]):
        seam,kx,kz,width,ten=rec[:5]
        if current!=seam:fine.prepare(seam,(1-seam)*.40);current=seam
        fine.form(kx,kz);ww=fine.field(width,ten)
        try:vv=fine.price(ww).max(0)
        except (FloatingPointError,ValueError):vv=np.full(6,1e5)
        report=[*rec[:5],*vv.tolist()];reports.append(report)
        both=np.maximum(vv,np.asarray(rec[5:]))
        if max(both[2:5])<=.9995 and both[5]<=-.020:
            score=(seam,max(both[:2]))
            if best is None or score<best[0]:best=(score,report)
    print('POLAR_SEAM_INDEPENDENT_PRICES',json.dumps(reports),flush=True)
    print('BEST_TRUE_SEWN_OBJECT',json.dumps(None if best is None else best[1]),flush=True)
    (out/'seam-results.json').write_text(json.dumps(dict(baseline=bv.tolist(),per_seam=sizes,fine=reports,best=None if best is None else best[1])))
    if best:
        np.savez(out/'exact-polar-donor-on-the-restored-185-step-world.npz',seam_parameters=np.array(best[1][:5]))
        correct(A,g,fine,cfg,best[1][:5],out,newgrid)
if __name__=='__main__':main()

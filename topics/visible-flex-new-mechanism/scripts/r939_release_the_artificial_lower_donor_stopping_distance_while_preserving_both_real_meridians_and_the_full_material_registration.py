"""Change the radial stopping of the normalized true donor inside the real section model, leaving its mirror widths intact."""
import copy
import numpy as np
from scipy.optimize import linprog
import r939_fit_both_physical_principal_bend_signs_and_the_entire_radius_on_positive_normalized_horizontal_sections_with_two_realized_outer_mirrors as physical
import r939_rebuild_the_lower_focal_layer_from_the_true_extended_negative_shoulder_and_a_positive_blend_of_complete_horizontal_sections as repair

source=physical.source;Jet=source.Jet;phys=repair.phys

def weight(H,w,g,k):
    return np.stack((w*H[0],w*H[1]+g*H[0],w*H[2]+2*g*H[1]+k*H[0],w*H[3],w*H[4]+g*H[3],w*H[5]))

def shoulder_acceleration(world,z,phi):
    inner=world.inner;p=inner.p;s=z-p.lo;vals=source.turn.sl.broad.hard.stopped(s,inner.d)
    if not np.all((s>inner.d)&(s<2*inner.d)):return dict(in_stop=False)
    axes=inner.mirror(z);az=Jet(phi,0.,1.);out=[]
    for second in (True,False):
        P=Jet(p.lo+vals[0],vals[1],0.,vals[2] if second else 0.,0.,0.)
        den=[source.lift(p.left.section(P.a[0],np.full_like(z,a)),P,Jet(0*z)) for a in (0,np.pi/2)]
        j,r=source.pull(p.left,P,az,axes[0]/den[0],axes[1]/den[1]);out.append(source.pack(j,r))
    t=(z-p.lo)/(p.hi-p.lo);wt=(inner.spline(t)@inner.weights)[:,0]
    H=world.support(z,phi);alter=H.copy();alter[2]+=wt*(out[1][2]-out[0][2])
    return dict(in_stop=True,station_slope=vals[1],station_acceleration=vals[2],donor_weight=wt,
                true_hzz=H[2],frozen_acceleration_hzz=alter[2],additive_hzz=H[2]-alter[2])

class Released:
    def __init__(self,w,options):
        self.w=w;self.inner=w.inner;self.original=w.support;self.p=w.p;self.op=options;self.arms=[]
        for d,fade in options['clocks']:
            obj=copy.copy(self.inner);obj.d=d;obj.fade=fade
            obj.freeze=[source.Fixed(w.p.left,w.p.lo+1.5*d,options['angular_freeze']),self.inner.freeze[1]]
            self.arms.append(obj)
        self.weights=np.zeros(len(self.arms))
    def columns(self,z,u):
        out=np.zeros((len(self.arms),6,len(z)));p=self.p;op=self.op
        use=(z>p.lo)&(z<op['end']);z=z[use];u=u[use]
        if len(z)==0:return out
        Z=Jet(z,1.);P=Jet(u,0.,1.);axes=self.inner.mirror(z);H0=self.inner.donor(0,Z,P,axes)
        t=(z-p.lo)/(p.hi-p.lo)
        weights=[(self.inner.spline(t,nu=j)@self.inner.weights)[:,0]/(p.hi-p.lo)**j for j in range(3)]
        stop=1-source.cutoff(Z,op['release'],op['end'])
        lam=Jet(weights[0],weights[1],0.,weights[2],0.,0.)*stop
        for i,arm in enumerate(self.arms):
            V=arm.donor(0,Z,P,axes)-H0
            out[i][:,use]=weight(V,lam.a[0],lam.a[1],lam.a[3])
        return out
    def support(self,z,u):
        H=self.original(z,u)
        if not self.weights.any():return H
        return H+np.einsum('d,din->in',self.weights,self.columns(z,u))

def grid(p,o,nz,nu,phase):
    u=np.unique(np.r_[0.,np.pi/2,np.pi/2-np.array([.005,.015,.033,.065,.09]),(np.arange(nu)+phase)*2*np.pi/nu])
    offsets=np.r_[np.linspace(-.0003,.002,5),np.linspace(.002,.009,58),np.linspace(.009,.11,53),
                  np.linspace(.11,o['end']-p.lo,18)]
    z=np.unique(np.r_[p.lo+offsets,np.linspace(.0449,o['end']+.003,nz)])
    z,u=np.meshgrid(z,u,indexing='ij');return z.ravel(),u.ravel()

def sample(m,z,u):
    F=[];G=[]
    for i in range(0,len(z),600):
        s=slice(i,i+600);F.append(m.original(z[s],u[s]));G.append(m.columns(z[s],u[s]))
    return np.concatenate(F,axis=1),np.concatenate(G,axis=2)

def evaluate(B,V,w,z,u,tab,affine,yaw):
    H=B+np.einsum('d,din->in',w,V);Y=phys.move(repair.spatial(H,z,u),tab,affine,yaw)
    return H,Y

def optimize(B,V,z,u,height,affine,yaw,opt):
    m=len(V);c=np.zeros(m);tab=height.table(z);hist=[]
    def value(b):
        H,Y=evaluate(B,V,b,z,u,tab,affine,yaw);k=abs(Y['K']).max(axis=1);rad=np.linalg.norm(Y['X'],axis=1)
        return dict(peak=float(k.max()),where=[z[k.argmax()],u[k.argmax()]],radius=float(rad.max()),rho=float(H[5].min())),Y
    candidates=[];original,_=value(c)
    for x in np.vstack((np.eye(m),np.ones((1,m))/m)):
        row,_=value(x);candidates.append(row)
        if row['rho']>0 and row['radius']<=max(original['radius'],opt['radius'])+.00015 and row['peak']<value(c)[0]['peak']:c=x.copy()
    for it in range(opt['steps']):
        base,Y=value(c);K=Y['K'];priority=np.argsort(-abs(K).max(axis=1));ids=np.unique(np.r_[priority[:800],np.arange(0,len(K),19)])
        z0=z[ids];u0=u[ids];tab0=(tab[0][:,ids],tab[1][:,ids]);D=[]
        for j in range(m):
            dx=np.eye(m)[j]*2e-5
            _,P=evaluate(B[:,ids],V[:,:,ids],c+dx,z0,u0,tab0,affine,yaw)
            _,M=evaluate(B[:,ids],V[:,:,ids],c-dx,z0,u0,tab0,affine,yaw)
            D.append((P['K']-M['K'])/4e-5)
        J=np.stack(D,axis=-1).reshape(-1,m)
        rows=np.r_[np.c_[J,-np.ones(len(J))],np.c_[-J,-np.ones(len(J))],np.r_[np.ones(m),0.][None]]
        rhs=np.r_[-K[ids].ravel(),K[ids].ravel(),1-c.sum()]
        lp=linprog(np.r_[np.zeros(m),1.],A_ub=rows,b_ub=rhs,bounds=[(-a,1-a) for a in c]+[(0,None)],method='highs')
        if not lp.success:raise ArithmeticError(lp.message)
        prefer=(base['peak'],0.);attempts=[]
        for rate in (1.,.55,.22,.07,.02):
            x=c+rate*lp.x[:-1];r,_=value(x);ok=r['rho']>0 and r['radius']<=max(original['radius'],opt['radius'])+.00015
            attempts.append([rate,r['peak'],r['radius'],bool(ok)])
            if ok:prefer=min(prefer,(r['peak'],rate))
        hist.append(dict(baseline=base,epigraph=lp.fun,selected=prefer,attempts=attempts));c+=prefer[1]*lp.x[:-1]
        if prefer[1]==0 or abs(prefer[0]-base['peak'])<2e-6:break
    return c,dict(original=original,unmixed=candidates,selected=value(c)[0],history=hist)

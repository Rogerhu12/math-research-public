"""A compact C2 physical correction with an exact prescribed Hessian at a measured curvature peak."""
import numpy as np
from r885_complete_named_scientific_operands import aid,sha,raw
from r932_common_closed_phase_flow_and_visible_stationary_caps import rotate


def cut(x,width):
    inside=abs(x)<width;r=np.clip(x/width,-1.,1.);w=np.maximum(0.,1-r*r)
    return w**4,np.where(inside,-8*r*w**3/width,0.),np.where(inside,(-8*w**3+48*r*r*w*w)/width**2,0.)


def one(y,p,patch):
    u=y-patch['y'];a=(p-patch['p']+np.pi)%(2*np.pi)-np.pi
    c=np.array(patch['covector']);s=c[0]*u+c[1]*a;sig=patch['sigma']
    e=np.exp(-.5*(s/sig)**2);h=-sig*sig*np.expm1(-.5*(s/sig)**2);hp=s*e;hpp=(1.-(s/sig)**2)*e
    v,vy,vyy=cut(u,patch['wy']);w,wp,wpp=cut(a,patch['wp'])
    g=v*w;gy=vy*w;gp=v*wp
    vals=(h*g,hp*c[0]*g+h*gy,hp*c[1]*g+h*gp,
        hpp*c[0]**2*g+2*hp*c[0]*gy+h*vyy*w,
        hpp*c[0]*c[1]*g+hp*(c[0]*gp+c[1]*gy)+h*vy*wp,
        hpp*c[1]**2*g+2*hp*c[1]*gp+h*v*wpp)
    return np.stack(vals,axis=-1)[...,None]*(patch['lambda']*np.asarray(patch['normal']))


class Repaired:
    def __init__(self,parent,patches):
        self.parent=parent;self.base=parent.base;self.book=parent.book;self.patches=patches
    def tag(self):return ['compact principal-curvature correction on actual two-jet',self.parent.tag(),sha(raw(self.patches))]
    def original(self,*args):return self.parent.original(*args)
    def added_displacement(self):return self.parent.added_displacement()+sum(abs(e['lambda'])*e['sigma']**2 for e in self.patches)
    def orbit(self,y,p,beta):
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float))
        def read():
            add=sum((one(y,p+beta,e) for e in self.patches),np.zeros(y.shape+(6,3)))
            return dict(six=self.parent.orbit(y,p,beta)['six']+rotate(add,beta))
        return self.book.unit('finite curvature repair on the actual full shell',[self.tag(),aid(y),aid(p),beta],read)


def generate(S,grids,diffs,geometry,level):
    offers=[];initial=[]
    for g,d,phys in zip(grids,diffs,geometry,strict=True):
        tau=.03*phys['phases'][0]['diameter']
        for k in range(2):
            val=tau*d.curv[:,k]
            for i in np.flatnonzero(abs(val)>level['bend_trigger']):
                initial.append((abs(val[i]),g,d,tau,int(i),k))
    initial.sort(key=lambda z:-z[0])
    for width in level['bend_widths']:
        patches=[]
        for amount,g,d,tau,i,k in initial:
            y=float(g.y[i]);p=float(g.p[i]);T=d.six[i,1:3]
            wy=min(width/max(1e-10,np.linalg.norm(T[0])),.85*y,.85*(1-y),.18);wp=min(width/max(1e-10,np.linalg.norm(T[1])),1.)
            if wy<2e-5 or wp<.005:continue
            if any(abs(t['y']-y)<=t['wy']+wy and abs((t['p']-p+np.pi)%(2*np.pi)-np.pi)<=t['wp']+wp for t in patches):continue
            direction=d.axes[i,:,k]@d.lg[i];cov=(T@T.T)@direction
            # At this point cov(v)=1, and it vanishes on the other unit principal direction.
            cur=float(d.curv[i,k]);lam=np.sign(cur)*(level['bend_goal']/tau)-cur
            patches.append(dict(y=y,p=p,wy=float(wy),wp=float(wp),sigma=float(width*.17),
                normal=d.n[i].tolist(),covector=cov.tolist(),direction=direction.tolist(),
                original=cur,ratio=float(amount),**{'lambda':float(lam)}))
            if len(patches)>=level['bend_sites']:break
        if not patches:continue
        for factor in (1.,.55):
            use=[dict(e,**{'lambda':factor*e['lambda']}) for e in patches]
            shell=Repaired(S,use);peak=0.;first=0.
            for e in use:
                y=np.array([e['y']]);p=np.array([e['p']]);old=S.orbit(y,p,0.)['six'][0];new=shell.orbit(y,p,0.)['six'][0]
                v=np.array(e['direction']);n=np.array(e['normal'])
                kv=n@(v[0]**2*new[3]+2*v[0]*v[1]*new[4]+v[1]**2*new[5])
                first=max(first,float(np.max(abs(new[:3]-old[:3]))))
                peak=max(peak,float(abs(kv-(e['original']+e['lambda']))))
            if not np.isfinite([first,peak]).all() or first>1.e-9 or peak>2e-8:
                raise ArithmeticError('exact center tangent or curvature formula differs in the actual finite model')
            offers.append((shell,use,dict(width=width,factor=factor,center_first_jet_debit=first,center_curvature_debit=peak)))
    return offers

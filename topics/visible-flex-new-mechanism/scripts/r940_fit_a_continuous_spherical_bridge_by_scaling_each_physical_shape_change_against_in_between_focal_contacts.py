"""Change the terminal shape and material chart, then join it by genuinely time-dependent physical corrections."""
import sys,json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from numpy.polynomial.legendre import Legendre
import r940_move_the_initial_terminal_and_three_quarter_spheres_using_their_actual_unmarked_shape_spectra as pair
prior,actual,prev,joint=pair.prior,pair.actual,pair.prev,pair.joint

class RawGeometry:
    def __init__(self,axes,n):
        e=np.cross(n,np.array([0.,0.,1.]));bad=np.linalg.norm(e,axis=1)<.15
        e[bad]=np.cross(n[bad],np.array([0.,1.,0.]));e/=np.linalg.norm(e,axis=1)[:,None];f=np.cross(n,e)
        self.B=np.empty((6,len(n),len(axes)));off=0
        for j in range(7):
            pol=Legendre.basis(j);ax=axes[off:off+2*j+1];sub=slice(off,off+len(ax))
            x=n@ax.T;u=e@ax.T;v=f@ax.T;d=pol.deriv()(x);dd=pol.deriv(2)(x);z=pol(x);b=z-x*d
            for a,col in zip(self.B,(z,d*u,d*v,b+dd*u*u,dd*u*v,b+dd*v*v)):a[:,sub]=col
            off+=len(ax)
    def budget(self,sc):
        u,g,h,a,b,c=self.B@sc.c;x=g/u;y=h/u;v=1+x*x+y*y
        trace=(a+c-(a*x*x+2*b*x*y+c*y*y)/v)/np.sqrt(v)
        gap=np.sqrt(np.maximum(0.,trace**2-4*(a*c-b*b)/v**2))
        kp=(trace+gap).max()/2;km=(gap-trace).max()/2
        return np.array([sc.s/max(kp,1e-12)+sc.d,sc.s/max(km,1e-12)-sc.d,sc.s/np.max(u*np.sqrt(v))+sc.d])

def mix(t,values):
    pos=t*(len(values)-1);j=min(int(pos),len(values)-2);s=pos-j
    return (1-s)*values[j]+s*values[j+1]

def late(t):
    x=max(0.,min(1.,4*t-3.));return x*x*(3-2*x)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    get=lambda z:np.load(next(root.rglob(z)));par=get('changed-complete-registered-three-integral-movie.npz')
    cur=get('complete-three-integral-contact-corrected-spherical-motion.npz');base=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    h=get('complete-sampled-physical-bridge-and-new-material-layers.npz');last=get('independent-sixty-five-times-of-the-restored-spectral-spheres.npz')
    axes=get('analytic-reciprocal-sphere-6-0.npz')['axes'];m=joint.Model(6);m.centers=list(np.split(axes,np.cumsum([2*j+1 for j in range(6)])))
    donor=h['donor'];goal=float(h['target']);delta=float(h['delta']);ref=h['reference']
    def quadrature(q):
        angles,weights=joint.quad(q);return angles,weights,m.tab(angles)
    ang,w,tab=quadrature(cfg['quadrature'])
    def sec(c):
        c=prev.fit_mass(c,donor,tab,w,goal)[0];return prev.Section(m,c,delta,tab,w,donor,ref)
    first=sec(h['coeff'][0]);D0=first.s*actual.diameter(m,first.c,ang)[0]+2*first.d;R=D0/10+cfg['reserve']
    targetmark=.3*D0+cfg['mark_slack'];C=joint.sphere(cfg['map_level'])[0];guard=joint.sphere(cfg['geometry'])[0];raw=RawGeometry(axes,guard);gt=m.tab(guard)
    s=sec(h['coeff'][-1]);small=guard[::max(1,len(guard)//84)];comp=RawGeometry(axes,small).budget(s);kappa,support=joint.physical(m,s.c,small)[-2:];check=np.array([s.s/max(1e-12,kappa.max())+s.d,-s.s/min(-1e-12,kappa.min())-s.d,s.s*support.min()+s.d])
    assert np.max(abs(comp-check))<2e-8,(comp,check)
    ids=np.where(last['weights'].max(0)>1e-7)[0];bank=last['material'][ids];nn=joint.sphere(cfg['work'])[0]
    n=np.vstack((nn,bank));ww=np.zeros((2,len(n)));ww[:,len(nn):]=last['weights'][:,ids];ww/=ww.sum(1)[:,None]
    g0,x0,_=first.metric(n);L=np.linalg.inv(np.linalg.cholesky(g0));p,J=pair.maps(par,cur,base,n,1.)
    nshape=len(donor)-1;nk=nshape+2*len(C);joint.measures=prev.marked;steps=[];history=[]
    eig0=prior.spectrum(first,cfg['eigen_level'],8,False)[0]
    def score(val,e):return val['peak']+cfg['eig_weight']*np.max(abs(e))+cfg['mark_weight']*max(0,targetmark-min(val['mag']))
    for it in range(cfg['steps']):
        start=joint.evaluate(s,p,J,L,x0,ww,C,True);ev,_,je=prior.spectrum(s,cfg['eigen_level'],8,True);er=np.log(ev/eig0)
        ej=np.pad(je/ev[:,None],((0,0),(0,nk-nshape)));allg=actual.guards(s,gt,R);ix=np.unique(np.argpartition(allg,24,axis=0)[:24].ravel())
        G,jg=actual.guards(s,m.tab(guard[ix]),R,True);jg=np.pad(jg.reshape(-1,nshape),((0,0),(0,nk-nshape)))
        def block(A,k):
            sl=np.zeros((len(A),4));sl[:,k]=-1;return np.c_[A,-A,sl]
        A=np.vstack((block(start['J'],0),block(-start['J'],0),block(ej,1),block(-ej,1),block(-jg,2),block(-start['mJ'],3),np.r_[np.ones(2*nk),0,0,0,0][None]))
        b=np.r_[-start['res'],start['res'],-er,er,G.ravel(),start['mag']-targetmark,cfg['trust']]
        limits=[(0,cfg['physical_step'])]*nshape+[(0,cfg['map_step'])]*(nk-nshape)
        lp=linprog(np.r_[np.full(2*nk,.002),1.,cfg['eig_weight'],100.,cfg['mark_weight']],A_ub=csr_matrix(A),b_ub=b,bounds=limits+limits+[(0,None)]*4,method='highs')
        if not lp.success:break
        step=lp.x[:nk]-lp.x[nk:2*nk];accepted=False
        for a in 2.**-np.arange(12):
            cc=s.c.copy();cc[1:]+=a*step[:nshape]
            try:ns=sec(cc)
            except ValueError:continue
            if min(raw.budget(ns))<R:continue
            pp,jj=joint.compose(p,J,C,a*step[nshape:]);v=joint.evaluate(ns,pp,jj,L,x0,ww,C)
            if min(v['mag'])<min(targetmark,min(start['mag']))-1e-7:continue
            e=np.log(prior.spectrum(ns,cfg['eigen_level'],8,False)[0]/eig0)
            if score(v,e)>=score(start,er)-1e-6:continue
            p,J,s=pp,jj,ns;steps.append(a*step[nshape:]);history.append([v['peak'],max(abs(e)),*v['mag'],a]);accepted=True;break
        if not accepted:break
    steps=np.asarray(steps).reshape(-1,2*len(C));dc=s.c-h['coeff'][-1]
    print('NEW TERMINAL WORLD AND CLOCK',len(steps),D0,R,history[-1:] if history else [],raw.budget(s),flush=True)
    np.savez_compressed(out/'new-terminal-physical-sphere-and-registered-clock.npz',coeff=s.c,steps=steps,history=history,centers=C,delta=delta,reference=ref)
    del gt
    # All interpolation is on physical coefficients; every actual blended field solves its own mass equation.
    def cfield(t,mul):return (1-mul)*mix(t,cur['coeff'])+mul*(mix(t,h['coeff'])+late(t)*dc)
    def bval(t,a):return min(raw.budget(sec(cfield(t,a))))
    def admissible(t):
        if t in (0,1):return 1.,bval(t,1.)
        a=1.;rr=bval(t,a)
        if rr>=R:return a,rr
        prev_a=1.;best=(a,rr)
        for k in range(1,17):
            a=1-k/16;rr=bval(t,a)
            if rr>best[1]:best=(a,rr)
            if rr>=R:
                hi=prev_a
                for _ in range(5):
                    mid=(a+hi)/2;m=bval(t,mid)
                    if m>=R:a=mid;rr=m
                    else:hi=mid
                return a,rr
            prev_a=a
        return best
    knots=np.linspace(0,1,cfg['stations']);vs=[admissible(t) for t in knots];alphas=np.array([v[0] for v in vs])
    print('TRUE PHYSICAL INTERVAL ADMISSION',alphas.min(),np.min([v[1] for v in vs]),int(np.sum(alphas<1.)),flush=True)
    for level in range(cfg['adaptive']):
        extra=[];vals=[]
        for i in range(len(knots)-1):
            t=(knots[i]+knots[i+1])/2;a=(alphas[i]+alphas[i+1])/2;rad=bval(t,a)
            if rad<R-.002:
                chosen,z=admissible(t);extra.append(t);vals.append(chosen)
        if not extra:break
        old=np.r_[knots,extra];order=np.argsort(old);knots=old[order];alphas=np.r_[alphas,vals][order]
        print('ADDED GENUINE INTERVAL CONTACTS',level,len(extra),len(knots),flush=True)
    np.savez_compressed(out/'actual-time-dependent-physical-coefficient-bridge.npz',knots=knots,amplitudes=alphas,end_correction=dc,old=h['coeff'],base=cur['coeff'],target=goal,donor=donor,reference=ref,delta=delta)
    a,w,tab=quadrature(cfg['fine']);first=sec(h['coeff'][0]);n=joint.sphere(cfg['validation'])[0];g0,x0,_=first.metric(n);L=np.linalg.inv(np.linalg.cholesky(g0))
    D0=first.s*actual.diameter(m,first.c,a)[0]+2*first.d;fine=RawGeometry(axes,joint.sphere(cfg['final_geometry'])[0]);rows=[];spect=[]
    times=np.unique(np.r_[knots,(knots[:-1]+knots[1:])/2,np.linspace(0,1,cfg['validation_times'])]);C0=h['centers']
    for t in times:
        amp=np.interp(t,knots,alphas);sc=sec(cfield(t,amp));i=min(31,int(t*32));g=t*32-i
        pp,jj=pair.maps(par,cur,base,n,t);pp,jj=joint.fixed_layers(pp,jj,C0,h[f'layer_{i}'],1-g);pp,jj=joint.fixed_layers(pp,jj,C0,h[f'layer_{i+1}'],g)
        pp,jj=joint.fixed_layers(pp,jj,C,steps,late(t));H,X,_=sc.metric(pp);B=joint.gram(joint.local_frame(pp),jj)@L.transpose(0,2,1)
        ev=np.linalg.eigvalsh(joint.gram(B,H@B));rows.append([t,amp,ev.min(),ev.max(),*fine.budget(sc),sc.positive-goal])
        if abs(t*8-round(t*8))<1e-10:spect.append(prior.spectrum(sc,4,8,False)[0])
    wt,mag=actual.measures(x0,X,240);ar=np.array(rows);sp=np.array(spect);td=sc.s*actual.diameter(m,sc.c,a)[0]+2*sc.d
    print('COMPLETE CORRECTED SPHERICAL PATH',json.dumps(dict(D0=D0,Dend=td,steps=len(steps),stations=len(knots),times=len(times),radii=ar[:,4:7].min(0).tolist(),rneed=.1*D0,signs=mag.tolist(),mneed=.3*D0,
        metric=[ar[:,2].min(),ar[:,3].max()],peak_times=[ar[ar[:,2].argmin(),0],ar[ar[:,3].argmax(),0]],spectrum=np.max(abs(np.log(sp/sp[:1]))),mass=np.max(abs(ar[:,-1])),second=sp[:,1].tolist())),flush=True)
    np.savez_compressed(out/'complete-new-physical-curvature-stations-and-metric-validation.npz',rows=ar,weights=wt,material=n,spectra=sp)
if __name__=='__main__':main()

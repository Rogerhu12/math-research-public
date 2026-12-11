"""A centrally odd true ambient deformation that translates the two separate Hu crowns."""
import json
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import least_squares

import r940_move_one_actual_cartesian_hu_cap_and_its_complete_material_longitudes_with_two_common_signed_rigid_witnesses as shared
from r940_release_a_full_registered_cartesian_cap_through_an_odd_horizontal_disk_map_and_two_independent_vertical_profiles import Ambient,constant,mul,unary
actual=shared.actual


def inverse_root(a):
    val=a[0]**(-.5)
    return unary(a,val,-.5*val**3,.75*val**5)


def horizontal(Y,b):
    if np.count_nonzero(b)==0:return Y
    Z=Y[:,:,2]/.47
    v=mul(Z,inverse_root(constant(mul(Z,Z),1.)))
    v3=mul(v,mul(v,v))
    bx=b[0]*v+b[2]*v3;by=b[1]*v+b[3]*v3
    den=inverse_root(constant(mul(bx,bx)+mul(by,by),1.))
    x=Y[:,:,0]/Ambient.radius;y=Y[:,:,1]/Ambient.radius;s=mul(x,x)+mul(y,y)
    h=np.maximum(1.-s[0],0.);chi=unary(s,h**3,-3*h*h,6*h)
    factor=.53*Ambient.radius*mul(chi,den)
    return np.stack((Y[:,:,0]+mul(factor,bx),Y[:,:,1]+mul(factor,by),Y[:,:,2]),axis=-1)


class Cap:
    def __init__(self,base):
        self.base=base
        self.b=np.zeros(4)
    def __getattr__(self,k):return getattr(self.base,k)
    def apply(self,co):return horizontal(self.base.apply(co),self.b)


def make_cap(bank):
    return {t:(Cap(v[0]),Cap(v[1]),*v[2:]) for t,v in bank.items()}


def set_move(bank,t,v):
    b=(t*t*(3-2*t))*v
    bank[t][0].b=b;bank[t][1].b=b


def run(c,parent,make,geometry,rr):
    prior=json.loads(next(parent.rglob('full-registered-shape-and-two-signed-global-poses-of-the-hu-caps.json')).read_text())
    if len(prior['fits'])!=4 or len(prior['independent'])!=5:raise ValueError('all four preceding physical and material fits are required')
    goal=.3*2.70259
    def quality(cand):
        rows=cand['sections'];w=min(q['lower'] for q in rows[-1]['witnesses'])
        return max(r['gram'] for r in rows)+max(r['focal'] for r in rows)+max(r['ordinary'] for r in rows)+max(r['opposite'] for r in rows)+25*max(0.,goal-w)
    selected=min(prior['independent'],key=quality);label=selected['label']
    if label=='retained':seed=np.r_[prior['parent'],np.zeros(3)]
    else:
        v=next(v for v in prior['fits'] if label=="s%d-%d"%(v['seed'],v['stage']))
        seed=np.asarray(v['coefficients'])
    old=seed.copy();seed=np.r_[seed,np.zeros(4)]
    rows=selected['sections'];hot=[max(rows,key=lambda q:q[k])['t'] for k in ('focal','ordinary','opposite','gram')]
    times=sorted(set([0.,.33,.55,.80,1.]+hot))
    report=dict(parent=label,parent_coefficients=old.tolist(),trials=[],independent=[])
    path=c['out']/'opposite-physical-crown-shifts-and-their-actual-full-signed-registration.json'
    def save():
        tmp=path.with_suffix('.partial');tmp.write_text(json.dumps(report,separators=(',',':')));tmp.replace(path)
    def measured(q,t,bank,weights=None):
        set_move(bank,t,q[16:])
        physical,stat=geometry(t,bank,q[:13])
        g1,g2,y,x=shared.registered(bank[t],t,q[:16])
        if t==1.:
            x,y=shared.marks(x,y)
            if weights is None:weights=[shared.make_weights(x,y,s,36) for s in (1,-1)]
            signed=[shared.signed_rms(x,y,s,w) for s,w in zip((1,-1),weights)]
        else:signed=[]
        return (g1,g2,*physical[2:]),stat,signed,weights
    train=make_cap(make(79,48,rr,times))
    test5=np.array([.81,-.57,.73,-.59])
    block=train[1.][0].base.apply(old[:13]);X=horizontal(block,test5)
    sites=np.flatnonzero((np.linalg.norm(block[0,:,:2],axis=1)<.83)&(np.linalg.norm(block[1],axis=1)>.05))
    if not len(sites):raise ArithmeticError('no real interior spot to check the new two-jet')
    p=sites[len(sites)//2];u=np.array([.76,-.39])
    t0=u@block[1:3,p];h0=np.array([u[0]**2,2*u.prod(),u[1]**2])@block[3:,p]
    a=u@X[1:3,p];b=np.array([u[0]**2,2*u.prod(),u[1]**2])@X[3:,p]
    def point(x):
        v=x[2]/np.hypot(.47,x[2]);w=test5[:2]*v+test5[2:]*v**3
        chi=max(0.,1.-np.dot(x[:2],x[:2])/Ambient.radius**2)**3
        return x+np.r_[.53*Ambient.radius*chi*w/np.sqrt(1+w@w),0.]
    pos=block[0,p];ds=1.6e-4/(1+np.linalg.norm(t0));q1=point(pos+ds*t0+.5*ds*ds*h0);q0=point(pos-ds*t0+.5*ds*ds*h0)
    err=[float(np.linalg.norm((q1-q0)/(2*ds)-a)/(1+np.linalg.norm(a))),float(np.linalg.norm((q1+q0-2*point(pos))/ds**2-b)/(1+np.linalg.norm(b)))]
    if max(err)>2e-5:raise ArithmeticError(('spatial two-jet disagreement',err))
    report['true_cartesian_jet_errors']=err;save()
    offsets=[]
    for phi in np.arange(12)*np.pi/6:
        for length in (.4,1.2,2.3):
            d=length*np.array([np.cos(phi),np.sin(phi)])
            offsets.append(np.r_[old,d,-.32*d])
    def seed_cost(q):
        terms,stat,both,_=measured(q,1.,train)
        return sum(max(0.,a.max()-(0 if j<2 else 1)) for j,a in enumerate(terms))+31*max(0.,goal-min(both))+7*max(0.,.27-stat['centered_radius'])
    starts=sorted([seed,*offsets],key=seed_cost)
    candidates=[starts[0],next(q for q in starts if np.linalg.norm(q[16:]-starts[0][16:])>.35)]
    lo=np.r_[[-.88,-1.6,-2,-1.5,-2,-2,-2,-3,-3,-3,-3,-.8,-.8],[-4.1]*3,[-4.]*4]
    hi=np.r_[[1.32,1.6,2,1.5,2,2,2,3,3,3,3,.8,.8],[4.1]*3,[4.]*4]
    for k,q in enumerate(candidates):
        for stage in range(2):
            weights=measured(q,1.,train)[3]
            active=np.arange(16,20) if stage==0 else np.arange(20)
            def expand(v):
                full=q.copy();full[active]=v;return full
            def residual(v):
                full=expand(v);vec=[]
                for t in times[1:]:
                    ts,info,signed,_=measured(full,t,train,weights)
                    for j,measure in enumerate(ts):
                        u=np.maximum(0.,measure-(0 if j<2 else 1))
                        vec.extend(np.sort(np.partition(u,-6)[-6:])/np.sqrt(6))
                    vec.extend([3*abs(info['area_ratio']-1),7*max(0.,.270259-info['centered_radius']),7*max(0.,.540518-info['outward_center']),max(0.,info['rim']-1)])
                    if t==1.:vec.extend(47*max(0.,goal-s) for s in signed)
                return np.r_[vec,.035*(full[:16]-old),.03*full[16:]]
            opt=least_squares(residual,q[active],bounds=(lo[active],hi[active]),max_nfev=12,ftol=4e-5,xtol=3e-5,gtol=3e-6,diff_step=4e-5)
            q=expand(opt.x);_,_,marks,_=measured(q,1.,train)
            report['trials'].append(dict(seed=k,stage=stage,coefficients=q.tolist(),both=marks));save()
            print('OPPOSITE HORIZONTAL CROWNS ON THE TRUE HU CAP',k,stage,q[16:],marks,flush=True)
    rr=np.unique(np.r_[rr,np.linspace(.00135,1.059,83),np.array(c['Plate'].SPANS).ravel()])
    fine_t=sorted(set(times+[.105,.195,.425,.657,.867,.945]));fine=make_cap(make(177,128,rr,fine_t))
    for label,q in [('parent',seed)]+[('s%d-%d'%(z['seed'],z['stage']),np.asarray(z['coefficients'])) for z in report['trials']]:
        rows=[]
        for t in fine_t:
            ts,info,marks,_=measured(q,t,fine)
            rows.append(dict(t=t,gram=float(max(ts[0].max(),ts[1].max())),focal=info['focal'],opposite=info['opposite'],ordinary=info['ordinary'],
                             rim=info['rim'],area=info['area_ratio'],radius=info['centered_radius'],center=info['outward_center'],signed=marks))
        report['independent'].append(dict(label=label,sections=rows));save()
        print('INDEPENDENT CROWN SHIFTS AND PROTECTED RIMS',label,{k:max(z[k] for z in rows) for k in ('gram','focal','opposite','ordinary','rim')},rows[-1]['signed'],flush=True)


if __name__=='__main__':
    p=Path(sys.argv[-1]);actual.world.main(sys.argv[1:-1],experiment=lambda c:actual.run(c,p,continuation=run))

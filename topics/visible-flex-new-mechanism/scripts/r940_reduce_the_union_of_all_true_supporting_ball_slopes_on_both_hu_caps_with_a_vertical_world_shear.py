"""Continue the actual patched Hu cap with a centrally odd two-dimensional world shear."""
import json
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import least_squares

import r940_match_the_true_registered_tangent_metric_and_both_principal_curvatures_on_moving_hu_cap_patches as patch
actual=patch.actual;shared=patch.shared;shift=patch.shift
P_MAX=.216462564
PORT=1.06
H=.315


def areas(z,normal,r,count):
    pos=z[0];centers=pos+r*normal;angles=2*np.pi*(np.arange(count)+.5)/count
    w=np.stack((np.cos(angles),np.sin(angles)),axis=1)
    result=[];owners=[]
    for radius,Y in ((0.,pos),(r,centers)):
        horiz=np.linalg.norm(Y[:,:2],axis=1)
        use=np.flatnonzero((Y[:,2]-radius<H)&((horiz+radius<PORT-1e-5) if radius else np.ones(len(Y),bool)))
        values=np.zeros(count);who=np.full(count,-1)
        for a in range(0,len(use),512):
            idx=use[a:a+512];xx=Y[idx];dy=xx[:,2:3]-H
            # Every direction in the angular cell has d no larger than this value.
            d=PORT-xx[:,:2]@w.T+horiz[idx,None]*np.pi/count
            if radius:
                den=d*d+dy*dy
                v=1-(radius*dy+d*np.sqrt(np.maximum(0.,den-radius*radius)))/den
            else:v=np.where(d>0.,1-d/np.hypot(d,dy),1.)
            j=np.argmax(v,axis=0);vv=v[j,np.arange(count)];hit=vv>values
            who[hit]=idx[j[hit]];values=np.maximum(values,vv)
        result.append(values);owners.append(who)
    combined=np.maximum(result[0],result[1])
    winner=np.where(result[0]>result[1],owners[0],owners[1])
    return [float(2*np.pi*q.mean()) for q in [*result,combined]],winner


def initial_eligible(block,flag):
    P=block[1];j=P.initial_registered.reshape(6,-1,3).transpose(1,0,2)
    t=j[:,1:3];n=flag*np.cross(t[:,0],t[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    b=np.einsum('qij,qj->qi',j[:,3:],n)[:,[0,1,1,2]].reshape(-1,2,2)
    W=np.linalg.inv(np.linalg.cholesky(t@t.swapaxes(1,2)));ev=np.linalg.eigvalsh(W@b@W.swapaxes(1,2))
    return ev[:,0]>=-3e-6,ev[:,0]>3e-6


def material_support(points,eligible,centers,r,count):
    # A finite comparison of actual registered labels; this is a selection diagnostic.
    loose,strict=eligible
    w=np.stack((np.cos(2*np.pi*np.arange(count)/count),np.sin(2*np.pi*np.arange(count)/count)))
    keep=np.linalg.norm(centers[:,:2],axis=1)+r<PORT-1e-5
    C=centers[keep];xy=points[:,:2]@w;cy=C[:,:2]@w
    worst=np.zeros(2);owner=[-1,0.,0.]
    for slope in (0.,.10,.25,.46,.76,1.25):
        h=points[:,2:3]-slope*xy
        full=h.min(axis=0)
        if len(C):full=np.minimum(full,(C[:,2:3]-slope*cy).min(axis=0)-r*np.hypot(1.,slope))
        for k,mask in enumerate((loose,strict)):
            tested=h[mask].min(axis=0) if mask.any() else np.full(count,np.inf)
            mark=np.minimum(H-PORT*slope,tested)
            d=(mark-full)/np.hypot(1.,slope);ix=int(np.argmax(d))
            if d[ix]>worst[k]:
                worst[k]=d[ix]
                if k==0:owner=[ix,float(slope),float(worst[k])]
    return [float(v) for v in worst],owner



def choose_centers(bank,old,r,flag):
    proposed=[]
    for t,block in bank.items():
        if t<=0:continue
        y=block[0].apply(None)
        n=flag*np.cross(y[1],y[2]);n/=np.linalg.norm(n,axis=1)[:,None]
        mass,owner=areas(y,n,r,48);ix,counts=np.unique(owner[owner>=0],return_counts=True)
        if len(ix):
            for j in np.argsort(-counts)[:6]:proposed.append((1.+mass[2]+counts[j]/48,y[0,ix[j],:2].copy()))
        site=np.argmin(y[0,:,2]);proposed.append((.9-y[0,site,2],y[0,site,:2].copy()))
        _,_,focal,_,_=actual.geometry(y,block[2],block[3],block[4],r,flag)
        for i in np.argsort(-focal)[:3]:proposed.append((.55+.17*focal[i],y[0,i,:2].copy()))
    centers=[]
    for _,xy in sorted(proposed,key=lambda q:-q[0]):
        if xy[0]<-.001 or (abs(xy[0])<=.001 and xy[1]<0):xy=-xy
        radial=np.linalg.norm(xy);width=min(.43,.92*(actual.Ambient.radius-radial))
        if radial<.045 or width<.085:continue
        if any(min(np.linalg.norm(xy-z[:2]),np.linalg.norm(xy+z[:2]))<.105 for z in centers):continue
        centers.append(np.r_[xy,width])
        if len(centers)==8:break
    if not centers:raise ArithmeticError('no interior rolling center or curvature site')
    return np.asarray(centers)


def potential(y,centers,r):
    jets=[]
    for x0,y0,h in centers:
        q=np.zeros(y.shape[:2])
        for sign in (1.,-1.):
            x=actual.constant(y[:,:,0],-sign*x0);z=actual.constant(y[:,:,1],-sign*y0)
            s=(actual.mul(x,x)+actual.mul(z,z))/(h*h);w=np.maximum(0.,1-s[0])
            q+=(sign*h*h/r)*actual.unary(s,w**4,-4*w**3,12*w*w)
        jets.append(q)
    return np.stack(jets,axis=-1)


class Vertical:
    def __init__(self,obj,centers,r):
        self.obj=obj;self.base=obj.apply(None);self.field=potential(self.base,centers,r)
        self.co=np.zeros(len(centers))
    def __getattr__(self,k):return getattr(self.obj,k)
    def apply(self,unused):
        y=self.base.copy();y[:,:,2]+=self.field@self.co
        return y


def run(c,parent,make,geometry,rr):
    prior=json.loads(next(parent.rglob('actual-continuous-metric-and-principal-curvature-hu-world-patches.json')).read_text())
    if len(prior['fields'])!=3 or len(prior['independent'])<2:raise ValueError('fitted patch coefficients were not preserved')
    # Retain the actual finite patch with the smallest audited spectral error.
    winner=min(prior['independent'],key=lambda v:max(s['gram'] for s in v['sections']))
    ix=int(winner['field']);gain=float(winner['gain'])
    if gain<=0:raise ValueError('the independent grid did not select a nonzero patch')
    old=np.asarray(prior['coefficients']);knots=np.asarray(prior['knots']);groups=prior['fields'][ix]['groups']
    stats=winner['sections'];hot=[max(stats,key=lambda q:q[k])['t'] for k in ('gram','focal','ordinary','opposite')]
    times=np.unique(np.r_[0.,.25,.5,.75,1.,hot])
    def parent_bank(n,nu,rs,tt):
        real=shift.make_cap(make(n,nu,rs,tt));bank=patch.install(real,old,knots,groups)
        for rec in bank.values():
            for k in rec[:2]:k.gain=gain
        return bank
    basic=parent_bank(81,48,rr,times)
    r=c['tube'];flag=c['flag'];sites=choose_centers(basic,old,r,flag);m=len(sites)
    def bank_of(basic):
        return {t:(Vertical(v[0],sites,r),Vertical(v[1],sites,r),*v[2:]) for t,v in basic.items()}
    bank=bank_of(basic)
    report=dict(patch_field=ix,patch_gain=gain,centers=sites.tolist(),steps=[],independent=[])
    p=c['out']/'whole-directional-gauss-budget-with-real-crown-foot-shears.json'
    def save():
        tmp=p.with_suffix('.partial');tmp.write_text(json.dumps(report,separators=(',',':')));tmp.replace(p)
    def values(q,bank,t,count,weights=None):
        u=t*t*(3-2*t);co=u*q[:m]+u*(1-u)*q[m:]
        for row in bank[t][:2]:row.co=co
        phys,stat=geometry(t,bank,old[:13]);a,b,y,x=shared.registered(bank[t],t,old[:16])
        obj=bank[t][0].apply(None);N=flag*np.cross(obj[1],obj[2]);N/=np.linalg.norm(N,axis=1)[:,None]
        mass,owner=areas(obj,N,r,count);j=np.argmin(obj[0,:,2])
        P=bank[t][1]
        if not hasattr(P,'positive_initial_tags'):P.positive_initial_tags=initial_eligible(bank[t],flag)
        source,tag=material_support(y,P.positive_initial_tags,obj[0]+r*N,r,12 if count<100 else 72)
        summary=dict(t=float(t),gram=float(max(a.max(),b.max())),focal=stat['focal'],opposite=stat['opposite'],ordinary=stat['ordinary'],rim=stat['rim'],
                     area=stat['area_ratio'],mass=mass,signed_material_support=source,support_direction=tag,height=float(obj[0,j,2]),radius_at_low=float(np.linalg.norm(obj[0,j,:2])),
                     centered=stat['centered_radius'],external=stat['outward_center'])
        if t==1.:
            x,y=shared.marks(x,y)
            if weights is None:weights=[shared.make_weights(x,y,sg,40) for sg in (1,-1)]
            summary['signed']=[shared.signed_rms(x,y,sg,w) for sg,w in zip((1,-1),weights)]
        return (a,b,*phys[2:]),summary,weights
    trial=next(t for t in times if t>0)
    ref=bank[trial][0];idx=np.argmax(np.max(abs(ref.field[0]),axis=1))
    baseline=ref.base[:,idx:idx+1].copy()
    drift=np.sin(1.+np.arange(m))*.17
    def eval_point(x):
        v=x[2]
        for (xc,yc,width),amp in zip(sites,drift):
            for sg in (-1.,1.):
                rr=np.sum((x[:2]-sg*np.array([xc,yc]))**2)/(width*width)
                v+=amp*(sg*width*width/r)*max(0.,1.-rr)**4
        return np.r_[x[:2],v]
    axis=np.array([.53,-.76]);dx=axis@baseline[1:3,0]
    hess=np.array([axis[0]**2,2*axis.prod(),axis[1]**2])@baseline[3:,0]
    ref.co=drift;jet=ref.apply(None)[:,idx];ref.co=np.zeros(m)
    x0=baseline[0,0]
    exact1=axis@jet[1:3];exact2=np.array([axis[0]**2,2*axis.prod(),axis[1]**2])@jet[3:]
    checks=[]
    for step in (3e-4,1.2e-4,5e-5):
        eps=step/(1+np.linalg.norm(dx))
        p1=eval_point(x0+eps*dx+.5*eps**2*hess);p0=eval_point(x0-eps*dx+.5*eps**2*hess)
        delta1=np.linalg.norm((p1-p0)/(2*eps)-exact1)/(1+np.linalg.norm(exact1))
        delta2=np.linalg.norm((p1+p0-2*eval_point(x0))/eps**2-exact2)/(1+np.linalg.norm(exact2))
        checks.append([float(delta1),float(delta2)])
    report['shear_jet_check']=checks
    if all(a>1e-6 or b>7e-5 for a,b in checks):raise ArithmeticError(('the new physical shear jets failed',checks))
    save()
    q=np.zeros(2*m)
    for stage in range(3):
        _,_,weights=values(q,bank,1.,40)
        def fun(v):
            out=[]
            for t in times[1:]:
                vals,info,_=values(v,bank,t,36,weights)
                for j,z in enumerate(vals):
                    score=np.maximum(0.,z-(0. if j<2 else 1.))
                    out.extend(np.sort(np.partition(score,-6)[-6:])/np.sqrt(6))
                out.extend([8*info['signed_material_support'][0],12*max(0.,info['mass'][2]-P_MAX),9*max(0.,.073845-info['height']),
                     5*max(0.,.270259-info['centered']),4*max(0.,.540518-info['external']),2*abs(info['area']-1),max(0.,info['rim']-1)])
                if t==1.:out.extend((37. if stage<2 else 60.)*max(0.,.810777-w) for w in info['signed'])
            return np.r_[out,.06*v]
        fit=least_squares(fun,q,bounds=(-.75,.75),max_nfev=13,ftol=4e-5,xtol=3e-5,gtol=2e-6,diff_step=3e-5)
        q=fit.x.copy();_,one,_=values(q,bank,1.,72)
        report['steps'].append(dict(controls=q.tolist(),terminal=one));save()
        print('TRUE VERTICAL FIELD SELECTED FROM ALL SUPPORTING SLOPES',stage,one,flush=True)
    fine_r=np.unique(np.r_[rr,np.linspace(.0014,1.059,88),np.array(c['Plate'].SPANS).ravel()]);ft=np.unique(np.r_[knots,times,.58*knots[1:]+.42*knots[:-1]])
    fine=bank_of(parent_bank(181,128,fine_r,ft))
    for label,u in [('parent',np.zeros(2*m))]+[('step-%d'%j,np.array(v['controls'])) for j,v in enumerate(report['steps'])]:
        rows=[values(u,fine,t,192)[1] for t in ft]
        report['independent'].append(dict(label=label,sections=rows));save()
        print('INDEPENDENT HU ALL-SLOPE UNION AND FULL REGISTERED COST',label,
              {k:max(v[k] for v in rows) for k in ('gram','focal','opposite','ordinary','rim')},
              max(v['mass'][2] for v in rows),max(v['signed_material_support'][0] for v in rows),min(v['height'] for v in rows),rows[-1]['signed'],flush=True)


if __name__=='__main__':
    p=Path(sys.argv[-1]);actual.world.main(sys.argv[1:-1],experiment=lambda c:actual.run(c,p,continuation=run))

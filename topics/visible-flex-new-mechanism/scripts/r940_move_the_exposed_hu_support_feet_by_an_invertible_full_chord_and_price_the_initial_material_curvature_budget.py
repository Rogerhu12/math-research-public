"""Move the actual Hu supporting feet along full horizontal chords, preserving both rigid rims."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares

import r940_reduce_the_union_of_all_true_supporting_ball_slopes_on_both_hu_caps_with_a_vertical_world_shear as prev
actual=prev.actual;shared=prev.shared;shift=prev.shift;patch=prev.patch


def potentials(y,axis,sites):
    z=y[:,:,2];v=y[:,:,0]*(-axis[1])+y[:,:,1]*axis[0];values=[]
    for vc,zc,h,k in sites:
        phi=np.zeros_like(z)
        for sg in (-1.,1.):
            a=actual.constant(v,-sg*vc)/h;b=actual.constant(z,-sg*zc)/k
            u=-actual.mul(a,a)-actual.mul(b,b);g=np.exp(u[0]);phi+=sg*actual.unary(u,g,g,g)
        values.append(phi)
    return np.stack(values,axis=-1)


class Chords:
    def __init__(self,parent,axis,sites):
        self.parent=parent;self.y=parent.apply(None);self.axis=axis;self.site=sites
        self.loads=potentials(self.y,axis,sites);self.co=np.zeros(len(sites))
    def __getattr__(self,k):return getattr(self.parent,k)
    def apply(self,unused):
        if not np.any(self.co):return self.y
        b=self.loads@self.co
        den=(1+b[0]**2)**(-.5)
        q=actual.unary(b,b[0]*den,den**3,-3*b[0]*den**5)
        x=self.y[:,:,0]/actual.Ambient.radius;y=self.y[:,:,1]/actual.Ambient.radius
        v=-self.axis[1]*x+self.axis[0]*y
        u=self.axis[0]*x+self.axis[1]*y
        v2=actual.mul(v,v)
        for _ in range(3):
            s=v2+actual.mul(u,u);h=np.maximum(0.,1-s[0])
            bump=actual.unary(s,h**3,-3*h*h,6*h)
            u=u+.54*actual.mul(bump,q)
        z=self.y.copy();z[:,:,0]=actual.Ambient.radius*(self.axis[0]*u-self.axis[1]*v)
        z[:,:,1]=actual.Ambient.radius*(self.axis[1]*u+self.axis[0]*v)
        return z


def lower_mass(m,source):
    rates,deficit=source
    return np.maximum(2*.27*m,np.max(np.asarray(m)[...,None]*rates-deficit,axis=-1))


def exposed_cost(y,n,r,source,count=24):
    theta=2*np.pi*(np.arange(count)+.5)/count;w=np.c_[np.cos(theta),np.sin(theta)]
    X=y[0];C=X+r*n;bound=np.zeros(len(theta));ids=[]
    for rad,feet in ((0.,X),(r,C)):
        length=np.linalg.norm(feet[:,:2],axis=1)
        ok=(feet[:,2]-rad<prev.H)&((length+rad<prev.PORT-1e-5) if rad else np.ones(len(feet),bool))
        indices=np.flatnonzero(ok)
        for part in np.array_split(indices,max(1,(len(indices)+511)//512)):
            if not len(part):continue
            d=prev.PORT-feet[part,:2]@w.T+length[part,None]*np.pi/count
            a=feet[part,2:3]-prev.H;den=a*a+d*d
            if rad:v=1.-(rad*a+d*np.sqrt(np.maximum(0.,den-rad**2)))/den
            else:v=np.where(d>0.,1.-d/np.hypot(d,a),1.)
            bound=np.maximum(bound,v.max(axis=0))
    xy=X[:,:2]@w.T;mass=2*np.pi*np.mean(bound);out=[]
    for alpha in (.105,.180,.295,.470):
        c=np.cos(alpha);s=np.sin(alpha);area=1.-c
        planes=c*X[:,2:3]+s*xy;choice=np.argmin(planes,axis=0);j=np.arange(len(choice))
        use=planes[choice,j]<prev.H*c-prev.PORT*s
        support=np.where(use,xy[choice,j],-prev.PORT)
        flux=-2*np.pi*s*support.mean()
        net=np.linspace(0.,area,13)
        m=2*np.pi*np.mean(np.minimum(net[:,None],bound[None,:]),axis=1)
        infimum=float(c*lower_mass(m[-1],source)+np.dot(np.diff(net),lower_mass(m[:-1],source)))
        out.append([float(alpha),float(flux),infimum,float(max(0.,infimum-flux))])
        ids.extend(choice[use].tolist())
    return mass,np.asarray(out),np.asarray(ids,dtype=int)


def run(c,parent,make,geometry,radii):
    out=c['out']
    saved=json.loads(next(parent.rglob('whole-directional-gauss-budget-with-real-crown-foot-shears.json')).read_text())
    orig=json.loads(next(parent.rglob('actual-continuous-metric-and-principal-curvature-hu-world-patches.json')).read_text())
    quota=json.loads(next(parent.rglob('all-material-curvature-quotas-for-the-fully-exposed-hu-crown.json')).read_text())
    if not saved['independent'] or not quota:raise ValueError('missing completed physical and material fields')
    source=(np.asarray(quota[0]['levels']),np.min([row['dual_deficits'] for row in quota],axis=0))
    def quality(v):
        w=v['sections']
        return sum(max(z[k] for z in w) for k in ('gram','focal','ordinary','opposite'))+19*max(0.,.810777-min(w[-1]['signed']))+4*max(0.,max(z['mass'][2] for z in w)-prev.P_MAX)
    chosen=min(saved['independent'],key=quality);tag=chosen['label']
    sites0=np.array(saved['centers']);q0=(np.zeros(2*len(sites0)) if tag=='parent' else np.array(saved['steps'][int(tag.split('-')[1])]['controls']))
    times0=np.array(orig['knots']);grp=orig['fields'][int(saved['patch_field'])]['groups'];gain=saved['patch_gain'];old=np.array(orig['coefficients'])
    hot=[max(chosen['sections'],key=lambda z:z[k])['t'] for k in ('gram','focal','ordinary','opposite')]
    times=np.unique(np.r_[0.,.35,.63,.85,1.,hot]);r=c['tube'];flag=c['flag']
    def basebank(n,nu,rs,tt):
        raw=patch.install(shift.make_cap(make(n,nu,rs,tt)),old,times0,grp);result={}
        for t,rec in raw.items():
            u=t*t*(3-2*t);pieces=[]
            for p in rec[:2]:
                p.gain=gain;k=prev.Vertical(p,sites0,r);k.co=u*q0[:len(sites0)]+u*(1-u)*q0[len(sites0):];pieces.append(k)
            result[t]=(*pieces,*rec[2:])
        return result
    basic=basebank(83,48,radii,times)
    def stations(block,t):
        y=block[0].apply(None);n=flag*np.cross(y[1],y[2]);n/=np.linalg.norm(n,axis=1)[:,None]
        mass,flux,own=exposed_cost(y,n,r,source)
        idx,nums=np.unique(own,return_counts=True);seeds=[]
        for j in np.argsort(-nums)[:7]:seeds.append((3+nums[j]/max(1,len(own)),y[0,idx[j]]))
        _,_,fo,_,_=actual.geometry(y,*block[2:5],r,flag)
        for j in np.argsort(-fo)[:3]:seeds.append((2+fo[j]/8,y[0,j]))
        if t==1.:
            _,_,yy,xx=shared.registered(block,t,old[:16]);xx,yy=shared.marks(xx,yy)
            wt=shared.make_weights(xx,yy,1,35)
            U,v,V=np.linalg.svd((wt[:,None]*yy).T@xx);R=(U*np.array([1.,1.,np.linalg.det(U@V)]))@V
            resid=yy-xx@R.T
            for j in np.argsort(-wt)[:12]:
                if np.linalg.norm(yy[j,:2])<actual.Ambient.radius-.02:
                    seeds.append((3.9+wt[j],yy[j]))
            return seeds,resid[int(np.argmax(wt*np.linalg.norm(resid,axis=1))),:2]
        return seeds,None
    seeds=[];orient=None
    for t,block in basic.items():
        if t>0:
            feet,ax=stations(block,t);seeds+=feet
            if ax is not None:orient=ax
    if orient is None or np.linalg.norm(orient)<1e-5:orient=np.array([1.,0.])
    orient=orient/np.linalg.norm(orient)
    axes=(orient,np.array([-orient[1],orient[0]]));fields=[]
    for e in axes:
        per=np.array([-e[1],e[0]]);sites=[]
        for _,x in sorted(seeds,key=lambda u:-u[0]):
            if np.linalg.norm(x[:2])>=actual.Ambient.radius-.03:continue
            v=np.r_[per@x[:2],x[2]]
            if v[1]<0:v=-v
            if np.linalg.norm(v)<.04 or any(min(np.linalg.norm(v-p[:2]),np.linalg.norm(v+p[:2]))<.105 for p in sites):continue
            sites.append(np.r_[v,.32,.22])
            if len(sites)==7:break
        if not sites:raise ArithmeticError('no actual mobile supporting foot')
        fields.append(np.asarray(sites))
    def install(base,e,sites):
        return {t:tuple([Chords(p,e,sites) for p in v[:2]]+list(v[2:])) for t,v in base.items()}
    hist=dict(parent=tag,axes=[e.tolist() for e in axes],fields=[m.tolist() for m in fields],steps=[],independent=[])
    path=out/'physical-full-chord-changes-of-the-hu-supporting-feet-and-the-curvature-budget.json'
    def save():
        tmp=path.with_suffix('.partial');tmp.write_text(json.dumps(hist,separators=(',',':')));tmp.replace(path)
    def evaluate(t,bank,coef,n,weights=None):
        p=bank[t][0];m=len(p.co);u=t*t*(3-2*t)
        for p in bank[t][:2]:p.co=u*coef[:m]+u*(1-u)*coef[m:]
        val,stat=geometry(t,bank,old[:13]);a,b,y,x=shared.registered(bank[t],t,old[:16])
        z=bank[t][0].apply(None);N=flag*np.cross(z[1],z[2]);N/=np.linalg.norm(N,axis=1)[:,None]
        mass,flux,_=exposed_cost(z,N,r,source,n)
        info=dict(t=float(t),gram=float(max(a.max(),b.max())),focal=stat['focal'],ordinary=stat['ordinary'],opposite=stat['opposite'],rim=stat['rim'],
                  area=stat['area_ratio'],mass=mass,flux=flux.tolist(),height=float(z[0,:,2].min()),
                  center=stat['centered_radius'],outer=stat['outward_center'])
        if t==1.:
            x,y=shared.marks(x,y)
            if weights is None:weights=[shared.make_weights(x,y,j,44) for j in (1,-1)]
            info['signed']=[shared.signed_rms(x,y,j,w) for j,w in zip((1,-1),weights)]
        return (a,b,*val[2:]),info,weights
    for ix,(e,site) in enumerate(zip(axes,fields)):
        bank=install(basic,e,site);q=np.zeros(2*len(site))
        obj=bank[1.][0];obj.co=.23*np.sin(.4+np.arange(len(site)))
        raw=obj.y;changed=obj.apply(None);p0=int(np.argmax(np.linalg.norm(changed[0]-raw[0],axis=1)))
        v=np.array([.59,-.72]);v2=np.r_[v[0]**2,2*v.prod(),v[1]**2]
        dx=v@raw[1:3,p0];dd=v2@raw[3:,p0];oldpt=raw[0,p0];per=np.array([-e[1],e[0]])
        def position(pt):
            tr=per@pt[:2];zz=pt[2]
            b=sum(coef*sum(sg*np.exp(-((tr-sg*yc)/h)**2-((zz-sg*zc)/k)**2) for sg in (-1.,1.)) for coef,(yc,zc,h,k) in zip(obj.co,site))
            radius=actual.Ambient.radius;U=e@pt[:2]/radius;V=tr/radius
            for _ in range(3):U+=.54*max(0.,1.-V*V-U*U)**3*b/np.hypot(1.,b)
            return np.r_[radius*U*e+tr*per,zz]
        checks=[]
        for h in (2e-4,8e-5):
            ds=h/(1+np.linalg.norm(dx));p1=position(oldpt+ds*dx+.5*ds**2*dd);p2=position(oldpt-ds*dx+.5*ds**2*dd)
            aa=v@changed[1:3,p0];bb=v2@changed[3:,p0]
            checks.append([float(np.linalg.norm((p1-p2)/(2*ds)-aa)/(1+np.linalg.norm(aa))),float(np.linalg.norm((p1+p2-2*position(oldpt))/ds**2-bb)/(1+np.linalg.norm(bb)))])
        if all(x>3e-6 or y>8e-5 for x,y in checks):raise ArithmeticError(('true full-chord derivatives disagree',checks))
        hist.setdefault('central_difference',[]).append(checks)
        base=evaluate(1.,bank,q,30)[1];hist.setdefault('baseline',base);save()
        for stage in range(2):
            weights=evaluate(1.,bank,q,30)[2]
            def residual(v):
                vec=[]
                for t in times[1:]:
                    vals,s,_=evaluate(t,bank,v,24,weights)
                    for j,y in enumerate(vals):
                        a=np.maximum(0.,y-(0. if j<2 else 1.));vec.extend(np.sort(np.partition(a,-5)[-5:])/np.sqrt(5))
                    vec.extend([12*max(s['mass']-prev.P_MAX,0.),8*max(.073845-s['height'],0.),2*abs(s['area']-1),7*max(.270259-s['center'],0.),4*max(.540518-s['outer'],0.),max(s['rim']-1,0.)])
                    vec.extend(8*np.array(s['flux'])[:,3])
                    if t==1.:vec.extend((42. if stage==0 else 72.)*max(.810777-w,0.) for w in s['signed'])
                return np.r_[vec,.07*v]
            fit=least_squares(residual,q,bounds=(-2.8,2.8),max_nfev=14,ftol=4e-5,xtol=3e-5,gtol=2e-6,diff_step=3e-5)
            q=fit.x.copy();_,last,_=evaluate(1.,bank,q,60)
            hist['steps'].append(dict(axis=ix,stage=stage,coeff=q.tolist(),terminal=last));save()
            print('ACTUAL FULL RIM-CLAMPED CHORD AND GAUSS-SUPPORT FLUX',ix,stage,last,flush=True)
    rr=np.unique(np.r_[radii,np.linspace(.0015,1.059,89),np.array(c['Plate'].SPANS).ravel()])
    ft=np.unique(np.r_[times,times0,.56*times0[1:]+.44*times0[:-1]])
    fine=basebank(183,128,rr,ft)
    for ix,(e,site) in enumerate(zip(axes,fields)):
        bank=install(fine,e,site)
        tests=[('axis-%d-stage-%d'%(ix,entry['stage']),np.array(entry['coeff'])) for entry in hist['steps'] if entry['axis']==ix]
        if ix==0:tests=[('physically-restored',np.zeros(2*len(site)))]+tests
        for label,q in tests:
            rows=[evaluate(t,bank,q,112)[1] for t in ft]
            hist['independent'].append(dict(label=label,sections=rows));save()
            print('INDEPENDENT FULL HU CHORD AND KNOWN GAUSS SUPPORT',label,
                  {k:max(z[k] for z in rows) for k in ('gram','focal','ordinary','opposite','mass')},rows[-1]['signed'],flush=True)



def restore_saved(parent,make):
    files=('actual-continuous-metric-and-principal-curvature-hu-world-patches.json','whole-directional-gauss-budget-with-real-crown-foot-shears.json','physical-full-chord-changes-of-the-hu-supporting-feet-and-the-curvature-budget.json')
    patches,shear,data=[json.loads(next(parent.rglob(f)).read_text()) for f in files]
    picked=min((q for q in data['independent'] if q['label']!='physically-restored'),key=lambda q:max(s['mass'] for s in q['sections']))
    sel=next(q for q in data['steps'] if picked['label']=='axis-%d-stage-%d'%(q['axis'],q['stage']))
    i=sel['axis'];v=np.array(sel['coeff']);e=np.array(data['axes'][i]);sites=np.array(data['fields'][i])
    C=np.array(shear['centers']);tag=data['parent'];w=np.zeros(2*len(C)) if tag=='parent' else np.array(shear['steps'][int(tag.split('-')[1])]['controls'])
    old=np.array(patches['coefficients']);knots=np.array(patches['knots']);groups=patches['fields'][shear['patch_field']]['groups']
    def bank(n,nu,rr,tt,rad):
        original=patch.install(shift.make_cap(make(n,nu,rr,tt)),old,knots,groups);result={}
        for t,block in original.items():
            h=t*t*(3-2*t);fields=[]
            for p in block[:2]:
                p.gain=shear['patch_gain'];a=prev.Vertical(p,C,rad);a.co=h*w[:len(C)]+h*(1-h)*w[len(C):]
                b=Chords(a,e,sites);b.co=h*v[:len(sites)]+h*(1-h)*v[len(sites):];fields.append(b)
            result[t]=(*fields,*block[2:])
        return result
    return bank,old,knots,picked

if __name__=='__main__':
    p=Path(sys.argv[-1]);actual.world.main(sys.argv[1:-1],experiment=lambda c:actual.run(c,p,continuation=run))

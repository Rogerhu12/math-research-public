"""Actual registered tangent and curvature corrections on the two attained chiral Hu caps."""
import json
import sys
from pathlib import Path

import numpy as np

import r940_displace_the_attained_upper_and_lower_hu_crowns_in_opposite_horizontal_directions_while_fixing_their_true_rim as shift
shared=shift.shared;actual=shared.actual


def symmetric_power(matrix,power):
    val,Q=np.linalg.eigh(matrix)
    if min(val)<=0:raise ArithmeticError('singular registered material metric')
    return (Q*val**power)@Q.T


def take_group(jets,initial,r,nominal):
    X=jets[:,0];T=jets[:,1:3];G=T@T.swapaxes(1,2);G0=initial@initial.swapaxes(1,2)
    raw=np.cross(T[:,0],T[:,1]);N=raw/np.linalg.norm(raw,axis=1)[:,None]
    B=np.einsum('qij,qj->qi',jets[:,3:],N)[:,[0,1,1,2]].reshape(-1,2,2)
    W=np.linalg.inv(np.linalg.cholesky(G));W0=np.linalg.inv(np.linalg.cholesky(G0))
    kappa=np.max(abs(np.linalg.eigvalsh(W@B@W.swapaxes(1,2))),axis=1)*r
    gram=np.max(abs(np.linalg.eigvalsh(W0@G@W0.swapaxes(1,2))-1),axis=1)
    score=np.maximum(kappa-1,0)+.70*gram
    group=[]
    for ix in np.argsort(-score):
        center=X[ix]
        if score[ix]<.05:break
        margin=actual.Ambient.radius-np.linalg.norm(center[:2])
        if margin<.025:continue
        u=symmetric_power(G[ix],-.5);t=u@T[ix];d=symmetric_power(u@G0[ix]@u,.5)-np.eye(2)
        L=t.T@d@t;ln=np.max(abs(np.linalg.eigvalsh(L)))
        L*=min(1.,.39/max(1e-14,ln));ln=np.max(abs(np.linalg.eigvalsh(L)))
        tnew=T[ix]@(np.eye(3)+L);g=tnew@tnew.T;inv=symmetric_power(g,-.5)
        val,dirs=np.linalg.eigh(inv@B[ix]@inv);s=symmetric_power(g,.5)
        target=s@(dirs*np.clip(val,-.94/r,.94/r))@dirs.T@s
        dual=T[ix].T@np.linalg.inv(G[ix])
        C=dual@(target-B[ix])@dual.T;cn=np.max(abs(np.linalg.eigvalsh(C)))
        radius=min(nominal,.92*margin,.44*np.linalg.norm(center),(.84-ln)/(.373*max(cn,1e-12)))
        if radius<.026:continue
        if any(min(np.linalg.norm(center-np.asarray(z['c'])),np.linalg.norm(center+np.asarray(z['c'])))<radius+z['r'] for z in group):continue
        mv=.21*radius*ln+.041*radius**2*cn
        group.append(dict(c=center.tolist(),n=N[ix].tolist(),L=L.tolist(),C=C.tolist(),r=float(radius),
            lipschitz=float(ln+.373*radius*cn),motion_bound=float(mv),at=int(ix),initial_focal=float(kappa[ix]),initial_gram=float(gram[ix])))
        if len(group)==9:break
    return group


def correction(Y,group):
    total=np.zeros_like(Y)
    for data in group:
        center=np.asarray(data['c']);n=np.asarray(data['n']);L=np.asarray(data['L']);C=np.asarray(data['C']);R=data['r']
        for sign in (1.,-1.):
            use=np.sum((Y[0]-sign*center)**2,axis=1)<R*R
            if not np.any(use):continue
            d=Y[:,use].copy();d[0]-=sign*center
            CD=d@C.T
            quad=sum(actual.mul(d[:,:,i],CD[:,:,i]) for i in range(3))*.5
            u=sum(actual.mul(d[:,:,i],d[:,:,i]) for i in range(3))/R**2
            w=1.-u[0];factor=actual.unary(u,w**4,-4*w**3,12*w*w)
            z=d@L.T+sign*quad[:,:,None]*n
            total[:,use]+=np.stack([actual.mul(factor,z[:,:,i]) for i in range(3)],axis=-1)
    return total


class LocalWorld:
    def __init__(self,parent,base,dx):
        self.parent=parent;self.base=base;self.dx=dx;self.gain=0.
    def apply(self,unused):return self.base+self.gain*self.dx
    def __getattr__(self,k):return getattr(self.parent,k)


def install(bank,old,times,groups):
    result={}
    for t,record in bank.items():
        j=int(np.clip(np.searchsorted(times,t,side='right')-1,0,len(times)-2))
        h=float(np.clip((t-times[j])/(times[j+1]-times[j]),0.,1.));h=h*h*(3-2*h)
        shift.set_move(bank,t,old[16:]);parts=[]
        for p in record[:2]:
            y=p.apply(t*t*(3-2*t)*old[:13])
            dx=(1-h)*correction(y,groups[j])+h*correction(y,groups[j+1])
            parts.append(LocalWorld(p,y,dx))
        result[t]=(*parts,*record[2:])
    return result


def run(c,parent,make,geometry,rr):
    prior=json.loads(next(parent.rglob('opposite-physical-crown-shifts-and-their-actual-full-signed-registration.json')).read_text())
    if len(prior['trials'])!=4 or len(prior['independent'])!=5:raise ValueError('all four true crown shifts and their audits are required')
    marked=lambda row:min(row['sections'][-1]['signed'])
    best_mark=max(map(marked,prior['independent']))
    def quality(row):
        return sum(max(z[k] for z in row['sections']) for k in ('gram','focal','ordinary','opposite'))
    entry=min((v for v in prior['independent'] if marked(v)>=best_mark-.008),key=quality)
    label=entry['label']
    if label=='parent':old=np.r_[prior['parent_coefficients'],np.zeros(4)]
    else:old=np.asarray(next(z['coefficients'] for z in prior['trials'] if label=='s%d-%d'%(z['seed'],z['stage'])))
    source=entry['sections'];hot=[max(source,key=lambda z:z[k])['t'] for k in ('gram','focal','opposite','ordinary')]
    knots=np.unique(np.r_[0.,.20,.37,.53,.69,.83,.93,1.,hot]);audit_t=np.unique(np.r_[knots,.37*knots[1:]+.63*knots[:-1]])
    report=dict(parent=label,coefficients=old.tolist(),knots=knots.tolist(),fields=[],independent=[])
    path=c['out']/'actual-continuous-metric-and-principal-curvature-hu-world-patches.json'
    def save():
        tmp=path.with_suffix('.partial');tmp.write_text(json.dumps(report,separators=(',',':')));tmp.replace(path)
    train=shift.make_cap(make(91,64,rr,knots))
    for t in knots:shift.set_move(train,t,old[16:])
    for R in (.13,.23,.34):
        groups=[[]]
        for t in knots[1:]:
            jets,initial=shared.registered(train[t],float(t),old[:16],jet=True)
            groups.append(take_group(jets,initial,c['tube'],R))
        report['fields'].append(dict(radius=R,groups=groups));save()
        print('ACTUAL DISJOINT METRIC AND CURVATURE TARGETS',R,[len(g) for g in groups],max((v['lipschitz'] for g in groups for v in g),default=0.),flush=True)
    def measured(t,bank,gain,last=False):
        rec=bank[t]
        for p in rec[:2]:p.gain=gain
        _,info=geometry(t,bank,old[:13]);a,b,y,x=shared.registered(rec,t,old[:16])
        s=dict(t=float(t),gram=float(max(a.max(),b.max())),focal=info['focal'],ordinary=info['ordinary'],opposite=info['opposite'],
               rim=info['rim'],radius=info['centered_radius'],area=info['area_ratio'],center=info['outward_center'])
        if last:
            x,y=shared.marks(x,y);s['signed']=[shared.signed_rms(x,y,sg,shared.make_weights(x,y,sg,48)) for sg in (1,-1)]
        return s
    def peak(rows):
        return [max(z[k] for z in rows) for k in ('gram','focal','ordinary','opposite','rim')]
    def score(rows):
        m=peak(rows);return sum(m[:4])+20*max(0.,.810777-min(rows[-1]['signed']))
    choices=[]
    for idx,field in enumerate(report['fields']):
        bank=install(train,old,knots,field['groups'])
        for gain in (0.,.125,.33,.60,1.):
            rows=[measured(t,bank,gain,t==1.) for t in knots]
            choices.append((score(rows),idx,gain))
            field.setdefault('tested',[]).append(dict(gain=gain,peak=peak(rows),signed=rows[-1]['signed']));save()
        del bank
    rr=np.unique(np.r_[rr,np.linspace(.00116,1.059,85),np.array(c['Plate'].SPANS).ravel()])
    fine=shift.make_cap(make(179,128,rr,audit_t))
    picks=[(0,0.)]
    for _,idx,gain in sorted(choices):
        if gain>0 and all(i!=idx or abs(gain-h)>.18 for i,h in picks):picks.append((idx,gain))
        if len(picks)==5:break
    for idx,gain in picks:
        bank=install(fine,old,knots,report['fields'][idx]['groups'])
        rows=[measured(t,bank,gain,t==1.) for t in audit_t]
        report['independent'].append(dict(field=idx,gain=gain,sections=rows));save()
        print('INDEPENDENT FULL HU METRIC AND CURVATURE PATCHES',idx,gain,peak(rows),rows[-1]['signed'],flush=True)
        del bank


if __name__=='__main__':
    p=Path(sys.argv[-1]);actual.world.main(sys.argv[1:-1],experiment=lambda c:actual.run(c,p,continuation=run))

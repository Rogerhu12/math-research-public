"""Use a true marked harmonic area mode in the full physical and material continuation of step seven."""
from pathlib import Path
from shutil import copyfile
import inspect,json
import numpy as np
from flint import arb
from scipy.linalg import eigh
import joint_period_physical_torus_step as fit
import projected_harmonic_tensor_control_space as reduced
import exchange_held_returned_physical_sites as exchange
from directed_energy_pairs import integrate,distance
from affine_conformal_rows import coordinates,Periods
from exact_periods import gradient

RUN=48547621539
ZIP='04b4c11a9f4c11dedbb2c708f7f3f9caf25029c442b560327c2ee2f3e0a247bf'
TAG='accepted_full_period_step_'
RECEIPT='the_full_tensor_harmonic_and_physical_contact_joint_step_on_the_actual_released_endpoint_torus.json'
RAW='complete_period_informed_gram_newton_world_material_and_reduced_cone_directions.npz'
SAVED='exchanged_actual_held_sites_and_times_of_the_rejected_sixth_prefix_direction.json'
CACHE={}


def mode(P,x,b,loads=False):
    """Normalized unfiltered measure of character (1,-1); positive scaling cancels exactly."""
    shape=P.shape;x=x.reshape(*shape,3)
    w=1-2*(x@b)+(b@b)*(x*x).sum(-1)
    if np.min(w)<=0:raise ArithmeticError('physical conformal pole')
    rho=P.density/(w*w);area=rho.mean()
    phase=np.exp((2j*np.pi)*(P.U[...,0]-P.U[...,1]))
    m=np.mean(rho*phase)/area
    amp=float(np.sqrt(abs(m)**2+.002**2));value=3*amp
    if not loads:return value
    factor=3/amp
    C=factor*np.conj(m)*phase/area
    h=C.real-factor*abs(m)**2/area
    rhs=(2j*np.pi*C).real*rho
    adj=gradient(P.solve(rhs),P.k,P.l)
    alpha=P.D[...,0]-P.D[...,1];inv=P.inverse
    v=(inv@adj[...,None])[...,0];u=(inv@alpha[...,None])[...,0]
    trace=np.einsum('...i,...i->...',adj,u)
    stress=.5*(h*rho-P.density*trace)[...,None,None]*inv
    stress+=.5*P.density[...,None,None]*(v[...,None]*u[...,None,:]+u[...,None]*v[...,None,:])
    Tload=(2*stress@P.T)/rho.size
    Xload=(-2*h*rho/w)[...,None]*(2*((b@b)*x-b))/rho.size
    return value,Xload.reshape(-1,3),Tload.reshape(-1,2,3)


def metric_value(ref,shape):
    H=ref.at(fit.points(shape));T=np.pad(np.linalg.cholesky(H),((0,0),(0,0),(0,1)))
    return mode(Periods(T.reshape(*shape,2,3)),np.zeros((len(T),3)),np.zeros(3))


def audit(v,X):
    rng=np.random.default_rng(9407);h=2**-17;coef=rng.normal(size=(v.bh.B[0].shape[1],3))
    dx=v.bh.B[0]@coef
    dv=np.stack([v.bh.B[j]@coef for j in (1,2)],axis=1).reshape(*v.hT.shape)
    value,g,J=mode(v.ph,X,v.b,True)
    direction=float(np.sum(dx*g)+np.sum(J*dv.reshape(-1,2,3)))
    samples=[mode(Periods(v.hT+s*h*dv),X+s*h*dx,v.b) for s in (-1,1)]
    error=abs((samples[1]-samples[0])/(2*h)-direction)/(1+abs(direction))
    if not error<2e-6:raise ArithmeticError(('physical harmonic mode derivative',error,direction))
    return [float(v.t),value,direction,float(error)]


def world_modes(K,ts,g,times,ref,shape):
    B=fit.Basis(fit.points(shape),*fit.SH,1);maps=g['maps'];out=[]
    for t in times:
        Z=B.jets(fit.mix(ts,t,K)/fit.DEN);j=max(0,min(np.searchsorted(maps['knots'],t,side='right')-1,len(maps['knots'])-2))
        u=np.clip((t-maps['knots'][j])/(maps['knots'][j+1]-maps['knots'][j]),0.,1.)
        b=((1-u)*maps['centers'][j]+u*maps['centers'][j+1])/int(maps['denominator'])
        out.append(mode(Periods(Z[:,1:3].reshape(*shape,2,3)),Z[:,0],b))
    a=np.asarray(out);goal=metric_value(ref,shape)
    return dict(target=goal,initial=float(a[0]),terminal=float(a[-1]),range=float(np.ptp(a)),
                maximum_error=float(np.max(abs(a-goal))),peak_time=float(times[np.argmax(abs(a-goal))]))


def prepare(p,K,ts,q,ref):
    b=json.loads((p/'bound_complete_physical_parent.json').read_text());rec=json.loads((p/(TAG+'0007_receipt.json')).read_text())
    z=np.load(p/(TAG+'0007_directions.npz'));v=rec['trials'][rec['chosen']]
    if (b['run']!=RUN or b['sha256']!=ZIP or rec['target_sha']!=exchange.TARGET
            or str(z['world_sha'])!=fit.digest(K) or v['gain']!=3/16 or v['geometry']>=1
            or not np.array_equal(z['held_material'],q)):
        raise ArithmeticError('incorrect accepted seventh world and material step')
    old=json.loads((p/SAVED).read_text());where={tuple(x):i for i,x in enumerate(np.rint(q*2**31).astype(np.int64))}
    exchange.EXCHANGE.clear()
    for t,u,w,sg,*_ in old['rows']:
        j=where[tuple(np.rint(np.array([u,w])*2**31).astype(np.int64))]
        exchange.EXCHANGE.setdefault(t,set()).add((j,int(sg)))
    t0,t1=v['period'][3:5];ids=sorted({0,140,328,int(np.argmin(abs(ts-t0))),int(np.argmin(abs(ts-t1)))})
    o=Path('world');mat,counts=integrate([K[k] for k in ids],o);H=[]
    for m in mat:
        a,h,c=[float(arb(x).mid()) for x in m];H.append(np.array([[a,h],[h,c]]))
    ds=np.vstack([eigh(m,H[0])[1].T for m in H[1:]])
    vals=[list(map(str,distance(m,mat[0]))) for m in mat[1:]]
    CACHE.update(ids=ids,source=fit.digest(K),target=ref.sha,K=K,ts=ts,ref=ref,directions=ds,matrix=mat,
                 matrix_intervals=[list(map(str,m)) for m in mat],initial_pairs=vals,counts=counts,audit=[])
    print('actual seventh world directed energies and marked time knots',fit.digest(K),ids,vals,counts,flush=True)
    hot=np.unique(np.r_[list(exchange.EXCHANGE),ts[ids]])
    j=np.clip(np.searchsorted(ts,hot,side='right')-1,0,len(ts)-2)
    sites=sorted({i for v in exchange.EXCHANGE.values() for i,_ in v})
    return hot,ts[np.unique(np.r_[j,j+1])],q[sites]


class WithMode(exchange.ExchangedValues):
    def periods(self,vs):
        old,J=super().periods(vs);X=self.g['BH'].jets(self.raw)[:,0]
        v,dx,dT=mode(self.ph,X,self.b,True)
        if len(CACHE['audit'])<3 and (self.t==0 or self.t==1 or (.3<self.t<.72 and len(CACHE['audit'])==1)):
            CACHE['audit'].append(audit(self,X))
        row=self.bh.global_row([dx,dT[:,0],dT[:,1]])
        return np.r_[old,v],np.vstack((J,row))


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    replace=exchange.replace_one;s=inspect.getsource(fit.main)
    s=replace(s,'    pre=np.unique(','    hot,hotnodes,hotspace=prepare(p,K,ts,qheld,ref)\n    pre=np.unique(')
    s=replace(s,'(np.arange(43)+.43)/43])','(np.arange(43)+.43)/43,hot])')
    s=replace(s,'qheld[np.argsort(-hotq)[:96]])))','qheld[np.argsort(-hotq)[:96]],hotspace)))\n    exchange.train_indices(qheld,q)')
    s=replace(s,'ts[peak_indices])))','ts[peak_indices],hotnodes)))')
    s=replace(s,'pre[np.asarray(additional,dtype=int)]])','pre[np.asarray(additional,dtype=int)],hot])')
    key="    vref=np.log(np.einsum('ij,jk,ik->i',vs,Hsmall,vs))"
    s=replace(s,key,"    dirs=CACHE['directions'];vs=np.vstack((vs,dirs/np.linalg.norm(dirs,axis=1)[:,None]))\n"+key+
              "\n    vref=np.r_[vref,metric_value(ref,g['hgrid'])]")
    key='    trials=[];sel=None;ep=None'
    s=replace(s,key,"    wave_clock=np.unique(np.r_[gt[::3],ts[CACHE['ids']],0.,1.]);wave_base=world_modes(K,ts,g,wave_clock,ref,(39,45))\n    "+key.strip())
    key="        old=stats(Y,ts,g,nextls,test,qheld,A,original_L)[0] if ref is not original else val"
    s=replace(s,key,"        u['harmonic_area_mode']=world_modes(Y,ts,g,wave_clock,ref,(39,45))\n"+key)
    s=replace(s,"info=dict(accepted_history=list(history),","info=dict(accepted_history=list(history),mode_baseline=wave_base,mode_audit=CACHE['audit'],")
    r=inspect.getsource(reduced.correction)
    r=replace(r,'n=len(nodes);rh=8','n=len(nodes);rh=9')
    r=replace(r,'rank=min(2,int','rank=min(3,int')
    r=replace(r,'        for k,w in sup.items():','        for k,w in sup.items():\n            D[k,:,8]-=w*np.sign(h[-1]-vref[-1])*dh[-1]/max(np.linalg.norm(dh[-1]),1e-15)')
    rr=reduced.__dict__.copy();exec(compile(r,'periods-and-area-character-reduced-direction','exec'),rr)
    env={**fit.__dict__,**dict(prepare=prepare,exchange=exchange,Values=WithMode,metric_value=metric_value,
                           CACHE=CACHE,world_modes=world_modes,correction=rr['correction'])}
    exec(compile(s,'physical-seventh-world-true-marked-character','exec'),env)
    history=[TAG+f'{j:04d}' for j in range(1,8)];env['main'](history,continue_frozen=True)
    rec=json.loads((o/RECEIPT).read_text());chosen=rec['chosen']
    if rec['previous_world_sha']!=CACHE['source'] or rec['target_sha']!=CACHE['target']:
        raise ArithmeticError('changed source after directed physical measurements')
    result=dict(parent=RUN,source=CACHE['source'],target=CACHE['target'],marked_knots=CACHE['ids'],
                initial_trial_integrals=CACHE['matrix_intervals'],initial_pair_ratios=CACHE['initial_pairs'],
                initial_counts=CACHE['counts'],base_area_mode=rec['mode_baseline'],area_mode_derivative=rec['mode_audit'],selected=chosen)
    if chosen is not None:
        bank=np.load(o/RAW);Y=fit.Projector().world(CACHE['K'],bank['selected_ticks'])
        if fit.digest(Y)!=str(bank['world_sha']):raise ArithmeticError('wrong final seventh successor')
        mat,counts=integrate([Y[k] for k in CACHE['ids']],o)
        result.update(final_world=fit.digest(Y),final_trial_integrals=[list(map(str,m)) for m in mat],
                      final_pair_ratios=[list(map(str,distance(m,mat[0]))) for m in mat[1:]],final_counts=counts,
                      actual_trial=rec['trials'][chosen])
        for src,suff in ((RECEIPT,'_receipt.json'),(RAW,'_directions.npz')):
            copyfile(o/src,o/(TAG+'0008'+suff))
    fit.report(o,'the_seventh_exchanged_world_and_its_physical_harmonic_area_mode_with_genuine_certified_period_pairs.json',result)
    print('seventh physical mode and period continuation',result,flush=True)


if __name__=='__main__':main()

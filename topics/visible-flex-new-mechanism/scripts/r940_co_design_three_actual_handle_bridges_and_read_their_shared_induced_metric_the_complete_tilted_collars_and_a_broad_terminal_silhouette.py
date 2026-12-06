"""Change the full XYZ bridge and its initial reference together on both long tilted cap openings."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.linalg import solve
from scipy.stats import qmc
import r940_join_the_two_complete_tilted_handle_caps_to_the_fixed_lower_shell_by_actual_cartesian_annuli_in_their_corotating_coordinates as geo


def axes(model,n,a,shift=0):
    br=np.unique(np.r_[0.,.035+.93*np.unique(model.K),1.])
    t=np.cos(np.pi*(np.arange(n)+.5)/n)*.5+.5
    xx=np.unique(np.r_[0.,1.,.035,.965, (br[:-1,None]+np.diff(br)[:,None]*t).ravel()])
    return xx,2*np.pi*(np.arange(a)+shift)/a


def score_seed(d):
    if d is None:return 1e9
    curve=abs(d['K']).max(axis=1);a=d['area'];l=d['lapse']
    return np.log1p(curve.max())+.55*np.log1p(np.quantile(curve,.93))+.7*max(0,1.4-l.min())+.4*max(0,.35-a.min())


def seed(mod,x,v,count):
    fit=geo.Layout(mod,x,v)
    sob=qmc.Sobol(8,scramble=True,seed=8276)
    raw=sob.random_base2(int(np.ceil(np.log2(count))))[:count]
    span=np.array([[0.,2.1],[-3.3,-.45],[-.45,.45],[-.6,1.1],[-.8,.8],[-1.6,.6],[-1.3,1.3],[-.7,.7]])
    scores=[]
    for i,row in enumerate(raw):
        s=span[:,0]+np.diff(span,axis=1)[:,0]*row;c=mod.seed(s);st=fit.read(c)
        scores.append((float(score_seed(st)),i,s))
    scores.sort(key=lambda v:v[0])
    chosen=[]
    for cost,i,s in scores[:10]:
        c=mod.seed(s);st=fit.read(c);bl,_=geo.contacts(fit,st,1.);d,_,_=geo.diameter(fit,st)
        chosen.append((cost+4*max(bl)+max(0,d-9.95),i,s.tolist(),d,bl,c))
    return sorted(chosen,key=lambda q:q[0])


def select_peak(values,n,extra):
    indices=np.argsort(values)[-n:]
    return np.unique(np.r_[indices,np.arange(0,len(values),max(1,len(values)//extra))])


def combined(layouts,cfg,coef,details=False):
    count=len(layouts);size=coef[0].size
    stats=[D.read(c) for D,c in zip(layouts,coef)]
    if any(q is None for q in stats):return (1e8,None,None,{})
    mats=[];rhs=[];read=[];score=0.
    def row(value,parts):
        v=np.atleast_1d(value)
        if details:
            T=np.zeros((len(v),size*count))
            for frame,m in parts:T[:,size*frame:size*(frame+1)]+=np.atleast_2d(m)
            mats.append(T);rhs.append(-v)
    def charge(key,x,w,z,r):
        nonlocal score
        score+=w*(.7*x+.3*r);z[key]=float(x)
    for j,(D,st) in enumerate(zip(layouts,stats)):
        z={};ref=stats[0];rays=None
        if j:
            vv,vec=geo.relative(st,ref);loss=.5*abs(np.log(vv))
            charge('strain',loss.max(),1.6,z,float(np.sqrt(np.mean(loss**2))))
            if details:
                for side in (0,1):
                    ids=select_peak(loss[:,side],34,70);v=vec[ids,:,side];mu=vv[ids,side]
                    weight=(.22+.78*np.minimum(1.,loss[ids,side]/max(.000001,loss[:,side].max()*.6)))/7
                    row(weight*np.log(mu)*.5,
                        [(j,weight[:,None]*geo.ray_row(D,st,ids,v)/mu[:,None]*.5),
                         (0,-weight[:,None]*geo.ray_row(layouts[0],ref,ids,v)*.5)])
        U,V=D.units
        scales=np.column_stack((1/U,1/V))
        gn=st['G']*scales[:,:,None]*scales[:,None,:]
        gaps,fr=np.linalg.eigh(gn)
        small=np.maximum(0,np.log(.25/np.maximum(1e-8,gaps[:,0]))*.5)
        charge('lapse_guard',small.max(),1.6,z,float(np.sqrt(np.mean(small**2))))
        if details:
            ids=select_peak(small,22,20);ids=ids[small[ids]>0]
            if len(ids):
                ray=fr[ids,:,0]*scales[ids];mu=gaps[ids,0];w=.19
                row(w*small[ids],[(j,-.5*w*geo.ray_row(D,st,ids,ray)/mu[:,None])])
        err=np.maximum(0.,np.log(np.maximum(1e-12,abs(st['K']))/.97))
        charge('bending_log',err.max(),1.03,z,float(np.sqrt(np.mean(err**2))))
        if details:
            for side in (0,1):
                ids=select_peak(err[:,side],28,40);ids=ids[err[ids,side]>0]
                if len(ids):
                    jac=D.shape_row(st,ids,np.full(len(ids),side))
                    row(.16*err[ids,side],[(j,.16*jac/st['K'][ids,side,None])])
        ball,br=geo.contacts(D,st,1.,8 if details else 0)
        z['sampled_rolling_loss']=ball;score+=2.2*max(ball)
        for loss,r in br:row(.65*loss,[(j,.65*r)])
        diameter,dr,who=geo.diameter(D,st);z['free_pair_diameter']=diameter;z['free_pair_ids']=who
        if j==0:
            fd=max(0.,diameter-9.93);score+=2.8*fd
            if details and fd:row(1.3*fd,[(j,1.3*dr)])
        if j==count-1:
            # Push a broad interior band, using three distinct neighboring
            # directions of the true middle cross-section and one fixed shell point.
            anchor=D.model.hardx[np.argmax(D.model.hardx[:,0])]
            ii=np.argmin(abs(D.x-.50));vj=(np.arange(3)-1+np.argmin(np.cos(D.v)))%len(D.v)
            idx=ii*len(D.v)+vj
            rays=st['X'][idx]-anchor;dist=np.linalg.norm(rays,axis=1)
            z['three_terminal_widths']=dist.tolist();under=np.maximum(0.,cfg['terminal_width']-dist)
            score+=.85*(under.max()+under.mean())/2
            if details:
                for q,length,dd,ray in zip(idx,dist,under,rays):
                    if dd:
                        row(.65*dd,[(j,-.65*(D.cols[0][q,:,None]*ray/max(length,1e-12)).ravel())])
        z['k_range']=[float(st['K'].min()),float(st['K'].max())]
        z['min_lapse']=float(st['lapse'].min());read.append(z)
    return score,(np.vstack(mats) if details else None),(np.concatenate(rhs) if details else None),read


def read_mesh(mod,coef,phase,x,v):
    base=geo.Layout(mod,x,v);ref=base.read(coef[0]);out=[]
    for beta in np.linspace(0,np.pi,9):
        j=min(len(phase)-2,np.searchsorted(phase,beta,side='right')-1);f=(beta-phase[j])/(phase[j+1]-phase[j])
        C=(1-f)*coef[j]+f*coef[j+1]
        D=geo.Layout(mod,x,v+beta);st=D.read(C)
        if st is None:
            out.append(dict(phase=float(beta),singular=True));continue
        G,_=geo.relative(st,ref);ball,_=geo.contacts(D,st,1.)
        d,_,who=geo.diameter(D,st)
        out.append(dict(phase=float(beta),spectrum=[float(G.min()),float(G.max())],k=[float(st['K'].min()),float(st['K'].max())],
                        min_area=float(st['area'].min()),min_lapse=float(st['lapse'].min()),balls=ball,
                        largest_free_pair=d,pair=who))
    return out


def solve_case(cfg,data,out,id):
    rank=[];top={}
    for length in cfg['lengths']:
        m=geo.Model(data,length,m=cfg['modes'],interior=cfg['interior'])
        x,v=axes(m,2,18)
        scores=seed(m,x,v,cfg['number_seeds'])
        rank.append((scores[0][0],length,m,scores[0]))
        top[str(length)]=[list(r[:5]) for r in scores]
    _,L,mod,chosen=min(rank,key=lambda v:v[0])
    phase=np.array([0,np.pi/2,np.pi])
    x,v=axes(mod,2,24)
    Ds=[geo.Layout(mod,x,v+t) for t in phase]
    arr=chosen[-1];s0=chosen[2]
    alt=np.array(s0);alt[1]-=1.65;alt[0]+=.65;alt[4]-=.50;alt[2]+=.70
    end=mod.seed(alt);C=np.stack((arr,.50*(arr+end),end))
    rnd=np.random.default_rng(191)
    stat=Ds[-1].read(C[-1]);j=np.argsort(abs(stat['K'][:,1]))[int(.9*len(x)*len(v))]
    v0=rnd.normal(size=C[-1].shape);v0/=np.linalg.norm(v0)
    K=Ds[-1].shape_row(stat,np.array([j]),np.array([1]))[0]@v0.ravel()
    dd=1e-6
    fd=(Ds[-1].read(C[-1]+dd*v0)['K'][j,1]-Ds[-1].read(C[-1]-dd*v0)['K'][j,1])/(2*dd)
    if abs(fd-K)>5e-5*(1+abs(K)):raise ArithmeticError(('curvature direction',j,fd,K))
    initial=combined(Ds,cfg,C)[3];stages=[]
    for iteration in range(cfg['iterations']):
        s,J,b,z=combined(Ds,cfg,C,True)
        if J is None:break
        norm=np.maximum(.06,np.linalg.norm(J,axis=0))
        JJ=J/norm;rhs=JJ.T@b;G=JJ.T@JJ
        best=None
        for reg in (.0003,.015,.28):
            step=(solve(G+reg*np.eye(len(G)),rhs,assume_a='pos')/norm).reshape(C.shape)
            step*=min(1.,cfg['trust']/max(1e-12,abs(step).max()))
            for gain in (1.,.55,.25,.10,.04):
                trial=C+gain*step;s1,_,_,r=combined(Ds,cfg,trial)
                if np.isfinite(s1) and s1<s*(1-8e-7) and (best is None or s1<best[0]):best=(s1,trial,r,reg,gain)
            if best is not None:break
        if best is None:break
        score,C,new,reg,gain=best
        stages.append(dict(score=float(score),gain=gain,reg=reg,body=new))
        np.savez_compressed(out/f'accepted-{id}-{len(stages)}.npz',coefficients=C,knots=mod.K,phase=phase,params=data['params'],length=L)
    held=read_mesh(mod,C,phase,*axes(mod,4,53,.29))
    sec=read_mesh(mod,C,phase,*axes(mod,5,71,.13))
    np.savez_compressed(out/f'complete-new-bridges-{id}.npz',coefficients=C,knots=mod.K,phases=phase,params=data['params'],length=L,
                        x=x,v=v,reference=Ds[0].world(C[0]),last_corotating=Ds[-1].world(C[-1]))
    result=dict(case=id,seed_choices=top,length=L,curvature_direction_error=float(abs(fd-K)),initial=initial,stages=stages,
                held=held,second=sec)
    (out/f'case-{id}.json').write_text(json.dumps(result)+'\n')
    print('ACTUAL_TILTED_LONG_HANDLE',json.dumps({k:v for k,v in result.items() if k not in ['seed_choices','stages','initial','held']}),
          'ACCEPTED',len(stages),flush=True)


def main(cfg,out):
    out.mkdir(exist_ok=True)
    for case,filename in cfg['cases'].items():
        with np.load(filename) as data:solve_case(cfg,data,out,case)


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_bytes()),Path(sys.argv[2]))

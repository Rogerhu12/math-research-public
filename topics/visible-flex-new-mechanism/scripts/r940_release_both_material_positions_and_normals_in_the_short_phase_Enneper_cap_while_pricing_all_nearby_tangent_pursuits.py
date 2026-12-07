"""Move both points and normals while keeping complete-surface pursuit budgets."""
import json,math,time
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
import marks as b
R=b.R
P=b.PHI
RAD=.30*4.346151
BUF=.008
SCALE=.435


def unit(v):
    return v/np.maximum(1.e-12,np.linalg.norm(v,axis=-1,keepdims=True))


def hard(uv,t):
    return b.field(*uv.T,t),b.normal(*uv.T,t)


def pair_slacks(p,n,Y,N,ceiling,L,all_flight=True):
    """Each sign is retained; the fourth-focus condition and short time travel have a common separating plane."""
    d=Y-p;d2=np.einsum('ij,ij->i',d,d);length=np.sqrt(np.maximum(d2,1.e-28))
    a=d@n;f=np.einsum('ij,ij->i',d,N);nn=N@n
    ordinary_p=np.sqrt(np.maximum(0.,d2+R*R-2*R*abs(a)))-R
    ordinary_q=np.sqrt(np.maximum(0.,d2+R*R-2*R*abs(f)))-R
    opposed=np.sqrt(np.maximum(0.,d2+2*R*R*(1+nn)-2*R*abs(a+f)))-2*R
    # |p+R n - (q-R m)|^2-4R² = d²+2R²(nn-1)-2R d.(n+m).
    if not all_flight:return np.r_[ordinary_p,ordinary_q,opposed]
    budget=np.maximum(0.,L/P-math.pi*R)
    base=length-2*R
    floors=2*R*np.sin(np.minimum(math.pi/2,L/(2*R*P)))
    # Positive four-focus margin supplies one separating plane for any
    # two initial tangent choices, and unlimited positive launch durations.
    v=np.maximum(a+np.abs(f+R*nn),-a+np.abs(f-R*nn))
    four=np.sqrt(np.maximum(0.,d2+2*R*R+2*R*v))-4*R
    # For short budgets, use the chord direction as the common plane.
    # With b=|w.N|, the maximal intrusion by an initially tangent ray
    # that immediately turns away is R[sin(min(pi/2,asin(b)+s/R))-b].
    # A common derivative bound over s+t<=budget and the sum of the two
    # separately truncated caps are both valid upper bounds.
    an=np.clip(abs(a)/length,0.,1.);bn=np.clip(abs(f)/length,0.,1.)
    ea=np.sqrt(np.maximum(0.,1-an*an));eb=np.sqrt(np.maximum(0.,1-bn*bn))
    tmax=np.minimum(budget/R,np.pi/2)
    ha=R*(np.sin(np.minimum(np.pi/2,np.arcsin(an)+tmax))-an)
    hb=R*(np.sin(np.minimum(np.pi/2,np.arcsin(bn)+tmax))-bn)
    # Water filling: equalize decreasing slopes where both arcs are active.
    alpha=np.arcsin(an);beta=np.arcsin(bn)
    s=np.clip(.5*(budget+R*(beta-alpha)),0.,budget)
    t=budget-s
    hull=R*(np.sin(np.minimum(np.pi/2,alpha+s/R))-an+np.sin(np.minimum(np.pi/2,beta+t/R))-bn)
    risk=np.minimum(hull,np.minimum(ha+hb,budget*np.maximum(ea,eb)))
    pursuit=np.where(L/P>math.pi*R,np.maximum(four,base-risk),2.)
    return np.stack((ceiling-length,length-floors,ordinary_p,ordinary_q,opposed,pursuit),axis=1)


def make_problem(H,N,U,L,upper,li,gap_goal,final,goals,around):
    def unpack(z):
        pos=z[:6].reshape(2,3)
        normal=unit(z[6:].reshape(2,3))
        return pos,normal
    def get(z):
        y,n=unpack(z)
        a=pair_slacks(y[0],n[0],H,N,U[0],L[0])
        c=pair_slacks(y[1],n[1],H,N,U[1],L[1])
        cross=pair_slacks(y[0],n[0],y[1:],n[1:],np.array([upper]),np.array([li]))
        distance=np.linalg.norm(y[1]-y[0])
        macro=(li-distance)/2-RAD if final else 1.
        # li in this historical run is always the actual initial Euclidean pair distance.
        return a,c,cross,macro
    def res(z,keep=False):
        blocks=get(z);a,c,cc,macro=blocks
        rp=np.maximum(0.,BUF-np.r_[a.ravel(),c.ravel(),cc.ravel()])
        rp[-6:]*=3.
        penalty=12*max(0.,gap_goal-macro) if final else 0.
        y,n=unpack(z)
        return np.r_[rp,penalty,around*(y-goals).ravel(),.002*(np.linalg.norm(z[6:].reshape(2,3),axis=1)-1)]
    return get,res,unpack


def solve(starts,H,N,U,L,upper,li,final,goals,around=.001,maxcall=100):
    target=.020
    get,res,unpack=make_problem(H,N,U,L,upper,li,target,final,goals,around)
    best=None
    for j,z in enumerate(starts):
        ans=least_squares(res,z,ftol=2.e-9,xtol=3.e-9,gtol=2.e-9,max_nfev=maxcall,method='trf')
        a,c,p,amp=get(ans.x);y,n=unpack(ans.x)
        mins=np.minimum(a.min(axis=0),c.min(axis=0))
        score=min(min(mins),float(p.min()),float(amp))
        record=dict(score=float(score),individual_by_gate=mins.tolist(),pair=p.ravel().tolist(),
                    macro_slack=float(amp),objective=float(np.dot(ans.fun,ans.fun)),evaluations=ans.nfev,
                    positions=y.tolist(),normals=n.tolist())
        if best is None or (score,-record['objective'])>(best['score'],-best['objective']):best=record
        if score>.003:break
    return best


def main():
    tic=time.perf_counter();out=Path('out');out.mkdir(exist_ok=True)
    cfg=json.loads(Path('input.json').read_text());k=int(cfg['group'])
    old=json.loads(next(Path('marks_bank').rglob('two-free-mark-work.json')).read_text())
    choice=old['summary']['best_normal'][k];ids=choice['pair'];idx=np.array(choice['rows'])
    dat=np.load(next(Path('old').rglob('complete-new-thick-cap-material-distance-audit.npz')))
    X=dat['physical'][idx];uv=dat['uv'];U=P*(dat['path_upper'][idx]+3e-6);H0=dat['h0']
    far=b.far_chords(uv,.30)
    L=np.linalg.norm(X[:,None,:]-H0[None,:,:],axis=2)
    for j in range(2):L[j]=np.maximum(L[j],(far/P-U[j][None,:]/P).max(axis=1))
    li=float(np.linalg.norm(X[0]-X[1]));mutual=choice['mutual_upper'];H,N=hard(uv,.30)
    tab={int(row[0]):row for row in np.loadtxt(next(Path('normals').rglob('sharper-initial-four.txt')),dtype=np.int64)}
    n0=unit(np.array([tab[id][4:7] for id in ids],dtype=float));orig=choice['track'];oldy=np.array(choice['terminal_pair'])
    d=unit(oldy[1]-oldy[0]);mid=oldy.mean(axis=0);goal_d=li-2*(RAD+.025)
    spread=mid+np.array([-.5,.5])[:,None]*goal_d*d
    starters=[]
    def state(y,n):return np.r_[np.array(y).ravel(),unit(np.asarray(n)).ravel()]
    for sign in [1,-1]:
        for frac in [1.,.55]:
            Y=frac*spread+(1-frac)*oldy
            starters.append(state(Y,[sign*d,-sign*d]))
    starters.extend([state(spread,choice['terminal_normals']),state(oldy,choice['terminal_normals'])])
    endpoints=[]
    for i,st in enumerate(starters):
        rec=solve([st],H,N,U,L,mutual,li,True,spread,maxcall=130)
        endpoints.append(rec);print('REAL_RELEASED_TERMINAL',k,i,json.dumps(rec),flush=True)
        (out/f'terminal-released-{k}.json').write_text(json.dumps(endpoints,indent=2))
        if rec['score']>.004:break
    end=max(endpoints,key=lambda v:(v['score'],-v['objective']))
    zero=dict(t=0.,positions=X.tolist(),normals=n0.tolist())
    end['t']=.30;track=[zero,end]
    for audit in range(3):
        carries=L.copy()
        for a in track:
            h,_=hard(uv,a['t'])
            carries=np.maximum(carries,np.linalg.norm(np.array(a['positions'])[:,None,:]-h[None,:,:],axis=2)/P)
        recs=[zero];ey=np.array(end['positions']);en=np.array(end['normals'])
        for j in range(1,7):
            t=j/20;h,n=hard(uv,t);s=t/.30
            goal=(1-s)*X+s*ey;prev=np.array(recs[-1]['positions'])
            initN=unit((1-s)*n0+s*en);prior=track[j] if len(track)==7 else orig[j]
            starts=[state(prior['positions'],prior['normals']),state(goal,initN),state(.5*(prev+goal),recs[-1]['normals'])]
            if j==6:starts=[state(ey,en)]+starts
            rec=solve(starts,h,n,U,carries,mutual,li,j==6,goal,around=.0007 if j==6 else .004,maxcall=110)
            rec['t']=t;recs.append(rec)
        track=recs;end=track[-1]
        # All coordinates are restored in the same world frame. Record changes
        # in lower distance constraints induced by any intermediate placement.
        actual=carries.copy()
        for v in track:
            h,_=hard(uv,v['t']);actual=np.maximum(actual,np.linalg.norm(np.array(v['positions'])[:,None,:]-h[None,:,:],axis=2)/P)
        diff=float(np.max(actual-carries));scores=[q['score'] for q in track[1:]]
        print('RELEASED_ALL_MARKED_KNOTS',k,audit,scores,diff,flush=True)
        report=dict(pair=ids,rows=idx.tolist(),T=.30,required=RAD,initial_chord=li,track=track,
                    largest_new_lower=diff,terminal_pair_covariance_lower=RAD+end['macro_slack'],seconds=time.perf_counter()-tic)
        (out/f'released-complete-surface-mark-track-{k}.json').write_text(json.dumps(report,indent=2))
        if min(scores)>.002 and diff<.001:break


if __name__=='__main__':main()

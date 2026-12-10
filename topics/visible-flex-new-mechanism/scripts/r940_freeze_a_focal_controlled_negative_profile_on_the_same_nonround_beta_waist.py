"""Freeze a smooth negative K after finding the limiting principal-curvature budget on an unchanged material waist."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from r940_seek_a_nonconstant_negative_profile_on_the_unchanged_swept_beta_waist_with_the_polar_height_constraint import initial,diff,solve,true_prices

def control(n,seed,degree):
    z,period=initial(n);z=z[:,:2].copy()
    L,*levels=seed;lam=.985/.296;ss=0.;state=np.array([1.,0.])
    def value(t,z):
        x=t/L;i=min(int(2*x),1);u=np.clip(2*x-i,0,1);u=u*u*(3-2*u)
        fraction=levels[i]*(1-u)+levels[i+1]*u
        k,m=z.T
        # S + lambda I >= 0 is equivalent to -K <= lambda(k+m^2/(k+lambda)).
        return max(.015,fraction*lam*np.min(k+m*m/(k+lam)))
    def f(t,z,c):
        k,m=z.T;power=value(t,z);nn=(m*m-power)/k
        d=diff(np.c_[m,nn],period/n)/c[0];b=c[1]/c[0]
        return np.c_[d[:,0]+b*(nn-k),d[:,1]-2*b*m],np.array([c[1],power*c[0]])
    at=np.linspace(0,L,101);vs=[np.sqrt(value(0,z))]
    for end in at[1:]:
        while ss<end-1e-14:
            if z[:,0].min()<.01 or not np.isfinite(z).all():return None
            k,m=z.T;vt=value(ss,z)
            h=min(end-ss,.65*period/(n*np.max((abs(m)+np.sqrt(vt))/k))*state[0],.007)
            a,aa=f(ss,z,state);b,bb=f(ss+h/2,z+h*a/2,state+h*aa/2)
            c,cc=f(ss+h/2,z+h*b/2,state+h*bb/2);d,dd=f(ss+h,z+h*c,state+h*cc)
            z+=h*(a+2*b+2*c+d)/6;state+=h*(aa+2*bb+2*cc+dd)/6;ss+=h
        vs.append(np.sqrt(value(ss,z)))
    # The argument of the Bernstein polynomial is x=t^2(3-2t), hence fit the
    # physical control at the inverse step locations. The endpoint jets are flat to first order.
    uu=np.linspace(0,1,10001);tx=np.interp(np.arange(degree+1)/degree,uu*uu*(3-2*uu),uu)
    return dict(L=L,controls=np.interp(tx,at/L,vs).tolist())

def penalty(v):
    if 'failed_depth' in v:return 1e4
    return 45*max(0,v['focal']-.995)+30*max(0,v['observed_diameter']-2.945)+30*max(0,-v.get('weighted_support',v['support']))+10*max(0,v['latitude_max'])

def ranks(v):
    if 'failed_depth' in v:return [1e5]*3
    p=penalty(v)
    return [p+min(10,max(0,v['pole_required']-1.465)),p+1000*v['minimum_y']+.05*min(8,v['pole_required']),p+2*max(0,v['height_rise']-2.945)+.1*min(8,v['pole_required'])]

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    history=next(Path(sys.argv[3]).rglob('profile-records.json'));data=json.loads(history.read_text())
    old=data['coarse']
    print(json.dumps(dict(prior_best_height_among_feasible=sorted([x for x in old if 'pole_required' in x and x['focal']<1 and x['observed_diameter']<2.9484],key=lambda x:x['pole_required'])[:2])),flush=True)
    coarse=[]
    for seed in cfg['seeds']:
        v=control(cfg['coarse'],seed,cfg['degree'])
        if v is None:continue
        r,_=solve(cfg['coarse'],v,cfg);r['seed']=seed;coarse.append(r)
    inds=set()
    for which in range(3):
        inds.update(sorted(range(len(coarse)),key=lambda i:ranks(coarse[i])[which])[:cfg['select']])
    middle=[]
    for i in sorted(inds):
        r,f=solve(cfg['middle'],coarse[i]['params'],cfg)
        if f is None:continue
        r['seed']=coarse[i]['seed']
        try:r['outer']=true_prices(f,.296,1.172)
        except ValueError:r['outer']=None
        middle.append(r)
    def finalrank(r):
        q=r['outer'];br=6 if q is None else (2*max(0,q['lowest'][0]+.005)+2*max(0,.005-q['highest'][0])+3*max(0,-q['signed_exposure_ratio']))
        return ranks(r)[0]+br-(1 if r['minimum_y']<-.002 else 0)
    winner=min(middle,key=finalrank);fine,f=solve(cfg['fine'],winner['params'],cfg);fine['seed']=winner['seed']
    if f is not None:
        try:fine['outer']=true_prices(f,.296,1.172)
        except ValueError:fine['outer']=None
        outfile=out/'actual-focal-controlled-bernstein-negative-profile-and-beta-waist.npz'
        np.savez_compressed(outfile,**f,L=winner['params']['L'],controls=winner['params']['controls'])
        fine['member']=hashlib.sha256(outfile.read_bytes()).hexdigest()
    print(json.dumps(dict(coarse=len(coarse),middle=middle,fine=fine)),flush=True)
    (out/'all-frozen-feedback-profile-fields-and-prices.json').write_text(json.dumps(dict(coarse=coarse,middle=middle,fine=fine)))
if __name__=='__main__':main()

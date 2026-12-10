"""Read one entire terminal position, measure its incoming curvature trace and continue its actual full frame into positive K."""
from pathlib import Path
import hashlib,json,sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.special import airy,airye
import r940_carry_seat_preserving_curvature_changes_through_a_fixed_width_saddle_before_pricing_the_actual_final_phase as band
from r940_match_two_incoming_characteristic_phases_to_the_same_full_width_terminal_curvature_wave import all_supports
TAU=2*np.pi

def new_metric(C,q,n,t):
    L=t/n
    def end(K,ret=False):
        g=solve_ivp(lambda v,y:[y[1],-K*(v/L)*y[0]],(0,L),[C,q],rtol=1e-12,atol=1e-14,
                    dense_output=ret,max_step=L/10)
        return g if ret else g.y[1,-1]**2+K*g.y[0,-1]**2-1
    k=brentq(end,1e-12,4/C**2,xtol=1e-14)
    sol=end(k,True)
    c1,q1=sol.y[:,-1];h=np.sqrt(k)
    phi=np.arctan2(h*c1,q1)
    length=L+(np.pi-phi)/h
    def CJ(v):
        if v<=L:return sol.sol(v)
        d=v-L;cc=np.cos(h*d);ss=np.sin(h*d)
        return np.array([c1*cc+q1*ss/h,-h*c1*ss+q1*cc])
    return k,length,CJ
def arc_data(state):
    count=len(state);u=TAU*np.arange(count)/count
    a=state[:,2];abar=a.mean()
    freq=np.fft.fftfreq(count)*count
    A=np.fft.fft(a-abar)
    anti=np.zeros(count,complex);anti[1:]=A[1:]/(1j*freq[1:])
    d=np.fft.ifft(anti).real
    xi=u+(d-d[0])/abar
    if np.any(np.diff(np.r_[xi,TAU])<=0):raise ValueError('angular density is not positive')
    z=CubicSpline(np.r_[xi,TAU],np.vstack([state[:,:2],state[:1,:2]]),axis=0,bc_type='periodic')(u)
    return np.fft.rfft(z,axis=0)/count,abar
def impedance(m,n,a,K,t):
    lam=(K*(m/(n*a))**2/t)**(1/3)
    end=lam*t
    ai,ap,bi,bp=airye(end)
    h=(m/(n*a))*np.sqrt(K)
    ratio=-(lam*ap+h*ai)/(lam*bp+h*bi)*np.exp(-4*end**1.5/3)
    A,Ap,B,Bp=airy(0)
    return -lam*(Ap+ratio*Bp)*n*a/(m*(A+ratio*B))
def curve_score(v,target,n,name,kmax=None):
    m=np.arange(len(v));test=(m>=n//3)&(m<=min(4*n,len(m)-1));p=v[test,1];d=v[test,0];Z=target[test]
    wt=np.vdot(d,d).real;diff=p+1j*Z*d
    return dict(field=name,bins=int(test.sum()),rho_rms=float(np.sqrt(2*wt)),p_rms=float(np.sqrt(2*np.vdot(p,p).real)),
                complex_ratio=[float(x) for x in [(1j*np.vdot(d,p)/wt).real,(1j*np.vdot(d,p)/wt).imag]],
                relative_mismatch=float(np.linalg.norm(diff)/max(1e-14,np.sqrt(np.vdot(p,p).real+np.linalg.norm(Z*d)**2))),
                absolute_mismatch=float(np.sqrt(2)*np.linalg.norm(diff)))
def price_trace(state,n,C,q,cfg):
    z,a=arc_data(state);m=np.arange(len(z));out=[]
    for t in cfg['ramp_lengths']:
        K,L,_=new_metric(C,q,n,t)
        Z=np.zeros(len(z));Z[1:]=impedance(m[1:],n,a,K,t)
        out.append(dict(t=t,K=K,pole_length=L,main=curve_score(z,Z,n,'whole'),zn=float(Z[n]),
                        z2n=float(Z[2*n])))
    return out
def keep_positive(st,base,cfg,choice,number):
    n=int(st['frequency']);step=len(st['state'])//number
    Z=st['state'][::step].copy();sp=st['initial_speed'][::step];sraw=st['initial_arclength'][::step]
    scale=float(st['period'])/TAU
    C=float(st['J'])*scale;q=float(st['Jp'])*scale
    t=choice['t'];K,total,CJ=new_metric(C,q,n,t)
    T=0.;rows=[];last=None
    for goal in cfg['positive_depths']:
        target=goal/n
        if target>=total:raise ValueError('outside the new intrinsic cap')
        while T<target-5e-15:
            dt=min(target-T,.35*TAU/number*max(.4,Z[:,2].min())/np.sqrt(K))
            def f(v,y):
                jj=CJ(v)/scale
                return band.rhs(v,y,*jj,K*min(1,v*n/t))
            aa=f(T,Z);bb=f(T+dt/2,Z+dt*aa/2);cc=f(T+dt/2,Z+dt*bb/2);dd=f(T+dt,Z+dt*cc)
            Z+=dt*(aa+2*bb+2*cc+dd)/6;T+=dt
            if not np.isfinite(Z).all() or Z[:,0].min()<.08:
                rows.append(dict(scaled=goal,failed_at=float(T*n),reason='curvature or finite-position domain lost'))
                return rows,last
        J,j=CJ(T)/scale;kg=K*min(1,T*n/t)
        q0=band.price(Z,sp,J,j,kg,float(st['period']),sraw,cfg['r'],cfg['H'])
        sup,_=all_supports(Z,J*scale,j*scale,cfg['r'],cfg['H'])
        zz,a=arc_data(Z);mm=np.arange(len(zz));ms=(mm>=n//3)&(mm<=4*n)
        row=dict(scaled=goal,depth=T,K=kg,physical=q0,support=sup,wave_rho=float(np.linalg.norm(zz[ms,0])),
                 wave_p=float(np.linalg.norm(zz[ms,1])))
        rows.append(row)
        if q0['shape']<.99 and q0['gram']<1e-6:last=(Z.copy(),row)
        if q0['gram']>.02 or q0['shape']>2:break
    return rows,last
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    f=next(Path(sys.argv[3]).rglob(cfg['member']));assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sha']
    st=dict(np.load(f));n=int(st['frequency']);base=st['state'];sc=float(st['period'])/TAU
    C=float(st['J'])*sc;q=float(st['Jp'])*sc
    fine=price_trace(base,n,C,q,cfg);coarse=price_trace(base[::2],n,C,q,cfg)
    sel=min(fine,key=lambda v:v['main']['relative_mismatch'])
    rho,p=base[:,:2].T;kstar=.99/cfg['r']
    positive_rate_limit=float(np.min(kstar/rho*(1-p*p/(kstar*rho-1))))
    bands=[];saved=None
    for m in [len(base)//2,len(base)]:
        rows,last=keep_positive(st,base,cfg,sel,m);bands.append(rows)
        if m==len(base) and last is not None:saved=last
    msha=None
    if saved is not None:
        ZZ,row=saved;met=new_metric(C,q,n,sel['t']);J,jp=met[2](row['depth'])/sc
        g=out/'actual-positive-continuation-of-the-periodic-strong-side-rim.npz'
        np.savez_compressed(g,state=ZZ,source_state=base,initial_speed=st['initial_speed'],initial_arclength=st['initial_arclength'],
                            period=st['period'],J=J,Jp=jp,frequency=n,positive_depth=row['depth'],terminal_K=row['K'],
                            positive_parameter=sel['t'],pole_length=sel['pole_length'],source=cfg['sha'])
        msha=hashlib.sha256(g.read_bytes()).hexdigest()
    ans=dict(traces=fine,coarse=coarse,selected=sel,all_physical_bands=bands,terminal_upper_K=positive_rate_limit,member=msha)
    (out/'true-positive-profile-geometry-and-all-registered-trace-mismatches.json').write_text(json.dumps(ans))
    print(json.dumps(dict(traces=[[z['t'],z['K'],z['zn'],z['main']['relative_mismatch']] for z in fine],
              selected=sel,rate_limit=positive_rate_limit,bands=[[[x['scaled'],x.get('physical',{}).get('gram'),
              x.get('physical',{}).get('shape'),x.get('support',{}).get('worst_ball')] for x in bb] for bb in bands],
              member=msha)),flush=True)
if __name__=='__main__':main()

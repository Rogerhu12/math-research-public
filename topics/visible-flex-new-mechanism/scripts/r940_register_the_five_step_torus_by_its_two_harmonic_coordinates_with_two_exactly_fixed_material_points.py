"""Make one explicit globally invertible material registration from the true
five-step torus periods. Its fitted displacement is an actual periodic C2 map.
The derivative guard and both fixed marks apply at every intermediate time."""
import gc,json,pathlib
from fractions import Fraction
import numpy as np
from scipy.ndimage import spline_filter
import r940_relabel_the_five_step_physical_torus_by_local_periodic_fields_under_all_time_relative_spectral_constraints as reg
Q=2**36;TWO=2*np.pi
def matspline(a):
    return np.stack([spline_filter(v,order=3,mode='grid-wrap') for v in a],axis=-1)
def cubic(t):
    return np.stack(((1-t)**3,3*t**3-6*t*t+4,-3*t**3+3*t*t+3*t+1,t**3),1)/6
def derivatives(t):
    return np.stack((-(1-t)**2/2,1.5*t*t-2*t,-1.5*t*t+t+.5,t*t/2),1)
def seconds(t):return np.stack((1-t,3*t-2,1-3*t,t),1)
def spline(c,x,second=False):
    n,m=c.shape[:2];a=x[:,0]*n;b=x[:,1]*m
    i=np.floor(a).astype(int);j=np.floor(b).astype(int);ta=a-i;tb=b-j
    idx=np.arange(-1,3);z=c[(i[:,None,None]+idx[None,:,None])%n,(j[:,None,None]+idx[None,None,:])%m]
    ax,bx=cubic(ta),cubic(tb);dx,dy=derivatives(ta)*n,derivatives(tb)*m
    def mix(p,q):return np.einsum('pi,pj,pijk->pk',p,q,z,optimize=True)
    p=mix(ax,bx);J=np.stack((mix(dx,bx),mix(ax,dy)),axis=1)
    if not second:return p,J
    return p,J,np.stack((mix(seconds(ta)*n*n,bx),mix(dx,dy),mix(ax,seconds(tb)*m*m)),axis=1)
marks=np.array([[1/8,0.],[5/8,0.]])
def centered(c,x,second=False):
    y,J,*HH=spline(c,x,second);a,b=spline(c,marks)[0];z=TWO*(x[:,0]-1/8);chi=(1+np.cos(z))/2
    y=y-b-chi[:,None]*(a-b)
    J[:,0]+=np.pi*np.sin(z)[:,None]*(a-b)
    if not second:return y,J
    H=HH[0];H[:,0]+=(2*np.pi**2)*np.cos(z)[:,None]*(a-b)
    return y,J,H
def coupled_guess(pots):
    charts=[matspline(u) for u in pots];n,m=charts[0].shape[:2]
    x=np.stack(np.meshgrid(np.arange(n)/n,np.arange(m)/m,indexing='ij'),axis=-1).reshape(-1,2)
    q=x+spline(charts[0],x)[0];ph=spline(charts[0],marks[:1])[0]
    out=[];history=[]
    for k,c in enumerate(charts):
        d=np.zeros_like(x);b=spline(c,marks[:1])[0]-ph;tar=q+b
        for _ in range(12):
            p,j=spline(c,x+d);delta=tar-(x+d+p)
            JJ=(j+np.eye(2)).swapaxes(-1,-2)
            a=JJ.swapaxes(-1,-2)@JJ+1e-6*np.eye(2)
            v=np.linalg.solve(a,(JJ.swapaxes(-1,-2)@delta[...,None]))[...,0]
            lengths=np.linalg.norm(v,axis=1);d+=v*np.minimum(1,.065/np.maximum(lengths,1e-16))[:,None]
        p,j=spline(c,x+d);res=float(np.max(np.linalg.norm(tar-(x+d+p),axis=1)))
        cc=matspline(d.T.reshape(2,n,m));ci=np.rint(cc*Q).astype(np.int64);out.append(ci);history.append(res)
    out[0][:]=0
    return np.asarray(out),history
def weights(q):
    return [(1-q)**3/6,(3*q**3-6*q**2+4)/6,(-3*q**3+3*q**2+3*q+1)/6,q**3/6]
def exact_eval(c,x):
    n,m=c.shape[:2];t=x*n;i=t.numerator//t.denominator;wa=weights(t-i);wb=weights(Fraction(0))
    return [sum(wa[k]*wb[l]*int(c[(i+k-1)%n,(l-1)%m,d]) for k in range(4) for l in range(4))/Q for d in range(2)]
def derivative_guard(ci):
    n,m=ci.shape[1:3];worst=Fraction()
    for c in ci:
        p=exact_eval(c,Fraction(1,8));q=exact_eval(c,Fraction(5,8))
        x=np.max(abs(np.roll(c,-1,axis=0)-c),axis=(0,1))
        y=np.max(abs(np.roll(c,-1,axis=1)-c),axis=(0,1))
        # Cubic cardinal derivative is a convex combination of consecutive
        # control differences times the grid frequency, including periodic wrap.
        mx=[Fraction(n*int(x[k]),Q)+Fraction(22,7)*abs(p[k]-q[k]) for k in range(2)]
        my=[Fraction(m*int(y[k]),Q) for k in range(2)]
        worst=max(worst,sum(z*z for z in mx+my))
    return worst
def cot(ci,h):
    t=np.clip(h/.7,0.,1.)*(len(ci)-1);j=min(int(np.floor(t)),len(ci)-2);v=t-j
    w=v**3*(10-15*v+6*v*v)
    return ((1-w)*ci[j]+w*ci[j+1])/Q
def jets(scene,c,h,x,a,second=False):
    y,J,*H=centered(c,x,second);z=x+a*y
    L=np.array([scene.L,TWO]);st=z*L
    W=np.concatenate([scene.six(h,st[k:k+3072,0],st[k:k+3072,1]) for k in range(0,len(st),3072)])
    D=(np.eye(2)+a*J)*L[None,None,:]/L[None,:,None]
    first=D@W[:,1:3]
    if not second:return first@first.swapaxes(-1,-2)
    out=[W[:,0],first[:,0],first[:,1]]
    for off,(i,j) in enumerate(((0,0),(0,1),(1,1))):
        A,B=D[:,i,0],D[:,i,1];C,E=D[:,j,0],D[:,j,1]
        traj=(a*H[0][:,off])*L[None,:]/(L[i]*L[j])
        out.append((A*C)[:,None]*W[:,3]+(A*E+B*C)[:,None]*W[:,4]+(B*E)[:,None]*W[:,5]+np.einsum('ni,nij->nj',traj,W[:,1:3]))
    return np.stack(out,axis=1)
def grid(n,m):
    return np.stack(np.meshgrid(np.arange(n)/n,np.arange(m)/m,indexing='ij'),axis=-1).reshape(-1,2)
def trial(scene,ci,hs,x,amps):
    vals=[[] for a in amps]
    for h in hs:
        c=cot(ci,h)
        for j,a in enumerate(amps):
            G=jets(scene,c,h,x,a)
            vals[j].append(G[:,(0,0,1),(0,1,1)])
    score=[]
    for g in vals:
        g=np.asarray(g);log,d=reg.pa.pair_extrema(g)
        score.append(float(log.max()))
    return score
def main():
    z=np.load(next(pathlib.Path('.').rglob('repaired-whole-torus-after-strict-localized-world-fields.npz')))
    e=np.load(next(pathlib.Path('.').rglob('area-normalized-physical-torus-and-period-witnesses.npz')))
    P=reg.pa.bsh.prep(384,12288);scene=reg.Scene(z,P)
    ci,res=coupled_guess(e['all_real_period_potentials']);bb=derivative_guard(ci)
    # Every amplitude below is a dyadic rational; the checked inequality uses integers/Fractions.
    kk=min(1024,int(900/np.sqrt(max(float(bb),1e-20))))
    while Fraction(kk,1024)**2*bb>=Fraction(81,100):kk-=1
    ai=sorted(set([0,max(0,kk//8),max(0,kk//4),max(0,kk//2),max(0,3*kk//4),kk]))
    aa=np.array(ai)/1024;cost=trial(scene,ci,np.linspace(0,.7,29),grid(99,34),aa)
    order=np.argsort(cost);pick=ai[int(order[0])];af=pick/1024
    held=trial(scene,ci,np.linspace(0,.7,67),grid(153,53),[0.,af])
    hs=np.linspace(0,.7,57);x=grid(96,32)
    six=np.stack([jets(scene,cot(ci,h),h,x,af,True).reshape(96,32,6,3) for h in hs])
    actual=np.max(np.abs(np.stack([centered(cot(ci,h),marks)[0] for h in hs])))
    np.savez_compressed('new-material-map-from-the-two-periods-of-the-five-step-torus.npz',
                        phase=hs,six=six,integer_spline_controls=ci,unit=Q,amplitude=pick,
                        amplitude_den=1024,mark_coordinates=marks,training_scores=cost,held=held)
    out=dict(controls=list(ci.shape),control_unit=Q,displacement_guard_squared=str(bb),max_alpha_integer=kk,
             amplitude_denominator=1024,training_scores=[[a,float(s)] for a,s in zip(ai,cost)],selected=pick,
             held_original_and_new=held,max_harmonic_root_residual=max(res),sampled_mark_error=float(actual),
             spatial_co_lipschitz_lower=1-af*np.sqrt(float(bb)))
    with open('true-harmonic-coordinate-material-map-on-five-step-torus.json','w') as fp:json.dump(out,fp)
    print('RESULT '+json.dumps(out,separators=(',',':')))
if __name__=='__main__':main()

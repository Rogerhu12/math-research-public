"""Complete closed Bishop registration, remote-foot screens, and exact differential
formulas for the start of a three-coordinate whole-torus correction."""
import json,pathlib
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.spatial import ConvexHull
from scipy.spatial.distance import pdist
import r940_keep_the_entire_spine_curvature_profile_while_unwinding_a_thick_closed_torus_and_measure_the_only_remaining_shear as spine
TAU=2*np.pi
S=20/7
RBAR=.95
D_CAP=9.50
def prefix(v):
    return spine.integ(v)
def deriv(v,period):
    n=len(v);shape=(n,)+(1,)*(v.ndim-1)
    return np.fft.ifft(np.fft.fft(v,axis=0)*(1j*TAU*np.fft.fftfreq(n)*n/period).reshape(shape),axis=0).real
def normal_transport(T,j0):
    n=len(T);U=np.zeros_like(T);U[j0]=[0,0,1]
    first=U[j0].copy()
    for step in range(n):
        i=(j0+step)%n;j=(i+1)%n
        v=U[i]-(U[i]@T[j])/(1+T[i]@T[j])*(T[i]+T[j]);v/=np.linalg.norm(v)
        if step==n-1:return U,np.linalg.norm(v-first)
        U[j]=v
def prep(ns,nq):
    t=TAU*np.arange(nq)/nq;grid=np.r_[t,TAU];rr=spine.tangent(t,0,0)
    arc=S*prefix(rr[-1]);L=arc[-1];s=L*np.arange(ns)/ns
    phase=CubicSpline(arc,grid)(s);ell0=prefix(rr[3])
    first=spine.tangent(phase,0,0);kap=first[3]/(S*first[-1]);dk=deriv(kap,L)
    return t,grid,s,L,CubicSpline(grid,ell0)(phase),ell0[-1],kap,dk,arc,ell0
def physical(P,h,b,m):
    t,grid,s,L,ell,C,kap,dk,s0p,ell0=P;T,N,B,speed,kg,_=spine.tangent(t,h,b,m)
    turns=prefix(speed);phase=CubicSpline(turns,grid)(ell)
    # A nonsingular quadrature for the actual center curve independent of an abrupt inverse-turn clock.
    orig_phase=CubicSpline(ell0,grid)(np.clip(turns[:-1],0,C));old=spine.tangent(orig_phase,0,0)
    cap0=old[3]/(S*old[-1]);dxdt=T*(speed/cap0)[:,None]
    pos=prefix(dxdt);closure=np.linalg.norm(pos[-1])
    pos-=np.linspace(0,1,len(pos))[:,None]*pos[-1];pos[-1]=pos[0]
    axis=CubicSpline(grid,pos,bc_type='periodic')(phase);axis-=axis.mean(axis=0)
    U0,hol=normal_transport(T,len(t)//8);us=CubicSpline(grid,np.vstack([U0,U0[:1]]),bc_type='periodic')(phase)
    TT,NN,BB,_,gg,_=spine.tangent(phase,h,b,m)
    us-=TT*np.sum(us*TT,axis=1)[:,None];us/=np.linalg.norm(us,axis=1)[:,None]
    vs=np.cross(TT,us);tau=gg*kap
    return axis,TT,NN,BB,us,vs,tau,dict(frame_period=float(hol),position_period=float(closure),
            root_err=abs(float(turns[-1]-C)),min_spherical_speed=float(speed.min()))
def six(P,data,nu):
    axis,T,N,B,U,V,tau,stat=data;kap=P[6];dk=P[7];u=TAU*np.arange(nu)/nu
    c=np.cos(u)[None,:,None];s=np.sin(u)[None,:,None];pol=U[:,None]*c+V[:,None]*s
    tang=-U[:,None]*s+V[:,None]*c;inn=lambda v,w:np.sum(v[:,None]*w,axis=-1,keepdims=True)
    ck=kap[:,None,None]*inn(N,pol);dkpol=dk[:,None,None]*inn(N,pol)+(kap*tau)[:,None,None]*inn(B,pol)
    A=1-ck
    return np.stack((axis[:,None]+pol,A*T[:,None],tang,-dkpol*T[:,None]+A*kap[:,None,None]*N[:,None],
        -kap[:,None,None]*inn(N,tang)*T[:,None],-pol),axis=-2)
def far(P,data):
    X,T,*_=data;s=P[2];L=P[3];ell=P[4];C=P[5];kap=P[6];ds=L/len(s);low=np.inf;ij=None
    for i in range(0,len(s),48):
        D=X[None]-X[i:i+48,None];length=np.linalg.norm(D,axis=-1)
        turn=abs(ell[None]-ell[i:i+48,None]);turn=np.minimum(turn,C-turn)
        a=abs(np.sum(T[i:i+48,None]*D,axis=-1));b=abs(np.sum(T[None]*D,axis=-1))
        # If the unknown foot lies within half a true arclength cell, the two center
        # corrections together cost at most ds, and a unit tangent changes <= K ds/2.
        # The physical numerical point errors are checked by refinement, not certified here.
        tol=ds+length*kap.max()*ds/2+3e-6
        ok=(turn+kap.max()*ds>=np.pi)&(a<=tol)&(b<=tol)
        bb=np.where(ok,(length-ds)/2.,np.inf);ij0=np.unravel_index(np.argmin(bb),bb.shape)
        if bb[ij0]<low:low=bb[ij0];ij=(i+int(ij0[0]),int(ij0[1]))
    return float(low),ij
def main():
    old=json.load(open(next(pathlib.Path('.').rglob('complete-fixed-curvature-torus-transport-and-physical-geometry.json'))))
    reps=[];save={};choices=[]
    for m in [6,10]:
        tab=next(r for r in old if r['m']==m and r['grid'][0]==1152)['phases']
        for ns,nq in [(384,4096),(1080,12288)]:
            P=prep(ns,nq);W0=None;d0=66/7;rows=[];chords=[];Ms=[]
            for j,r in enumerate(tab):
                d=physical(P,r['h'],r['b'],m);W=six(P,d,48);X=W[...,0,:]
                if W0 is None:W0=W.copy()
                A=np.linalg.norm(W[...,1,:],axis=-1);A0=np.linalg.norm(W0[...,1,:],axis=-1)
                lam=(A/A0)**2;Ms.append(A*A)
                pai=np.linalg.norm(X[ns//8]-X[5*ns//8],axis=-1);chords.append(pai)
                chord0=chords[0];am=abs(pai-chord0)/2.
                R,idx=far(P,d);diam=spine.diameter(d[0])+2
                minE=np.min(Ms,axis=0);maxE=np.max(Ms,axis=0)
                lower=P[3]/2-P[5]/2
                possible=(np.max(chords,axis=0)<lower-.012)&(np.min(chords,axis=0)>2*RBAR+.015)
                ix=np.argmax(np.where(possible,am,-1))
                previous=[k['remote_axis_screen'] for k in rows]
                g=dict(j=j,h=r['h'],b=r['b'],diam=diam,macro_eligible=float(am[ix]) if possible[ix] else -1,
                    u_index=int(ix),raw_macro=float(am.max()),current_chord=float(pai[ix]),
                    max_chord=float(np.max(chords,axis=0)[ix]),initial_chord=float(chord0[ix]),intrinsic_lower=lower,
                    image=max(0.,(diam-d0)/2),remote_axis_screen=R,remote_active=idx,
                    prior_min_remote=min(previous+[R]),local_axis_focal=float(1/P[6].max()),
                    g_range=[float(lam.min()),float(lam.max())],common_minimax=float(np.max((maxE-minE)/(maxE+minE))),
                    **d[-1])
                rows.append(g)
            reps.append(dict(m=m,layout=[ns,nq],phases=rows))
            if ns==1080:
                ok=[r for r in rows if r['macro_eligible']>=.3*D_CAP+.12 and r['prior_min_remote']>1+RBAR+.008 and r['image']>.10]
                if ok:
                    q=min(ok,key=lambda r:(r['common_minimax'],r['j']))
                    choices.append(dict(m=m,**q))
            print('PASS',m,ns,flush=True)
    best=min(choices,key=lambda r:r['common_minimax']) if choices else None
    if best:
        m=best['m'];last=best['j'];tab=next(r for r in old if r['m']==m and r['grid'][0]==1152)['phases']
        P=prep(192,12288);sel=np.unique(np.rint(np.linspace(0,last,7)).astype(int))
        save['indices']=sel;save['u_index_48']=np.array(best['u_index']);save['spine_L']=np.array(P[3])
        for j in range(last+1):
            r=tab[j];save['six_'+str(j)]=six(P,physical(P,r['h'],r['b'],m),48)
    with open('parallel-frame-complete-torus-metric-and-remote-material-foot-audit.json','w') as f:json.dump(dict(reports=reps,best=best),f)
    if save:np.savez_compressed('complete-three-coordinate-torus-seeds-with-all-six-traces.npz',**save)
    print('RESULT '+json.dumps(dict(best=best,layouts=[dict(m=r['m'],layout=r['layout'],end=r['phases'][-1],
         first_macro=next((k for k in r['phases'] if k['macro_eligible']>=.3*D_CAP),None)) for r in reps]),separators=(',',':')))
if __name__=='__main__':main()

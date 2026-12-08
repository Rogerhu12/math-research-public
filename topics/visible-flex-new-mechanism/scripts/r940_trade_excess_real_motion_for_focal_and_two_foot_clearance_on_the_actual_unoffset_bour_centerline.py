"""Trade a verified excess of actual endpoint motion for complete centerline clearance on a shared material-speed curve."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import minimize
import unoffset as raw

T=2*np.pi
def registered_points(c,i,r):
    u=np.arange(32)*c['C'].shape[1]//32
    w=np.arange(12)*T/12
    return (c['C'][i,u,None,:]+r*(c['N'][i,u,None,:]*np.cos(w)[None,:,None]+c['B'][i,u,None,:]*np.sin(w)[None,:,None])).reshape(-1,3)
def signed(x,y,w):
    ids=np.array(w['labels']);mu=np.asarray(w['weights']);mu=mu/mu.sum();x=x[ids];y=y[ids];x=x-mu@x;y=y-mu@y
    U,s,V=np.linalg.svd(x.T@(mu[:,None]*y));sg=w['sign']*np.linalg.det(U@V)
    return np.sqrt(max(0,np.sum(mu*((x*x+y*y).sum(-1)))-2*(s[0]+s[1]+sg*s[2])))
class Check:
    def __init__(self,n,nt,labels,i0):
        self.n=n;self.nt=nt;self.labels=labels;self.i0=i0
        i,j=np.triu_indices(n,1);self.pairs=(i,j);self.k=np.fft.fftfreq(n,1/n)
        # A normal radius is sampled at both ends of every chord. Near chords and all distant pairs are retained.
        d=np.minimum(j-i,n-j+i)
        self.groups=[(i>=lo)&(i<hi)&(d>=step0)&(d<step1)
                     for step0,step1 in [(1,n//12),(n//12,n//2+1)] for lo,hi in zip(np.linspace(0,n,5,dtype=int)[:-1],np.linspace(0,n,5,dtype=int)[1:])]
        self.groups=[z for z in self.groups if z.any()]
    def at(self,p):
        n=self.n;c=raw.center(p,n,raw.pitches(p,self.nt))
        if c is None:return None
        C=c['C'];T0=c['T'];i,j=self.pairs;ku=raw.norm(np.cross(raw.diff(C,self.k,1),raw.diff(C,self.k,2)))/c['speed']**3
        d0=np.linalg.norm(C[self.i0,i]-C[self.i0,j],axis=-1).max()
        step=max(1,n//8);g=[(1/np.maximum(1e-13,ku[:,a:a+step].max(1)))/d0 for a in range(0,n,step)]
        xx=[]
        for x,t in zip(C,T0):
            dx=x[i]-x[j];q2=(dx*dx).sum(-1);div=np.maximum(raw.norm(np.cross(dx,t[i])),raw.norm(np.cross(dx,t[j])))
            rr=q2/np.maximum(2*div,1e-18)
            xx.append([rr[q].min()/d0 for q in self.groups])
        q=np.r_[np.array(g).ravel(),np.array(xx).ravel()]
        # Independent radius is a real physical unknown, normalized by the initial spine diameter.
        R=p[9]*d0;D=d0+2*R;i1=0 if self.i0==-1 else -1
        x=registered_points(c,self.i0,R);y=registered_points(c,i1,R)
        macro=min(signed(x,y,w) for w in self.labels)/D
        de=abs(np.linalg.norm(C[i1,i]-C[i1,j],axis=-1).max()-d0)/(2*D)
        h=np.r_[R/D,(q*d0-R)/D];return dict(h=h,macro=macro,de=de,R=R,D=D,ge=h.min(),q=q)
def brief(x):return {k:float(x[k]) for k in ['ge','macro','de','R','D']}
def go(p,labels,i0,out,rep,n,nt,nf,ntf,count):
    grid=Check(n,nt,labels,i0);fine=Check(nf,ntf,labels,i0);move=raw.move.copy();move[9]=.024
    lo,hi=raw.lower.copy(),raw.upper.copy();lo[9]=.06;hi[9]=.27
    for it in range(count):
        x=grid.at(p);q=fine.at(p)
        if x is None or q is None:raise RuntimeError('missing retained center')
        hh=lambda z:np.r_[z['h'],z['macro']-.315,z['de']-.021]
        H=hh(x);cols=[]
        for j,s in enumerate(move):
            h=8e-5*s;dp=np.zeros(len(p));dp[j]=h
            a,b=grid.at(p-dp),grid.at(p+dp)
            if a is None or b is None:cols.append(np.zeros_like(H))
            else:cols.append((hh(b)-hh(a))/(2*8e-5))
        J=np.array(cols).T;hg=len(x['h']);base=q['ge']
        best=None
        for trust in (.95,.45,.23,.10,.04,.015):
            bounds=list(zip(np.maximum(-trust,(lo-p)/move),np.minimum(trust,(hi-p)/move)))+[(-.1,.25)]
            def cons(y):
                a=H+J@y[:-1];return np.r_[a[:hg]-y[-1],a[hg:]]
            Jac=np.c_[J,np.r_[-np.ones(hg),0.,0.]]
            def fun(y):return -y[-1]+.0009*np.dot(y[:-1],y[:-1])
            def der(y):return np.r_[.0018*y[:-1],-1.]
            sol=minimize(fun,np.r_[np.zeros(len(p)),min(x['ge'],.07)],jac=der,bounds=bounds,method='SLSQP',
                         constraints=[dict(type='ineq',fun=cons,jac=lambda y:Jac)],options=dict(ftol=1e-12,maxiter=200))
            for fac in (1.,.5,.25,.125,.0625):
                pp=p+fac*sol.x[:-1]*move;row=grid.at(pp)
                if row is None or row['macro']<.313 or row['de']<.019 or row['ge']<base-.0001:continue
                rf=fine.at(pp)
                if rf is None or rf['macro']<.313 or rf['de']<.019:continue
                if rf['ge']>base+1e-7 and (best is None or rf['ge']>best[0]):best=(rf['ge'],pp,rf,fac)
            if best is not None:break
        step=dict(n=n,nt=nt,iteration=it,before=brief(q));rep['history'].append(step)
        if best is None:print('clearance stationary',step,flush=True);break
        _,p,q,fac=best;step.update(after=brief(q),factor=fac)
        rep['parameter']=p.tolist();(out/'new-unoffset-clearance-continuation.json').write_text(json.dumps(rep,indent=1))
        print('actual center clearance',it,step['after'],flush=True)
        if q['ge']>.109:break
    return p
def main():
    out=Path('world');out.mkdir(exist_ok=True)
    prev=json.loads((Path('previous')/'all-unoffset-centerlines.json').read_text());start=prev['rows'][2]
    p=np.asarray(start['parameter']);i0=start['initial'];d=start['D0']-2*start['radius']
    p[9]=start['radius']/d;labels=start['weights'];rep=dict(start=2,history=[],labels=labels,parameter=p.tolist(),initial=i0)
    p=go(p,labels,i0,out,rep,96,9,192,19,22)
    p=go(p,labels,i0,out,rep,192,15,320,29,9)
    for n,ns in [(384,33),(640,41)]:
        x=Check(n,ns,labels,i0).at(p);print('independent full center clearance',n,ns,brief(x),flush=True)
        rep.setdefault('independent',[]).append(brief(x))
    # Keep the physical optimized radius in the final Cartesian surface.
    rr=rep['independent'][-1]['R'];raw0=raw.assess(p,384,25,True)
    raw0['radius']=rr;raw0['initial']=i0;rep['actual']=raw0
    (out/'new-unoffset-clearance-continuation.json').write_text(json.dumps(rep,indent=1))
    if rep['history'] and any('after' in t for t in rep['history']):
        raw.check(p,raw0,out,'clearance-physical')
if __name__=='__main__':main()

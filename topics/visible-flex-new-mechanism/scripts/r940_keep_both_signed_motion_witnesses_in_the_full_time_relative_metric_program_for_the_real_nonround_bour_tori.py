"""Restore the actual nonround support body, keep both endpoint witnesses and correct the full moving metric using all time pairs."""
from pathlib import Path
from functools import lru_cache
import json
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import linprog
import support as S
from sections import signed_witness
T=2*np.pi
def hat(t):
    knots=np.linspace(0,1,4)
    return np.maximum(0.,1-3*np.abs(np.asarray(t)[...,None]-knots))
def direction(g,h):
    e,f,n=np.moveaxis(g,-1,0);v,w,k=np.moveaxis(h,-1,0)
    dh=v*k-w*w;dg=e*n-f*f;tr=e*k+n*v-2*f*w
    d=np.sqrt(np.maximum(0,tr*tr-4*dh*dg));high=(tr+d)/(2*dh);low=dg/(dh*high)
    s=np.where(np.log(high)>=-np.log(low),1.,-1.);lam=np.where(s>0,high,low)
    a=e-lam*v;b=f-lam*w;c=n-lam*k;one=np.stack([-b,a],-1);two=np.stack([-c,b],-1)
    vec=np.where((a*a>=c*c)[...,None],one,two);mag=np.linalg.norm(vec,axis=-1)
    vec=np.where((mag>1e-15)[...,None],vec/np.maximum(1e-15,mag)[...,None],np.array([1.,0.]))
    p,q=np.moveaxis(vec,-1,0);z=np.stack([p*p,2*p*q,q*q],-1)
    return s*np.log(lam),s[...,None]*z/(g*z).sum(-1)[...,None],-s[...,None]*z/(h*z).sum(-1)[...,None]
def weightval(x,y,w):
    x=x[np.asarray(w['labels'])];y=y[np.asarray(w['labels'])];wt=np.array(w['weights']);wt/=wt.sum()
    x=x-wt@x;y=y-wt@y;u,s,v=np.linalg.svd(x.T@(wt[:,None]*y));pr=w['sign']*np.linalg.det(u@v)
    return np.sqrt(max(0.,np.sum(wt*((x*x+y*y).sum(-1)))-2*(s[0]+s[1]+pr*s[2])))
class Model:
    def __init__(self,data):
        self.p=np.array(data['parameters']);self.R=data['R'];self.dv=[data['rows'][j]['v'] for j in (0,-1)]
        self.target=data['target'];self.old=PchipInterpolator(np.linspace(0,1,len(data['rows'])),np.array([r['z'] for r in data['rows']]),axis=0)
        self.mu,self.mx=S.grid(49,53,.17)
        x=self.mark(0,np.zeros(18));y=self.mark(1,np.zeros(18));self.labels=[signed_witness(x,y,s) for s in (1,-1)]
        self.Dguard=2.65;self.endpoint_scale=None
        for a in np.arange(1.0,-.001,-.025):
            v=self.mark(1,a*self.old(1.));bounds=[weightval(x,v,w)/self.Dguard for w in self.labels]
            if min(bounds)>.321:
                self.endpoint_scale=max(0.,a);break
        if self.endpoint_scale is None:raise RuntimeError('unregistered parent did not retain the two signs')
        self.base=np.zeros((4,18));self.steps=np.r_[.38*np.ones(4),.085,.085,.12,.08,.08,.10,.06,.28,.21,.21,.115,.115,.09,.09]
    @lru_cache(maxsize=270)
    def body(self,t):
        v=(1-t)*self.dv[0]+t*self.dv[1];return S.Body(self.p,self.R,v)
    def coeff(self,t,C):
        return (1-(1-self.endpoint_scale)*t*t)*self.old(t)+hat(t)@(C*self.steps)
    def mark(self,t,z):
        b=self.body(t);a=b.solve(z,self.target)
        return b.six(self.mu,self.mx,z,a)[...,0,:].reshape(-1,3)
    def marc(self,C):
        x=self.mark(0,self.coeff(0.,C));y=self.mark(1,self.coeff(1.,C))
        return np.asarray([weightval(x,y,w)/self.Dguard for w in self.labels])
    def admissible(self,z):
        return (abs(z[9])+2*abs(z[10])<.82 and abs(z[16])+abs(z[17])<.82 and abs(z[:4]).max()<1.05 and abs(z[4:6]).max()<.22)
    def make(self,t,C,u,x):
        b=self.body(t);z=self.coeff(t,C)
        if not self.admissible(z):raise ValueError('orientation or physical range')
        a=b.solve(z,self.target);return b.metric(u,x,z,a)
    def tensor(self,C,nv,n,m,off,localcols=False):
        times=np.linspace(0,1,nv);u,x=S.grid(n,m,off);G=[];dl=[]
        for t in times:
            z=self.coeff(t,C);b=self.body(t);a=b.solve(z,self.target);G.append(b.metric(u,x,z,a).reshape(-1,3))
            if localcols:
                D=[]
                for k in range(18):
                    dp=np.zeros(18);dp[k]=self.steps[k]*1.5e-4
                    if k<6:aa,bb=b.solve(z+dp,self.target),b.solve(z-dp,self.target)
                    else:aa=bb=a
                    D.append((b.metric(u,x,z+dp,aa)-b.metric(u,x,z-dp,bb)).reshape(-1,3)/3e-4)
                dl.append(np.stack(D,-1))
        return np.array(G),dl
    def prices(self,C,nv,n,m,off,derivatives=False):
        G,D=self.tensor(C,nv,n,m,off,derivatives);times=np.linspace(0,1,nv);hatv=hat(times);values=[];JJ=[]
        mean=np.mean(G,axis=0);common=max(direction(g,mean)[0].max() for g in G)
        for i in range(nv):
            for j in range(i):
                w,di,dj=direction(G[i],G[j]);idx=np.argpartition(w,-min(len(w),12))[-min(len(w),12):]
                values.extend(w[idx])
                if derivatives:
                    qi=np.einsum('ni,nij->nj',di[idx],D[i][idx]);qj=np.einsum('ni,nij->nj',dj[idx],D[j][idx])
                    JJ.append((hatv[i][None,:,None]*qi[:,None,:]+hatv[j][None,:,None]*qj[:,None,:]).reshape(len(idx),-1))
        vals=np.array(values)
        if derivatives:
            J=np.vstack(JJ);idx=np.argsort(vals)[-min(570,len(vals)):];return float(vals.max()),float(common),vals[idx],J[idx]
        return float(vals.max()),float(common)
    def geometry(self,C,nv,n,m,full=False):
        rows=[];u,x=S.grid(n,m,.31);ma=-1.;ball=1.;d0=-1.;r=None;ends=[];gr=[]
        for i,t in enumerate(np.linspace(0,1,nv)):
            z=self.coeff(t,C)
            if not self.admissible(z):raise ValueError('inadmissible timeline')
            b=self.body(t);a=b.solve(z,self.target);W,G,row=S.actual(b,z,a,u,x,r)
            if i==0:d0=row['D'];r=d0/10
            rows.append(row);ma=max(ma,row['focal']);ball=min(ball,row['ball'])
            if i in (0,nv-1):ends.append(W[::2,::2,0,:].reshape(-1,3))
            if full and i in (0,nv//2,nv-1):
                np.savez_compressed(Path('world')/f'accepted-entire-support-time-{i}.npz',u=u[:,0],x=x[0],W=W,G=G,z=z,a=a,t=t,v=b.v,R=self.R,p=self.p)
        out=dict(max_focal=ma,ball=ball,D0=d0,area_range=float(np.ptp([r['area'] for r in rows])),Dchange=abs(rows[-1]['D']-d0)/2)
        if full:
            ws=[signed_witness(*ends,s) for s in (1,-1)]
            out.update(weights=ws,marked=min(v['lower'] for v in ws)/d0,rows=rows)
        return out
def harmonic_prices(model,C,order,raw_time,side):
    import anchored as an
    angles=S.grid(*order);y=np.stack([k.ravel() for k in np.meshgrid((np.arange(side[0])+.27)/side[0],(np.arange(side[1])+.19)/side[1],indexing='ij')],-1)
    obj=[];metrics=[];dens=[];H=[];lower=[];conformal=[]
    for t in raw_time:
        b=model.body(t);z=model.coeff(t,C);aa=b.solve(z,model.target)
        work=b.six(*angles,z,aa)
        o=an.ActualDensity(work,lambda q:(b.six(T*q[:,0],T*q[:,1],z,aa),None),y);hh=o.chart.P.H
        flat=np.exp(o.eta)[:,None,None]*np.sqrt(np.linalg.det(hh))*np.linalg.inv(hh)
        pack=lambda g:np.stack([g[...,0,0],g[...,0,1],g[...,1,1]],-1)
        H.append(pack(hh));metrics.append(pack(o.actual));dens.append(o.eta)
        conformal.append(float(direction(pack(o.actual),pack(flat))[0].max()));lower.append(o.chart.determinant_margin(4))
    def maxpair(G):
        return max(float(direction(v,w)[0].max()) for i,v in enumerate(G) for w in G[:i])
    return dict(work=list(order),inverse=list(side),period_pair=maxpair(H),anchored_actual_pair=maxpair(metrics),
                density_range=float(np.ptp(np.asarray(dens),axis=0).max()),P=[x.tolist() for x in H],
                maximum_conformality_error=max(conformal),lowest_Jacobian=min(d['interpolation_lower'] for d in lower))

def main():
    out=Path('world');out.mkdir(exist_ok=True)
    d=json.loads((Path('previous')/'all-physical-support-and-material-maps.json').read_text());m=Model(d);C=m.base.copy()
    rep=dict(p=m.p.tolist(),R=m.R,pitches=m.dv,target=m.target,old_rows=d['rows'],scale=float(m.endpoint_scale),steps=m.steps.tolist(),history=[],weights=m.labels)
    def save():(out/'both-orthogonal-branches-and-the-full-time-metric.json').write_text(json.dumps(rep,indent=1))
    base=m.geometry(C,25,61,67);peak,cm=m.prices(C,37,61,67,.37)
    print('restored signed feasible moving support',m.endpoint_scale,m.marc(C),peak,cm,base,flush=True);rep.update(initial=base,initial_pair=peak,initial_common=cm)
    if max(base['max_focal'],.98)>.9999 or base['ball']< -2e-7:raise ValueError('initial support geometry failed')
    for it in range(7):
        work,workcommon,val,J=m.prices(C,15,39,43,.17,True);mark=m.marc(C);M=np.zeros((2,C.size));h=.00015
        for kt in (0,3):
            for k in range(18):
                off=np.zeros_like(C);off[kt,k]=h;M[:,18*kt+k]=(m.marc(C+off)-m.marc(C-off))/(2*h)
        accepted=None
        for trust in (.25,.11,.045):
            B=np.r_[np.c_[J,-np.ones(len(J))],np.c_[-M,np.zeros(2)]]
            h1=np.r_[-val,mark-.310]
            sol=linprog(np.r_[np.zeros(C.size),1.],A_ub=B,b_ub=h1,bounds=[(-trust,trust)]*C.size+[(0.,5.)],method='highs')
            if not sol.success:continue
            for factor in (1.,.5,.25,.125,.0625):
                cc=C+factor*sol.x[:-1].reshape(C.shape)
                try:
                    if m.marc(cc).min()<.3085:continue
                    if not all(m.admissible(m.coeff(t,cc)) for t in np.linspace(0,1,73)):continue
                    quick,_=m.prices(cc,17,43,47,.21)
                    if quick>peak+.001:continue
                    end,com=m.prices(cc,37,61,67,.37)
                    if end>peak-2e-5 or com>cm+.001:continue
                    ge=m.geometry(cc,25,61,67)
                    if ge['max_focal']>.985 or ge['ball']< -1e-7 or ge['D0']>m.Dguard:continue
                    if accepted is None or end<accepted[0]:accepted=end,com,cc,ge,factor
                except ValueError:continue
            if accepted is not None:break
        if accepted is None:print('true whole support trust stopped',it,peak,cm,mark,flush=True);break
        peak,cm,C,ge,factor=accepted
        rep['history'].append(dict(step=it,pair=peak,common=cm,geometry=ge,guard=m.marc(C).tolist(),factor=factor))
        rep['coeff']=C.tolist();save();print('accepted whole support and signed motion',it,peak,cm,ge,m.marc(C),flush=True)
    rep['coeff']=C.tolist();rep['final']=m.geometry(C,49,99,103,True)
    rep['pair73'],rep['common73']=m.prices(C,73,89,91,.37)
    rep['end_guard']=m.marc(C).tolist();save()
    rep['free_registration_harmonic']=[]
    for order in [(43,51),(69,79)]:
        a=harmonic_prices(m,C,order,np.linspace(0,1,7),(29,33))
        rep['free_registration_harmonic'].append(a);save()
        print('whole physical periods and anchored inverse density',order,a,flush=True)
    print('independent nonround 73 phase pair/common and 49 geometry',rep['pair73'],rep['common73'],rep['final']['max_focal'],rep['final']['ball'],rep['final']['marked'],rep['final']['Dchange'],flush=True)
if __name__=='__main__':main()

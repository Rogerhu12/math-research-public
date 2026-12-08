"""Use fixed physical support points of both optimizing orientations, with a second geometry and length mesh at every accepted step."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import minimize
import constant_radius as old
import free_spine as core
from sections import signed_witness

T=2*np.pi
PHI=np.r_[0.,np.linspace(.68,T-.68,21)]
class Model:
    def __init__(self):
        self.labels=None;self.cache={}
        n=192;r=core.evaluate(old.P,n,19,1,True)
        X,Y=self.marks(old.P,r[1])
        self.labels=[signed_witness(X,Y,i) for i in (1,-1)]
    def marks(self,p,f):
        # Uniform native longitudes and the actual registered contact or untouched remote wall.
        n=f['C'].shape[1];jj=(np.arange(48)*n//48).astype(int)
        def endpoint(i):
            spine=f['Gamma'][i,jj];n=-f['N'][i,jj];b=-f['returnB'][i,jj]
            return (spine[:,None]+p[9]*(np.cos(PHI)[None,:,None]*n[:,None]+np.sin(PHI)[None,:,None]*b[:,None])).reshape(-1,3)
        return endpoint(-1),endpoint(0)
    def ratio(self,X,Y,D):
        out=[]
        for w in self.labels:
            ids=np.array(w['labels']);weights=np.array(w['weights']);weights/=weights.sum()
            x=X[ids];y=Y[ids];x=x-weights@x;y=y-weights@y
            u,s,v=np.linalg.svd(x.T@(weights[:,None]*y));d=w['sign']*np.sign(np.linalg.det(u@v))
            val=np.sum(weights*((x*x+y*y).sum(-1)))-2*(s[0]+s[1]+d*s[2]);out.append(float(np.sqrt(max(0.,val)))/D)
        return min(out)
    def at(self,p,n,nt):
        key=(n,nt,p.tobytes())
        if key in self.cache:return self.cache[key]
        raw=core.evaluate(p,n,nt,1,True)
        if raw is None:return None
        z,f=raw;D=z['D'][-1];R=p[9];X,Y=self.marks(p,f);m=self.ratio(X,Y,D);delta=(z['D'][0]-D)/(2*D)
        g=np.r_[R/D,(np.array(z['reach_gamma'])-R)/D,np.array(z['hard_focal_radius'])/D]
        a=np.log(z['raw_centerline_lengths']);a-=a.mean()
        out=dict(a=a,g=g,macro=m,shape=delta,D=D)
        self.cache[key]=out;return out
def summary(o):
    return dict(area_log_range=float(np.ptp(o['a'])),area_rms=float(np.sqrt(np.mean(o['a']**2))),geometry=float(o['g'].min()),macro=o['macro'],D=o['D'],change=o['shape'])
def solve(mod,p,n,nt,fine,nf,count,out,report):
    for turn in range(count):
        x=mod.at(p,n,nt);xf=mod.at(p,fine,nf);before=summary(xf);a=x['a']
        allg=lambda z:np.r_[z['g']-.10004,z['macro']-.304,z['shape']-.042]
        h=allg(x);hf=allg(xf);J=[];G=[];jall=[];eps=.0006
        for j in range(len(p)):
            d=np.zeros_like(p);d[j]=eps*old.STEP[j]
            lo,hi=mod.at(p-d,n,nt),mod.at(p+d,n,nt)
            if lo is None or hi is None:raise RuntimeError('new hard finite Jacobian left the open generator')
            J.append((hi['a']-lo['a'])/(2*eps));G.append((allg(hi)-allg(lo))/(2*eps))
        A=np.array(J).T;B=np.array(G).T;w=.16
        def loss(y):return .5*np.mean(y['a']**2)+w*np.sum(np.minimum(0,y['g']-.1008)**2)
        best=None;oldval=loss(xf);baseline=min(.100035,before['geometry']-.000001)
        for size in (.65,.28,.12,.05):
            bound=list(zip(np.maximum(-size,(core.lower-p)/old.STEP),np.minimum(size,(core.upper-p)/old.STEP)))
            def fun(y):
                v=a+A@y;geom=x['g']+B[:len(x['g'])]@y
                return .5*np.mean(v*v)+w*np.sum(np.minimum(0,geom-.1008)**2)+1e-6*np.dot(y,y)
            def jac(y):
                v=a+A@y;geom=x['g']+B[:len(x['g'])]@y
                return A.T@v/len(a)+2*w*B[:len(x['g'])].T@np.minimum(0,geom-.1008)+2e-6*y
            sol=minimize(fun,np.zeros(len(p)),jac=jac,method='SLSQP',bounds=bound,constraints=[dict(type='ineq',fun=lambda y:h+B@y,jac=lambda y:B)],options=dict(ftol=2e-14,maxiter=150))
            for fac in (1.,.5,.25,.125,.0625,.03125,.015625):
                pp=p+fac*sol.x*old.STEP
                test=mod.at(pp,n,nt)
                if test is None or test['g'].min()<baseline-.000014 or test['macro']<.3039:continue
                st=mod.at(pp,fine,nf)
                if st is None or st['g'].min()<baseline or st['macro']<.3039 or st['shape']<.0419:continue
                val=loss(st)
                if val<oldval*(1.-2e-7) and (best is None or val<best[0]):best=(val,pp,st,fac)
            if best is not None:break
        rec=dict(step=turn,work=[n,nt],independent=[fine,nf],before=before);report['history'].append(rec)
        if best is None:
            print('physical held stop',turn,before,flush=True);break
        _,p,st,fac=best;rec.update(after=summary(st),factor=fac);report['selected']=p.tolist()
        (out/'fixed-radius-and-common-hard-shape.json').write_text(json.dumps(report,indent=1))
        print('two-signed fixed hard clearance and length',turn,before,rec['after'],fac,flush=True)
    return p
def main():
    out=Path('world');out.mkdir(exist_ok=True);m=Model();p=old.P.copy()
    rep=dict(history=[],weights=m.labels,selected=p.tolist())
    p=solve(m,p,96,11,192,21,32,out,rep)
    p=solve(m,p,192,17,240,29,15,out,rep)
    old.held(p,out,rep)
    (out/'fixed-radius-and-common-hard-shape.json').write_text(json.dumps(rep,indent=1))
if __name__=='__main__':main()

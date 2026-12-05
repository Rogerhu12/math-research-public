"""Frozen-reference boundary energies from real material potentials and complementary streams."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from c9e73f4a_shape_integrals import gauss
from c9e73f4a_transport_parent import reopen
from c9e73f4a_transport_solve import STATE,fg

class ConformalLength:
    def __init__(self,ch,c,n=18):
        self.knots=np.unique(np.r_[0.,1.,ch.R.t,ch.flat,.91,ch.hard,ch.transition])
        l,r=self.knots[:-1],self.knots[1:];w=(r-l)/2;x,wt=np.polynomial.legendre.leggauss(n)
        z=(r+l)[:,None]/2+w[:,None]*x;R,_,A,*_=ch.reference(z.ravel(),ch.fixed_radius,c,False)
        f=(A/R).reshape(z.shape);p=np.polynomial.legendre.legfit(x,f.T,n-1)
        self.integ=np.polynomial.legendre.legint(p,lbnd=-1)*w;self.prefix=np.r_[0,np.cumsum(w*(f@wt))]
    def __call__(self,z):
        i=np.clip(np.searchsorted(self.knots,z,side='right')-1,0,len(self.knots)-2)
        x=2*(z-self.knots[i])/(self.knots[i+1]-self.knots[i])-1
        return self.prefix[i]+np.polynomial.legendre.legval(x,self.integ[:,i],tensor=False)

def modes(span,k,odd,s,theta):
    ds=[];da=[];labels=[];target=np.zeros((2*len(k),2*len(k)))
    for m in k:
        angle=m*theta+odd*(-np.pi/2);co=np.cos(angle);dc=-m*np.sin(angle)
        i=len(ds)
        if m==0:
            ds.append(-np.ones_like(s)/span);da.append(np.zeros_like(s))
            labels.append((0,'waist'));target[i,i]=np.pi/(2*span);continue
        top=np.sinh(m*span)
        for location,sign,q in [('waist',-1,span-s),('rim',1,s)]:
            ds.append(sign*m*np.cosh(m*q)*co/top);da.append(np.sinh(m*q)*dc/top)
            labels.append((int(m),location))
        z=np.pi/4*m;d=z/np.tanh(m*span);f=-z/top;target[i:i+2,i:i+2]=[[d,f],[f,d]]
    return np.stack(ds,axis=1),np.stack(da,axis=1),labels,target[:len(ds),:len(ds)]

def form_bank(g,ch,c,norder):
    edges=np.unique(np.r_[0.,1.,g.base.ends,g.conformal_breaks,g.sp.t,ch.V.t,ch.guide.guide.guide.t,
        np.arange(g.j+1)/g.j,1-g.endcap.width/g.l,1-g.endcap.width/(4*g.l),1-g.rho/(8*g.l),
        getattr(getattr(ch,'transport',None),'stations',np.empty(0)),ch.edge,4*ch.edge,.0035,.045,.09,.17,.18,1-.0035,1-.045,1-.18])
    t,wt=gauss(edges,norder);u,wu=gauss(np.linspace(0,np.pi/2,13),norder)
    v2s=ConformalLength(ch,c);src=[]
    for i in range(0,len(t),3):
        ti=t[i:i+3];b=fg.Bank(g,ch,ti,u);v,vt,vu,ang,at,au=b.fields(c)
        R,_,A,*_=ch.reference(v,ch.fixed_radius,c,False)
        e,f,h=b.I;den=np.sqrt(e*h-f*f)
        if np.any(den<=0):raise ArithmeticError('nonpositive area')
        weight=(wt[i:i+3,None]*wu).ravel()
        src.append(np.stack([np.repeat(ti,len(u)),np.tile(u,len(ti)),v2s(v),ang,vt*A/R,vu*A/R,at,au,
                             weight*h/den,-weight*f/den,weight*e/den]))
    return np.concatenate(src,axis=1),v2s.prefix[-1]

def apply_form(g,ch,c,norder,ndata):
    src,span=form_bank(g,ch,c,norder);results={};fields=[]
    for first,odd in [(0,0),(0,1),(1,0),(1,1)]:
        k=2*np.arange(ndata)+first+(2 if odd and first==0 else 0)
        blocks=[]
        for start in range(0,src.shape[1],4000):
            t,u,s,ang,st,su,at,au,E,F,G=src[:,start:start+4000]
            hs,ht,labels,target=modes(span,k,odd,s,ang)
            areas=[]
            for h1,h2 in ((hs,ht),(-ht,hs)):
                a=h1*st[:,None]+h2*at[:,None];b=h1*su[:,None]+h2*au[:,None]
                areas.append(a.T@(E[:,None]*a+F[:,None]*b)+b.T@(F[:,None]*a+G[:,None]*b))
            blocks.append(areas)
        U,Q=np.sum(blocks,axis=0);upper,V=eigh(U,target);dual,W=eigh(Q,target);choose=upper[0]<dual[0]
        low,vec=(upper[0],V[:,0]) if choose else (dual[0],W[:,0]);ix=np.argsort(abs(vec))[-4:][::-1]
        gap=max(eigh(U-target@np.linalg.solve(Q,target),target,eigvals_only=True))
        results[str((first,odd))]=dict(ratio_min=[1/dual[-1],upper[0]],ratio_max=[1/dual[0],upper[-1]],
            max_duality_gap=gap,necessary=(1-low**2)/(1+low**2),active_primal=bool(choose),
            dominant=[(labels[j],vec[j]) for j in ix])
        for j in range(min(3,len(vec))):
            fields.extend([(first,odd,0,k,V[:,j],upper[j]),(first,odd,1,k,W[:,j],dual[j])])
    return dict(gauss_order=norder,boundary_modes=ndata,sites=src.shape[1],span=span,matrices=results),src,fields

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--order',type=int,default=5);p.add_argument('--modes',type=int,default=5);a=p.parse_args()
    base=Path('..');g,ch,c,*_=reopen(base/'step3.json',base/'shape4.json',base/'collar-output/collar.json',Path('refined-final.json'),STATE,Path('mixed-guide.json'),base/'guide.json')
    out,_,_=apply_form(g,ch,c,a.order,a.modes);print(json.dumps(out),flush=True)

"""The explicit circular conditional area coordinate and genuine area-preserving material maps on free moving axes."""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.sparse import csr_matrix,eye,vstack,diags
import osqp
import axis
import support as S
from signed import direction,weightval
from sections import signed_witness
T=2*np.pi
def grid(n,m,off):
    q,v=np.broadcast_arrays(*S.grid(n,m,off));return np.stack([q,v],-1)
def hats(t):return np.maximum(0.,1-4*abs(t-np.arange(5)/4))
class AreaChart:
    def __init__(self,b):
        self.b=b;self.R=b.R;self.cf=b.coeff;self.it=b.coeff.antiderivative();self.TL=(self.it(T)-self.it(0))[0];self.l=self.TL/T
    def apply(self,mat,z):
        U,V=np.moveaxis(mat,-1,0);JU=np.stack([np.ones_like(U),np.zeros_like(U)],-1);JV=JU[...,::-1].copy()
        U=U+z[0];V=V+z[1]
        for j in range(4):
            a,b,c,d=z[2+4*j:6+4*j];w=V if j%2==0 else U
            f=a*np.sin(w)+b*np.cos(w)+c*np.sin(2*w)+d*np.cos(2*w)
            df=a*np.cos(w)-b*np.sin(w)+2*c*np.cos(2*w)-2*d*np.sin(2*w)
            if j%2==0:U=U+f;JU=JU+df[...,None]*JV
            else:V=V+f;JV=JV+df[...,None]*JU
        U=U%T;u=U.copy()
        for _ in range(5):
            u-=(self.it(u)[...,0]-self.it(0)[0]-self.l*U)/self.cf(u)[...,0]
        L,k1,k2,om=np.moveaxis(self.cf(u),-1,0);Lp,k1p,k2p,_=np.moveaxis(self.cf(u,nu=1),-1,0);R=self.R
        a=R*k1/L;b=R*k2/L;ap=R*k1p/L-a*Lp/L;bp=R*k2p/L-b*Lp/L
        th=V.copy()
        for _ in range(8):
            ct,st=np.cos(th),np.sin(th);th-=(th-a*st+b*ct-V)/(1-a*ct-b*st)
        ct,st=np.cos(th),np.sin(th);D=1-a*ct-b*st
        if D.min()<=0:raise ValueError('conditional area coordinate lost orientation')
        ut=self.l/L;tu=(ap*st-bp*ct)/D;tv=1/D
        q=L*D;E=ut*ut*(q*q+R*R*(om+tu)**2);F=ut*R*R*(om+tu)*tv;G=R*R*tv*tv
        H=E[...,None,None]*JU[...,None]*JU[...,None,:]+F[...,None,None]*(JU[...,None]*JV[...,None,:]+JV[...,None]*JU[...,None,:])+G[...,None,None]*JV[...,None]*JV[...,None,:]
        C=self.b.raw.C(u);Cu=self.b.raw.Cu(u);tt=Cu/np.linalg.norm(Cu,axis=-1)[...,None]
        vv=np.stack([-self.b.raw.omega*C[...,1],self.b.raw.omega*C[...,0],np.zeros_like(u)+self.b.v],-1)
        nn=np.cross(vv,Cu);nn/=np.linalg.norm(nn,axis=-1)[...,None];bb=np.cross(tt,nn);radial=ct[...,None]*nn+st[...,None]*bb
        X=C+R*radial
        er=-st[...,None]*nn+ct[...,None]*bb
        Xu=ut[...,None]*(q[...,None]*tt+R*(om+tu)[...,None]*er);Xv=R*tv[...,None]*er
        raw=JU[...,None]*Xu[...,None,:]+JV[...,None]*Xv[...,None,:]
        return H[..., [0,0,1],[0,1,1]],X,raw,radial
    def geometry(self,n=192,off=.21):
        u=(np.arange(n)+off)*T/n;X=self.b.raw.C(u);q=self.b.raw.Cu(u);tt=q/np.linalg.norm(q,axis=1)[:,None];qq=self.b.raw.Cu(u,nu=1)
        curvature=np.linalg.norm(np.cross(q,qq),axis=1)/np.linalg.norm(q,axis=1)**3
        i,j=np.where(~np.eye(n,dtype=bool));d=X[i]-X[j];dist=(d*d).sum(1);normal=np.linalg.norm(np.cross(d,tt[i]),axis=1);ratio=dist/(2*np.maximum(normal,1e-14))
        return np.r_[1/curvature,ratio],np.sqrt(dist.max())+2*self.R
scales=np.r_[np.full(12,.014),np.full(2,.10),np.full(16,.065)]
class Model:
    def __init__(self,old):
        self.p=np.array(old['p']);self.R=old['R'];self.v=old['previous_pitch'];self.axes={}
    def stage(self,t,control,mat,n=129):
        if t not in self.axes:self.axes[t]=axis.Axis(self.p,self.R,(1-t)*self.v[0]+t*self.v[1])
        src=self.axes[t];v=control*scales;b=src.build(v[:12]);ch=AreaChart(b);g,x,w,N=ch.apply(mat,v[12:]);rr,D=ch.geometry(n)
        return dict(g=g,x=x,w=w,N=N,a=rr,D=D,t=t,c=control,ch=ch,err=float(np.max(abs((w@w.swapaxes(-1,-2))[...,[0,0,1],[0,1,1]]-g))),area_error=float(np.max(abs(np.linalg.norm(np.cross(w[...,0,:],w[...,1,:]),axis=-1)-ch.l*self.R))))
def pairs(st):
    return max(float(direction(b['g'],a['g'])[0].max()) for i,b in enumerate(st) for a in st[:i])
def report(st,R):
    D0=st[0]['D'];ra=min(a['a'].min() for a in st)
    X,Y=[a['x'].reshape(-1,3) for a in (st[0],st[-1])]
    return dict(log=pairs(st),mean=max(float(direction(o['g'],np.mean([s['g'] for s in st],axis=0))[0].max()) for o in st),max_determinant_error=max(o['area_error'] for o in st),independent_gram=max(o['err'] for o in st),min_axis_federer=ra,min_reach_fraction=min(R,ra-R)/D0,D0=D0,D1=st[-1]['D'],image_change=abs(D0-st[-1]['D'])/2,marked=[signed_witness(X,Y,k)['lower']/D0 for k in (1,-1)])
def evaluate(m,c,ts,mat,n):
    return [m.stage(t,hats(t)@c,mat,n) for t in ts]
def change(st,i,v):return (hats(st[i]['t'])[:,None]*v[None,:]).ravel()
def build_step(m,st,c,mat,nmax,lim,trust=.4):
    size=c.size;branches=[signed_witness(st[0]['x'].reshape(-1,3),st[-1]['x'].reshape(-1,3),k) for k in (-1,1)]
    ag=[];der=[];diam=[];xder=[];gg=[];Geo=[]
    for o in st:
        t=o['t'];v=o['c'];src=m.axes[t]
        idx=np.argsort(o['a'])[:30];df=[];dc=[];dx=[];da=[];eps=1e-4
        for k,d in enumerate(np.eye(30)):
            if k<12:
                p=m.stage(t,v+eps*d,mat,nmax);n=m.stage(t,v-eps*d,mat,nmax)
                gp,xp,gn,xn=p['g'],p['x'],n['g'],n['x']
                dc.append((p['D']-n['D'])/(2*eps));da.append((p['a'][idx]-n['a'][idx])/(2*eps))
            else:
                gp,xp,_,_=o['ch'].apply(mat,(scales*(v+eps*d))[12:]);gn,xn,_,_=o['ch'].apply(mat,(scales*(v-eps*d))[12:])
                dc.append(0);da.append(np.zeros(len(idx)))
            df.append((gp-gn)/(2*eps));dx.append((xp-xn).reshape(-1,3)/(2*eps))
        der.append(np.stack(df,-1));diam.append(np.array(dc));xder.append(np.stack(dx,-1));Geo.append((o['a'][idx],np.stack(da,-1)))
    rows=[];ubs=[]
    def add(q,b,s=0):rows.append(np.r_[q,s]);ubs.append(b)
    d0=change(st,0,diam[0]);d1=change(st,len(st)-1,diam[-1]);add(d0,lim-st[0]['D'])
    sr=np.sign(st[-1]['D']-st[0]['D']);add(-sr*(d1-d0),sr*(st[-1]['D']-st[0]['D'])-.18)
    for k,z in enumerate(st):
        for ar,gr in zip(*Geo[k]):add(.1*d0-change(st,k,gr),ar-m.R-.1*st[0]['D']-.0004)
        for j,other in enumerate(st[:k]):
            l,wa,wb=direction(z['g'],other['g'])
            for ind in np.argsort(l.ravel())[-20:]:
                ix=np.unravel_index(ind,l.shape)
                add(change(st,k,wa[ix]@der[k][ix])+change(st,j,wb[ix]@der[j][ix]),-l[ix],-1)
    x,y=[o['x'].reshape(-1,3) for o in (st[0],st[-1])]
    for b in branches:
        val=weightval(x,y,b);dd=0
        for i in (0,len(st)-1):
            col=[];h=1e-4
            for z in np.moveaxis(xder[i],-1,0):
                a=(weightval(x+h*z,y,b)-weightval(x-h*z,y,b)) if i==0 else (weightval(x,y+h*z,b)-weightval(x,y-h*z,b))
                col.append(a/(2*h))
            dd+=change(st,i,np.array(col))
        add(.307*d0-dd,val-.307*st[0]['D'])
    A=vstack([csr_matrix(rows),eye(size+1)],format='csc');lo=np.r_[np.full(len(ubs),-np.inf),np.full(size,-trust),0];hi=np.r_[ubs,np.full(size,trust),np.inf]
    Q=osqp.OSQP();Q.setup(P=diags(np.r_[np.full(size,.007),1e-9],format='csc'),q=np.r_[np.zeros(size),1],A=A,l=lo,u=hi,verbose=False,max_iter=25000,eps_abs=2e-6,eps_rel=2e-6,polishing=True)
    res=Q.solve()
    if res.x is None or not res.info.status.lower().startswith('solved'):return None,dict(status=res.info.status)
    return res.x[:-1].reshape(c.shape),dict(rows=len(ubs),epigraph=res.x[-1],status=res.info.status)
def main():
    out=Path('world');out.mkdir(exist_ok=True)
    data=json.loads((Path('previous')/'released-spatial-axes-and-both-true-periods.json').read_text());m=Model(data)
    c=np.zeros((5,len(scales)));work=grid(29,33,.17);fine=grid(57,67,.37);ts=np.linspace(0,1,9);ht=np.linspace(0,1,33)
    st=evaluate(m,c,ts,work,129);first=report(st,m.R);print('exact raw uniform area chart',first,flush=True)
    if min(first['marked'])<.312:
        best=None
        for q in (-.2,.2,-.4,.4,-.65,.65,-.9,.9):
            for j in (12,13):
                cc=c.copy();cc[:,j]=np.linspace(0,q/scales[j],5)
                e=m.stage(1.,cc[-1],work,129);test=report([st[0],e],m.R)
                if min(test['marked'])<.316:continue
                key=(abs(q),test['log'])
                if best is None or key<best[0]:best=(key,cc)
        if best is not None:c=best[1]
    st=evaluate(m,c,ts,work,129);sf=evaluate(m,c,ht,fine,257);paid=report(sf,m.R);lim=paid['D0']*1.008
    print('all-time equal area with both accepted signs',paid,flush=True)
    rep=dict(radius=m.R,p=m.p.tolist(),pitch=m.v,initial=first,paid=paid,coeff=c.tolist(),accepted=[]);save=lambda:(out/'exact-area-hamiltonian-and-physical-torus.json').write_text(json.dumps(rep,indent=1))
    save()
    if min(paid['marked'])<.301:print('new coordinates did not produce alleged marked window',flush=True)
    for it in range(8):
        step,d=build_step(m,st,c,work,129,lim);print('whole physical and Hamiltonian step',it,d,flush=True)
        if step is None:break
        found=False
        for f in (1.,.5,.25,.125,.0625,.03125):
            cc=c+f*step;nst=evaluate(m,cc,ts,work,129);quick=report(nst,m.R)
            if quick['log']>=pairs(st) or min(quick['marked'])<.302 or quick['min_reach_fraction']<.1001:continue
            ss=evaluate(m,cc,ht,fine,257);check=report(ss,m.R)
            if check['log']>=paid['log']-1e-6 or min(check['marked'])<.302 or check['min_reach_fraction']<.1001 or check['image_change']<.089 or check['D0']>lim:continue
            found=True;c,st,paid=cc,nst,check;rep['accepted'].append(dict(model=d,scale=f,held=check));rep['coeff']=c.tolist();save();print('accepted equal area physical and Hamiltonian response',f,check,flush=True);break
        if not found:break
    ss=evaluate(m,c,np.linspace(0,1,65),grid(73,83,.23),389);last=report(ss,m.R);rep['last']=last;save()
    print('independent 65 actual equal area torus fields',last,flush=True)
    for j in (0,32,64):
        r=ss[j];np.savez_compressed(out/f'whole-volume-preserving-circle-{j}.npz',x=r['x'],derivatives=r['w'],normal=r['N'],actual_metric=r['g'],control=r['c'])
if __name__=='__main__':main()

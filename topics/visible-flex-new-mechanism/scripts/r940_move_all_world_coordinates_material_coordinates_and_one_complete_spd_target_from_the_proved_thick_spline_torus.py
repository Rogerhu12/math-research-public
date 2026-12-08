"""Physical, material and common-tensor updates from the globally certified spline torus."""
from pathlib import Path
import json
import numpy as np
import osqp
from scipy.sparse import csr_matrix,csc_matrix,eye,diags,kron,hstack,vstack,block_diag,triu
import geometry as E
from sections import signed_witness

def ext(t,a,h=None):
    return np.r_[(E.hats(t)[:,None]*a.reshape(1,-1)).ravel(),np.zeros(3*E.NCTRL) if h is None else h]

class Batch:
    def __init__(self,w,C,h,ts,g,rg,need=False):
        self.t=ts;self.w=w;self.mat=g;self.geo=rg;self.common=E.Common(w,g,h)
        L=np.linalg.inv(np.linalg.cholesky(self.common.G));self.st=[];self.raw=[];self.gg=[];self.dv=[];self.spect=[];self.rows=[];ds=[]
        for t in ts:
            c=E.hats(t)@C;m=E.Registered(w,t,c,g);p=E.Raw(w,t,c[:E.NW]);stat=p.geometry(rg,.2658,need)
            if need:
                stat,j=stat;self.rows.append(j)
            e,v=np.linalg.eigh(L@m.G@L.swapaxes(1,2));d=L.swapaxes(1,2)@v
            self.st.append(m);self.raw.append(p);self.gg.append(m.G);self.spect.append(np.log(e));self.dv.append(d);ds.append(stat)
        self.spect=np.array(self.spect);self.gg=np.array(self.gg);self.ds=ds
        self.wit=[signed_witness(self.st[0].Y,self.st[-1].Y,k) for k in [1,-1]]
        lmin=self.spect.min();lmax=self.spect.max();D=ds[0]['D']
        self.info=dict(log=float(np.max(np.abs(self.spect))),relative=float(max(np.expm1(lmax),-np.expm1(lmin))),
                       rms=float(np.sqrt(np.mean(self.spect**2))),range=[float(lmin),float(lmax)],D0=D,D1=ds[-1]['D'],
                       focal=max(q['focal'] for q in ds),ball=min(q['ball'] for q in ds),
                       distinct=min(q['distinct'] for q in ds),macro=[q['lower']/D for q in self.wit],
                       chart_delta=E.chart_bound(C),target_uniform_min=E.target_bound(h),areas=[min(q['area_error'] for q in ds),max(q['area_error'] for q in ds)])
    def row(self,i,p,k):
        d=self.dv[i][p,:,k];m=self.st[i];a=m.metric_row(p,d)/(d@m.G[p]@d)
        h=-self.common.row(p,d)/(d@self.common.G[p]@d)
        return ext(self.t[i],a,h)
    def fixed(self,trust):
        rows=[];y=[]
        def add(t,a,k):rows.append(ext(t,np.r_[a,np.zeros(E.NR)]));y.append(k)
        add(0.,self.rows[0][0],2.658-self.info['D0'])
        add(1.,-self.rows[-1][0],self.info['D1']-2.755)
        for t,(d,fc,bc) in zip(self.t,self.rows):
            for k,g in fc:add(t,.2658*g,.995-.2658*k)
            for value,g,dr in bc:add(t,-g,value-.003)
        for w in self.wit:
            ids=np.array(w['labels']);wt=np.array(w['weights']);wt/=wt.sum();T=np.array(w['T']);a=np.array(w['translation'])
            v=wt[:,None]*(self.st[0].Y[ids]@T+a-self.st[-1].Y[ids])/w['lower']
            u=ext(0.,self.st[0].positions(ids,v@T.T))+ext(1.,self.st[-1].positions(ids,-v))
            u-=.302*ext(0.,np.r_[self.rows[0][0],np.zeros(E.NR)])
            rows.append(-u);y.append(w['lower']-.302*self.info['D0'])
        return rows,y

def regular():
    a=np.eye(E.NU);b=np.eye(E.NV)
    l=kron(2*a-np.roll(a,1,0)-np.roll(a,-1,0),b)+kron(a,2*b-np.roll(b,1,0)-np.roll(b,-1,0))
    l=l.T@l
    space=block_diag([.07*eye(E.NW)+.03*kron(l,eye(3)),.14*eye(E.NR)+.08*kron(l,eye(2))],format='csr')
    tt=diags([-np.ones(E.NK-1),np.ones(E.NK-1)],[0,1],shape=(E.NK-1,E.NK))
    return triu(block_diag([kron(eye(E.NK),space)+.03*kron(tt.T@tt,eye(E.K)),.018*eye(3*E.NCTRL)+.012*kron(l,eye(3)),csr_matrix((1,1))]),format='csc')

def proposal(B,H,C,h,trust):
    rows,b=B.fixed(trust);ep=[0.]*len(rows);peak=[];q=np.zeros(E.NTOTAL)
    def cut(X,i,p,k):
        val=X.spect[i,p,k];sg=1 if val>=0 else -1;z=X.row(i,p,k)
        rows.append(sg*z);b.append(-abs(val));ep.append(-1.)
    for p in range(len(B.mat.y)):
        for k in (0,1):
            i=int(np.argmax(abs(B.spect[:,p,k])));cut(B,i,p,k)
    for i in range(len(B.t)):
        z=abs(B.spect[i]).max(1)
        for p in np.argsort(z)[-14:]:
            cut(B,i,p,int(np.argmax(abs(B.spect[i,p]))))
        # Both spectral directions of each measured tensor contribute to the actual smooth log-squared work.
        for p in range(i%3,len(B.mat.y),3):
            for k in (0,1):q+=3*B.spect[i,p,k]*B.row(i,p,k)/(len(B.mat.y)*len(B.t))
    order=np.unravel_index(np.argsort(np.abs(H.spect).ravel())[-62:],H.spect.shape)
    for i,p,k in zip(*order):cut(H,int(i),int(p),int(k))
    n=E.NTOTAL
    A=vstack([hstack([csr_matrix(rows),csr_matrix(np.array(ep)[:,None])]),eye(n+1)],format='csc')
    lim=np.r_[np.tile(np.r_[np.full(E.NW,trust),np.full(E.NR,.40*trust)],E.NK),np.full(3*E.NCTRL,2.8*trust)]
    lower=-lim;upper=lim
    lower[E.NW:E.K]=0;upper[E.NW:E.K]=0
    qp=osqp.OSQP();qp.setup(P=regular(),q=np.r_[1.4*q,1.],A=A,l=np.r_[np.full(len(rows),-np.inf),lower,0.],u=np.r_[b,upper,3.],
                            eps_abs=1.5e-5,eps_rel=1.5e-5,max_iter=18000,polishing=False,adaptive_rho=True,verbose=False)
    qp.warm_start(x=np.r_[np.zeros(n),H.info['log']]);o=qp.solve()
    rec=dict(status=o.info.status,iterations=int(o.info.iter),rows=len(rows))
    if o.x is None or o.info.status_val not in (1,2,7) or not np.isfinite(o.x).all():return None,None,rec
    rec['target_epigraph']=float(o.x[-1]);return o.x[:E.NK*E.K].reshape(E.NK,E.K),o.x[E.NK*E.K:-1],rec

def test(w,B,C,h):
    i=len(B.t)//2+1;p=23;k=1;t=B.t[i]
    x=np.sin(.17+np.arange(E.K)*.617);a=np.cos(.33+np.arange(len(h))*.417)
    d=B.dv[i][p,:,k];g=B.st[i].G[p];T=B.common
    pred=B.st[i].metric_row(p,d)@x/(d@g@d)-T.row(p,d)@a/(d@T.G[p]@d)
    out=[]
    for eps in (2e-6,5e-7):
        z=[]
        for sig in (-1,1):
            st=E.Registered(w,t,E.hats(t)@C+sig*eps*x,B.mat);tar=E.Common(w,B.mat,h+sig*eps*a)
            z.append(np.log((d@st.G[p]@d)/(d@tar.G[p]@d)))
        fd=(z[1]-z[0])/(2*eps);out.append([float(eps),float(pred),float(fd),float(abs(fd-pred))])
    if min(v[-1] for v in out)>5e-6:raise ArithmeticError('physical, registration and common tensor derivative')
    return out

def main():
    out=Path('world');out.mkdir(exist_ok=True)
    w=E.World(Path('previous'));C=np.zeros((E.NK,E.K));h=np.zeros(3*E.NCTRL)
    ts=np.linspace(0,1,13);ht=np.linspace(0,1,25)
    g=E.grid(21,25,.211);rg=E.grid(57,65,.34);hm=E.grid(29,35,.279);hg=E.grid(77,85,.247)
    B=Batch(w,C,h,ts,g,rg,True);H=Batch(w,C,h,ht,hm,hg)
    fd=test(w,B,C,h);rep=dict(initial=H.info,derivatives=fd,accepted=[],attempts=[],proved_geometry_only_for_zero_control=True)
    dst=out/'full-common-spd-physical-and-material-spline-torus.json';save=lambda:dst.write_text(json.dumps(rep,indent=1))
    save();print('certified initial family with free common tensor',H.info,'three-field derivative',fd,flush=True);trust=.024
    for k in range(8):
        d,e,r=proposal(B,H,C,h,trust);print('free physical material tensor direction',k,r,flush=True)
        if d is None:break
        attempts=[];ok=False
        for a in (1.,.5,.25,.125,.0625,.03125,.015625):
            cc=C+a*d;hh=h+a*e;cb=E.chart_bound(cc);tb=E.target_bound(hh)
            if cb>.6 or tb<.45:attempts.append([a,'uniform chart or SPD',cb,tb]);continue
            Z=Batch(w,cc,hh,ht,hm,hg);v=Z.info
            if v['D0']>2.658 or v['D1']<2.745 or v['focal']>.999 or v['ball']< -1e-8 or min(v['macro'])<.3015:
                attempts.append([a,'held geometry',v['D0'],v['focal'],v['ball'],min(v['macro'])]);continue
            if v['log']>=H.info['log']-1e-5 or v['rms']>H.info['rms']+1e-5:
                attempts.append([a,'held common metric',v['log'],v['rms']]);continue
            C=cc;h=hh;H=Z;B=Batch(w,C,h,ts,g,rg,True);ok=True
            rep['accepted'].append(dict(step=k,factor=a,model=r,held=v));print('accepted complete three-field move',k,a,v,flush=True);break
        rep['attempts'].append(attempts);rep['controls']=C.tolist();rep['common_controls']=h.tolist();save()
        if not ok:
            trust*=.55
            if trust<.003:break
    fm=E.grid(41,49,.361);fg=E.grid(91,103,.193);final=Batch(w,C,h,np.linspace(0,1,65),fm,fg)
    rep['final']=final.info;rep['free_world_coefficient_max']=float(abs(C[:,:E.NW]).max());rep['free_chart_coefficient_max']=float(abs(C[:,E.NW:]).max())
    rep['common_tensor_coefficient_max']=float(abs(h).max());save()
    np.savez_compressed(out/'complete-new-physical-material-and-common-metric-fields.npz',time=final.t,material=fm.y,metric=final.gg,
                        common=final.common.G,controls=C,common_controls=h)
    print('independent 65-time true world and common SPD metrics',final.info,'three coefficient maxima',
          rep['free_world_coefficient_max'],rep['free_chart_coefficient_max'],rep['common_tensor_coefficient_max'],flush=True)
if __name__=='__main__':main()

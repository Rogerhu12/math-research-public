"""World conformal changes with exact harmonic class, normalized area and the common translation of three complex coefficients."""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack
from signed_repair import normal,Family,interp,grid,coeff,RealWorldSamples,wt,shear,pair_peaks
from registered_contacts import PhysicalState,contacts
from density_mob import translation_jets
from mobius import coordinates,image,extrema
from mode_quotient import FREQUENCIES,quotient,physical_load,physical_moments

SCALES=np.linalg.norm(FREQUENCIES,axis=1)

def weight(t,T):
    i=np.clip(np.searchsorted(T,t)-1,0,len(T)-2);a=(t-T[i])/(T[i+1]-T[i])
    h=np.zeros(len(T));h[i:i+2]=[1-a,a];return h

def embed(g,t,T):
    g=np.atleast_2d(g)
    return (g[:,None,:]*weight(t,T)[None,:,None]).reshape(len(g),3*len(T))

class Mapped(PhysicalState):
    def __init__(self,st,b,f):
        self.base=st;self.b=b;self.f=f;self.r=st.r
    def jets(self,z):return self.f*normal.transform(self.base.jets(z),self.b)

class Station:
    def __init__(self,ph,v,z,geoshape,marks,rec):
        self.ph=ph;self.t=ph.t;self.r=ph.r; self.cap=ph.cap
        self.st=PhysicalState.make(ph,v[:-2],ph.r)
        ss=RealWorldSamples(ph,v[:-2],ph.shift+v[-2:],z)
        self.X=ss.scale*(ss.Wraw[:,0]@ss.L.T);self.G=ss.worldG
        self.hodge=ss.herr;self.ell=ss.ell;self.ab=shear(ss)
        self.xi=self.st.jets(grid(*ph.sh).reshape(-1,2))[:,0]
        self.mu=(ss.o.density/ss.o.density.sum()).ravel()
        self.e=np.exp(2j*np.pi*(ss.o.U.reshape(-1,2)@FREQUENCIES.T))
        zz=grid(*geoshape,.313).reshape(-1,2);self.x,self.n,self.cur=self.st.shape(zz)
        self.ext=extrema(self.x,self.n,self.cur)
        # Keep actual off-grid curvature and material pairs from this very parent.
        # The signed curvature transform is exact at each of those feet after the ambient map.
        extra=contacts(self.st,geoshape,self.t in (0.,1.))
        zf=extra['focal_sites'];zp=extra['ball_pairs'];xr,nr,kr=self.st.shape(np.vstack([zf,zp[:,:2]]))
        ex=np.stack([kr.max(1),-kr.min(1)],axis=1)
        if len(zp):
            src=xr[len(zf):];ch=self.st.jets(zp[:,2:])[:,0]-src
            sk=2*np.einsum('pi,pi->p',nr[len(zf):],ch)/np.sum(ch*ch,axis=1)
            ex[len(zf):]=np.maximum(ex[len(zf):],np.stack([sk,-sk],axis=1))
        self.x=np.vstack([self.x,xr]);self.n=np.vstack([self.n,nr]);self.cur=np.vstack([self.cur,kr]);self.ext=np.vstack([self.ext,ex])
        self.ends=None;self.dpair=None;self.closed=None
        if self.t in (0.,1.):
            q=RealWorldSamples(ph,v[:-2],ph.shift+v[-2:],marks)
            self.ends=q.scale*(q.Wraw[:,0]@q.L.T)
            pair=extra['diameter_pairs']
            self.dpair=(self.st.jets(pair[:,:2])[:,0],self.st.jets(pair[:,2:])[:,0])
        self.rec=rec
        # A genuinely unconstrained normal check is needed for the loaded quotient, independent of the Mobius shortcut.
        if self.t in (0.,1.):self.closed=ss

    def state(self,b,gradient=False):
        D,db=coordinates(b,self.xi);rho=self.mu/D**2;rhom=rho.sum();rho/=rhom
        f=1/np.sqrt(rhom);logD=db/D[:,None];df=rho@logD;m=rho@self.e
        Jm=-2*((self.e-m).T*rho)@logD
        dx,dbx=coordinates(b,self.X);logscale=2*(np.log(f)-np.log(dx))
        de=2*(df-dbx/dx[:,None])
        d,nD=coordinates(b,self.x);N=self.n;shift=2*((b@b)*np.sum(N*self.x,axis=1)-N@b)
        dshift=2*(2*np.sum(N*self.x,axis=1)[:,None]*b-N)
        sg=np.array([1.,-1.]);bb=self.r*(d[:,None]*self.ext+shift[:,None]*sg)/f
        kk=self.r*(d[:,None]*self.cur+shift[:,None])/f
        i,j=np.unravel_index(np.argsort(bb.ravel())[-30:],bb.shape)
        gb=self.r*(self.ext[i,j,None]*nD[i]+sg[j,None]*dshift[i])/f-bb[i,j,None]*df
        a,c=np.unravel_index(np.argsort(abs(kk).ravel())[-25:],kk.shape)
        gk=np.sign(kk[a,c,None])*(self.r*(self.cur[a,c,None]*nD[a]+dshift[a])/f-kk[a,c,None]*df)
        diam=np.empty(0);jd=np.empty((0,3));ends=None;je=None
        def moved(x):
            y,J=translation_jets(x,np.zeros((len(x),2,3)),b,f,df)
            return y,J[:,:,:3]
        if self.ends is not None:
            ends,je=moved(self.ends);x,Jx=moved(self.dpair[0]);y,Jy=moved(self.dpair[1])
            dxy=y-x;dist=np.linalg.norm(dxy,axis=1);diam=dist/self.cap
            jd=np.einsum('pi,pij->pj',dxy,Jy-Jx)/(dist[:,None]*self.cap)
        return dict(m=m,jm=Jm,ell=self.ell+logscale,je=de,s=f,b=b,
            geometry=np.r_[bb[i,j],abs(kk[a,c])],JG=np.vstack([gb,gk]),focal=float(abs(kk).max()),ball=float(bb.max()),
            diam=diam,jd=jd,ends=ends,Jend=je,scale=f,raw_scale=np.exp(logscale))

def signed(a,b,rec,scale):
    ans=[];Ja=[];Jb=[]
    for r in rec:
        ids=np.array(r['labels']);w=np.array(r['weights']);w=w/w.sum()
        x=a['ends'][ids];y=b['ends'][ids];u=x-w@x;v=y-w@y
        U,_,V=np.linalg.svd((u.T*w)@v);R=(U*np.array([1.,1.,r['sign']*np.linalg.det(U@V)]))@V
        d=v-u@R;val=np.sqrt(w@np.sum(d*d,axis=1));f=w[:,None]*d/(val*scale)
        Ja.append(-np.einsum('pi,pij->j',f@R.T,a['Jend'][ids]))
        Jb.append(np.einsum('pi,pij->j',f,b['Jend'][ids]));ans.append(val/scale)
    return np.array(ans),np.array(Ja),np.array(Jb)

def price(st,B,T,lam,derivative=False):
    rows=[];rhs=[];clock=np.array([s.t for s in st]);q=[s.state(weight(s.t,T)@B) for s in st];nv=B.size
    # Angular branch tests all three complex coefficients with a single permitted translation.
    def add(M,r,slack=0.):
        M=np.atleast_2d(M);rows.append(np.c_[M,np.broadcast_to(slack,(len(M),))]);rhs.extend(np.atleast_1d(r))
    ell=np.array([s['ell'] for s in q]);ab=np.array([s.ab for s in st])
    peak,ah,al=pair_peaks(ell,ab);R=float(peak.max())
    geometry=max(max(s['geometry']) for s in q)
    witnesses,Ja,Jb=signed(q[0],q[-1],st[0].rec,lam*st[0].cap)
    over=max(geometry-.9986,0.); repair=over>2e-4
    if derivative:
        for j,d in enumerate(q):
            if repair:add(embed(d['JG'],clock[j],T),.9986+over-d['geometry'],-over)
            else:add(embed(d['JG'],clock[j],T),np.maximum(.9986-d['geometry'],0.))
        add(embed(q[0]['jd'],0.,T),np.maximum(lam*.9999-q[0]['diam'],0.))
        h=int(np.argmax(q[-1]['diam']));add(-embed(q[-1]['jd'][h],1.,T),[q[-1]['diam'][h]-1.015*lam])
        add(-embed(Ja,0.,T)-embed(Jb,1.,T),witnesses-.3008)
        use=np.argsort(-peak)[:min(550,len(peak))];sp=np.zeros((len(use),nv))
        for j,t in enumerate(clock):
            ii=np.flatnonzero(ah[use]==j);sp[ii]+=embed(q[j]['je'][use[ii]],t,T)
            ii=np.flatnonzero(al[use]==j);sp[ii]-=embed(q[j]['je'][use[ii]],t,T)
        add(sp,R+(.0006 if repair else 0.)-peak[use],0. if repair else -.27*R)
    pr=[];loads={}
    for i in range(len(q)):
        for j in range(i):
            v,g,h,meta=quotient(q[i]['m'],q[j]['m'],SCALES)
            pr.append((v,i,j,meta['branch'],meta['angle'],meta['modulus_lower']))
            if derivative:
                loads[i,j]=((np.conj(g)@q[i]['jm']).real,(np.conj(h)@q[j]['jm']).real)
    pr.sort(reverse=True);worst=pr[0][0]
    terminal=next(k for k in pr if k[1]==len(q)-1 and k[2]==0)
    if derivative:
        for entry in pr[:min(len(pr),150)]+[terminal]:
            v,i,j=entry[:3];v0=terminal[0] if entry==terminal else worst
            gi,gj=loads[i,j];add(embed(gi,clock[i],T)+embed(gj,clock[j],T),[v0*(1.0015 if repair else 1.)-v],0. if repair else -v0)
    result=dict(pair=R,quotient=worst,critical_pair=pr[0],terminal=terminal,motion=witnesses.tolist(),
            geometry=geometry,diam=float(q[0]['diam'].max()),endD=float(q[-1]['diam'].max()),
            focal=max(s['focal'] for s in q),ball=max(s['ball'] for s in q),
            raw_modes=[[float(a.real),float(a.imag)] for a in q[-1]['m']])
    return result,(np.vstack(rows),np.array(rhs)) if derivative else None,q

def main():
    prev=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    inp=np.load(prev/'joint-intrinsic-mode-and-tensor-physical-controls.npz');T0,C=inp['times'],inp['coefficients']
    lam,cap=float(inp['diameter_scale']),float(inp['reference_cap'])
    base=np.load(prev/'geometry-reserved-canonical-conformal-controls.npz');fam=Family(prev)
    rec=json.loads((prev/'frozen-two-signed-dense-endpoint-measures.json').read_text())
    marks=np.load(prev/'actual-endpoint-labels-for-the-two-rotation-components.npz')['canonical']
    parent=np.load(prev/'independent-physical-modes-metric-and-tube.npz');risk=parent['geometry'][:,:2].max(1)
    hot=[]
    for i in np.argsort(-risk):
        t=float(parent['times'][i])
        if risk[i]<.995:break
        if all(abs(t-v)>.008 for v in hot):hot.append(t)
        if len(hot)>=18:break
    T=np.unique(np.r_[np.linspace(0.,1.,15),T0,hot]);B=np.zeros((len(T),3));ref=None
    def initialize(t,z,sh,sp):
        nonlocal ref
        ph,ref=normal.inputs(fam,interp(t,base['times'],base['coeff']),t,sh,(9,11),z,cap,ref)
        ph.r=cap*lam/10
        return Station(ph,coeff(T0,C,t),z,sp,marks,rec)
    z=grid(39,45,.523).reshape(-1,2);ts=np.unique(np.r_[T,T0,np.arange(1,18,2)/18])
    st=[initialize(t,z,(79,89),(117,129) if t in hot else (85,95)) for t in ts]
    baseprice,_,q=price(st,B,T,lam);v,g,h,meta=quotient(q[0]['m'],q[-1]['m'],SCALES);check=[]
    for s,cot in [(st[0],g),(st[-1],h)]:
        s0=s.closed;ph=s.ph;S=physical_load(s0.o,cot);load=ph.deriv(2*S@s0.o.T,s0.L,s0.dL,s0.T)
        dire=np.random.default_rng(83201).normal(size=len(load));dire/=np.linalg.norm(dire);eps=5.e-6
        def real(d):
            m=physical_moments(ph.linear(s0.h+d*dire)[0])
            return quotient(m,q[-1]['m'],SCALES)[0] if s.t==0 else quotient(q[0]['m'],m,SCALES)[0]
        err=abs((real(eps)-real(-eps))/(2*eps)-load@dire);check.append(float(err))
        if err>2e-5:raise ArithmeticError(('full physical translation-quotient FD',err,meta))
    log=[];tr=.004
    for it in range(12):
        cur,M,_=price(st,B,T,lam,True);A,y=M
        sol=linprog(np.r_[np.zeros(B.size),1.],A_ub=csr_matrix(A),b_ub=y,
          bounds=[(-tr,tr)]*B.size+[(-.5,.02)],method='highs')
        if not sol.success:break
        d=sol.x[:-1].reshape(B.shape);tries=[];accept=False
        for a in (1.,.5,.25,.125,.0625):
            cand=B+a*d
            if abs(cand).max()>.06:continue
            nq,_,_=price(st,cand,T,lam)
            tries.append([a,nq['pair'],nq['quotient'],nq['terminal'][0],nq['geometry'],nq['diam'],min(nq['motion'])])
            repairing=cur['geometry']>.9988
            if repairing:
                better=(nq['geometry']<cur['geometry']-1e-7 and nq['pair']<baseprice['pair']+.003 and
                        nq['quotient']<=1.015*baseprice['quotient'] and nq['terminal'][0]<=1.015*baseprice['terminal'][0])
            else:
                better=(nq['geometry']<=.9992 and nq['pair']<cur['pair']-1e-9 and
                        nq['quotient']<cur['quotient']-1e-9 and nq['terminal'][0]<cur['terminal'][0]-1e-9)
            if better and nq['diam']<lam and min(nq['motion'])>.3008 and nq['endD']>1.015*lam:
                B=cand;accept=True;break
        log.append(dict(i=it,phase_one=cur['geometry']>.9988,accepted=accept,eta=sol.fun,trials=tries));print('actual Mobius and common translation quotient',log[-1],flush=True)
        np.savez_compressed(out/'physical-conformal-controls-on-the-changed-canonical-torus.npz',times=T,coefficients=B)
        tr=min(.006,1.15*tr) if accept else .48*tr
        if tr<.00015:break
    del st;q=None;ref=None;z=grid(55,61,.373).reshape(-1,2);tt=np.unique(np.r_[ts,(np.arange(53)+.419)/53])
    moms=[];s0=[];s1=[];GE=[];last=[]
    for t in tt:
        e=initialize(t,z,(91,103),(123,135));d0=e.state(np.zeros(3));d=e.state(weight(t,T)@B)
        old=e.st;new=Mapped(e.st,d['b'],d['scale'])
        orig=contacts(old,(109,121),t in (0.,1.));real=contacts(new,(119,133),t in (0.,1.))
        GE.append([max(d0['focal'],max(orig['focal'])),max(d0['ball'],max(orig['ball'])),
                   max(d['focal'],max(real['focal'])),max(d['ball'],max(real['ball'])),abs(e.hodge)])
        moms.append([d0['m'],d['m']]);s0.append([d0['ell'],d['ell']]);s1.append(e.ab)
        if t in (0.,1.):last.append((d,real['diameter'].max()/cap))
    mom=np.array(moms); GE=np.array(GE);ell=np.array(s0);ab=np.array(s1);outcome=[]
    for j in range(2):
        ratios=np.concatenate([pair_peaks(ell[:,j,p],ab[:,p])[0] for p in np.array_split(np.arange(len(z)),10)])
        vv=[]
        for i in range(len(tt)):
            for l in range(i):
                v,_,_,x=quotient(mom[i,j],mom[l,j],SCALES);vv.append((v,i,l,x['branch'],x['angle'],x['modulus_lower']))
        vv.sort(reverse=True);end=next(e for e in vv if e[1:3]==(len(tt)-1,0))
        outcome.append(dict(pair=float(ratios.max()),quotient=vv[0],terminal=end,modulus_endpoint=abs(abs(mom[0,j])-abs(mom[-1,j])).tolist(),
             focal=float(GE[:,2*j].max()),ball=float(GE[:,2*j+1].max())))
    motion,_,_=signed(last[0][0],last[1][0],rec,lam*cap)
    report=dict(parent=baseprice,work_steps=log,held=outcome,motion=motion.tolist(),diameters=[r[1] for r in last],
        finite_difference=check,times=len(tt),spatial=len(z),max_H=float(GE[:,4].max()),normalization_cap=lam*cap)
    print('independent two physical images, all three complex modes jointly registered and all Grams', {k:v for k,v in report.items() if k not in ('parent','work_steps')},flush=True)
    (out/'three-complex-harmonic-modes-and-their-actual-physical-correction.json').write_text(json.dumps(report,default=lambda x:x.item()))
    np.savez_compressed(out/'nonlinear-physical-conformal-modes-and-geometric-checks.npz',times=tt,modes=mom,geometry=GE,reference_z=z,logarea=ell,shape=ab)
if __name__=='__main__':main()

"""Change every spatial axis to a common holonomy before evaluating the actual transported nonround whole surface."""
import json,copy
from pathlib import Path
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq
import osqp
from scipy.sparse import csc_matrix,diags
import axis
import support as S
import transport
import anchored as an
from signed import direction
from sections import signed_witness
T=2*np.pi
def basis(u,order,der=0):
    return np.stack([k**der*f(k*u+der*np.pi/2) for k in range(1,order+1) for f in (np.sin,np.cos)],-1)
class Raw:
    def __init__(self,p,R,v,n=192,order=4):
        self.n=n;self.o=order;self.R=R;self.ax=axis.Axis(p,R,v);self.v=v
        self.u=np.arange(n)*T/n;self.b=[basis(self.u,order,d) for d in range(3)]
        self.org=axis.raw.g.curve(self.ax.original);self.base=[self.org(self.u,nu=d) for d in range(3)]
        self.L=self.ax.L
        self.i,self.j=np.where(~np.eye(n,dtype=bool))
    def raw(self,c):
        C=c.reshape(-1,3);return [self.base[j]+self.b[j]@C for j in range(3)]
    def hol(self,c):
        x,dx,ddx=self.raw(c);sp=np.linalg.norm(dx,axis=1);tt=dx/sp[:,None]
        nn=np.cross(np.stack([-self.ax.omega*x[:,1],self.ax.omega*x[:,0],np.full(self.n,self.v)],1),dx)
        nn/=np.linalg.norm(nn,axis=1)[:,None];bb=np.cross(tt,nn)
        k=np.fft.fftfreq(self.n,1/self.n);dn=np.fft.ifft(np.fft.fft(nn,axis=0)*(1j*k[:,None]),axis=0).real
        nu=np.mean(np.sum(bb*dn,axis=1));g=(self.b[1].T@(np.cross(tt,ddx)/sp[:,None]**2)/self.n).ravel()
        return nu,g
    def geometry(self,c):
        x,dx,ddx=self.raw(c);sp=np.linalg.norm(dx,axis=1);fac=self.L/(T*sp.mean());tt=dx/sp[:,None]
        local=sp**3/np.linalg.norm(np.cross(dx,ddx),axis=1)
        dif=x[self.i]-x[self.j];d2=(dif*dif).sum(1);normal=np.linalg.norm(np.cross(dif,tt[self.i]),axis=1)
        return fac*np.r_[local,d2/(2*np.maximum(normal,1e-15))],fac*np.sqrt(max(d2))+2*self.R
    def select(self,c,idx,ds):
        x,dx,ddx=self.raw(c);sp=np.linalg.norm(dx,axis=1);fac=self.L/(T*sp.mean());out=np.empty(len(idx));lo=idx<self.n
        out[lo]=sp[idx[lo]]**3/np.linalg.norm(np.cross(dx[idx[lo]],ddx[idx[lo]]),axis=1)
        ix=idx[~lo]-self.n;i=self.i[ix];j=self.j[ix];d=x[i]-x[j]
        out[~lo]=np.sum(d*d,axis=1)/(2*np.maximum(np.linalg.norm(np.cross(d,dx[i]/sp[i,None]),axis=1),1e-15))
        return fac*out,fac*np.linalg.norm(x[self.i[ds]]-x[self.j[ds]])+2*self.R
    def body(self,c):
        s=copy.copy(self.ax);orig=s.original.copy();u=s.u;extra=basis(u,self.o)[:,4:]@c.reshape(-1,3)[4:];s.original=orig+extra
        return s.build(c[:12])
def solve(m,target,initial,Dlim,rad,first=False):
    nc=6*m.o;weights=np.repeat((np.repeat(np.arange(1,m.o+1),2)**1.1),3)
    c=initial.copy();hist=[]
    for it in range(12):
        v,dv=m.hol(c);A,D=m.geometry(c)
        if abs(v-target)<2e-9 and A.min()>rad-.00003 and (not first or D<Dlim+.00004):break
        idx=np.argsort(A)[:48]
        xx=m.raw(c)[0];ds=np.argmax(np.sum((xx[m.i]-xx[m.j])**2,1));cols=[];dc=[]
        for p in np.eye(nc):
            eps=2e-5;a,r=m.select(c+eps*p,idx,ds);b,s=m.select(c-eps*p,idx,ds);cols.append((a-b)/(2*eps));dc.append((r-s)/(2*eps))
        mat=[dv];lb=[np.clip(target-v,-.033,.033)];ub=lb.copy()
        for row,cur in zip(np.array(cols).T,A[idx]):
            mat.append(row);lb.append(rad+.0001-cur);ub.append(np.inf)
        if first:mat.append(np.array(dc));lb.append(-np.inf);ub.append(Dlim-D)
        mat+=list(np.eye(nc));lb+=list(-.034/weights);ub+=list(.034/weights)
        os=osqp.OSQP();os.setup(P=diags(weights**2,format='csc'),q=.015*weights**2*c,A=csc_matrix(mat),l=np.array(lb),u=np.array(ub),verbose=False,max_iter=20000,eps_abs=1e-8,eps_rel=1e-8,polishing=True)
        z=os.solve()
        if z.x is None or not z.info.status.lower().startswith('solved'):break
        def merit(c):
            v,dv=m.hol(c);a,D=m.geometry(c)
            return abs(v-target)+6*max(0,rad-a.min())+(4*max(0,D-Dlim) if first else 0)
        old=merit(c);accepted=False
        for h in (1.,.6,.3,.15,.075):
            cc=c+h*z.x
            if merit(cc)<old-1e-12:
                c=cc;accepted=True;hist.append([v,A.min(),D,h]);break
        if not accepted:break
    return c,hist
def correct(m,c,target):
    val,g=m.hol(c);w=np.repeat((np.repeat(np.arange(1,m.o+1),2)**2),3);q=g/w;q/=np.dot(g,q)
    a=0
    for _ in range(6):
        f,gg=m.hol(c+a*q);d=np.dot(gg,q)
        if d<.35 or abs(a)>.10:raise ValueError('lost the common holonomy implicit branch')
        if abs(f-target)<3e-12:break
        a-=(f-target)/d
    return c+a*q,float(a),float(d)
def main():
    out=Path('world');out.mkdir(exist_ok=True);old=json.loads((Path('previous')/'released-spatial-axes-and-both-true-periods.json').read_text())
    p=np.array(old['p']);R=old['R'];v0,v1=old['previous_pitch'];target_area=old['area_target'];rr=old['phases'];t=np.array([d['t'] for d in rr]);zpath=PchipInterpolator(t,[a['z'] for a in rr],axis=0)
    ts=np.linspace(0,1,13);src=[Raw(p,R,(1-a)*v0+a*v1,160) for a in ts];q=np.zeros(24);q[[0,3,11,19]]=[.11,-.14,.08,.04]
    true=(src[0].hol(.00001*q)[0]-src[0].hol(-.00001*q)[0])/.00002;ana=src[0].hol(np.zeros(24))[1]@q
    print('signed geometric holonomy shape derivative',true,ana,abs(true-ana),flush=True)
    if abs(true-ana)>2e-5:raise ValueError('holonomy derivative sign or assembly error')
    rep=dict(p=p.tolist(),R=R,pitch=[v0,v1],area=target_area,derivative_error=abs(true-ana),branches=[])
    save=lambda:(out/'constant-normal-holonomy-physical-axes-and-nonround-fields.json').write_text(json.dumps(rep,indent=1))
    cache={};Dlim=2.665;rad=R+Dlim/10+.0004
    for nu in (.94,.96,.98,.92,1.0):
        c=[];h=[];rows=[]
        for i,m in enumerate(src):
            choices=[np.zeros(24)]+([c[-1].copy()] if c else [])
            if cache:choices.append(cache[min(cache,key=lambda x:abs(x-nu))][i])
            best=None
            for seed in sorted(choices,key=lambda x:abs(m.hol(x)[0]-nu))[:2]:
                cc,hh=solve(m,nu,seed,Dlim,rad,i==0);aa,D=m.geometry(cc);v,g=m.hol(cc)
                score=abs(v-nu)+10*max(0,rad-aa.min())+(5*max(0,D-Dlim) if i==0 else 0)
                if best is None or score<best[0]:best=(score,cc,hh,aa.min(),D,v)
                if score<1e-7:break
            _,cc,hh,ar,D,v=best;c.append(cc);h.append(len(hh));rows.append([v,ar,D])
        cache[nu]=c;body=dict(target=nu,knots=np.array(c).tolist(),node=rows,steps=h);rep['branches'].append(body);save()
        print('actual fixed-connection roots at thirteen times',nu,'error',max(abs(a[0]-nu) for a in rows),'axis',min(a[1] for a in rows),'D0',rows[0][2],flush=True)
        if max(abs(a[0]-nu) for a in rows)>1e-5:continue
        interp=PchipInterpolator(ts,c,axis=0);steady=[];ccs=[];sss=[]
        try:
            for t1 in np.linspace(0,1,49):
                m=Raw(p,R,(1-t1)*v0+t1*v1,257);cc,lam, slope=correct(m,interp(t1),nu);a,D=m.geometry(cc);b=m.body(cc)
                actual=b.coeff.antiderivative();vf=(actual(T)[3]-actual(0.)[3])/T
                steady.append([float(t1),m.hol(cc)[0],a.min(),D,lam,slope,float(vf)]);ccs.append(cc);sss.append(b)
        except ValueError as e:body['branch_error']=str(e);continue
        body['independent']=steady;body['whole_models']=[]
        print('49 corrected real axes',nu,'holonomy_error',max(abs(d[-1]-nu) for d in steady),'min_reach_fraction',min(R,min(d[2] for d in steady)-R)/steady[0][3],'max_scalar_fix',max(abs(d[4]) for d in steady),'min_slope',min(d[5] for d in steady),flush=True)
        # A physical positive area is retained for a non-parallel section; the large low-cost single profiles were rejected separately.
        for family in ('old_even','mixed_odd','near_parallel'):
            gt=[];can=[];ends=[];mark=[];cge=[];amp=[];period=[];ug,xg=S.grid(65,73,.31);yh,xh=np.meshgrid((np.arange(21)+.19)/21,(np.arange(25)+.33)/25,indexing='ij');ys=np.stack([yh.ravel(),xh.ravel()],-1)
            for j in range(0,49,2):
                w=steady[j][0];z=zpath(w);ax=sss[j]
                b=ax if family=='old_even' else (Jasym(ax) if family=='mixed_odd' else transport.Transport(ax,2,2,1,.85,1.4))
                try:a=b.solve(z,target_area);W,G,ge=S.actual(b,z,a,ug,xg,None if j==0 else r0)
                except ValueError as e:break
                if j==0:r0=ge['D']/10
                amp.append(a);gt.append(G);cge.append(ge)
                if j in (0,48):ends.append(W[::2,::2,0,:].reshape(-1,3))
                if j%6==0:
                    f=b.six(*S.grid(43,51),z,a);o=an.ActualDensity(f,lambda q:(b.six(T*q[:,0],T*q[:,1],z,a),None),ys)
                    can.append(transport.packed(o));period.append(axis.inv2(o.chart.P.H))
                    if j in (0,48):mark.append(o.W[:,0,:])
            if len(gt)!=25:continue
            result=dict(family=family,amplitude=[min(amp),max(amp)],log=transport.full(gt),harmonic_log=transport.full(can),periods=np.ptp(period,axis=0).tolist(),focal=max(a['focal'] for a in cge),ball=min(a['ball'] for a in cge),D0=cge[0]['D'],D1=cge[-1]['D'],macro=min(signed_witness(*ends,k)['lower'] for k in (1,-1))/cge[0]['D'],canonical_macro=min(signed_witness(*mark,k)['lower'] for k in (1,-1))/cge[0]['D'])
            body['whole_models'].append(result);save();print('nonround actual constant-holonomy full body',nu,result,flush=True)
    save()
def Jasym(body):
    import asym
    return asym.Asymmetric(body,np.array([.20,.09,-.15,-.08,.035,-.023,.016,.012]))
if __name__=='__main__':main()

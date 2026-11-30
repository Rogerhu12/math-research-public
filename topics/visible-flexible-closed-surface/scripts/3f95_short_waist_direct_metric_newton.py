"""Direct band-local threefold physical Newton equations on the complete thick waist."""
import argparse,hashlib,importlib.util,json
from pathlib import Path
import numpy as np
from scipy.linalg import cholesky_banded,cho_solve_banded
def mod(n):
    sp=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'));o=importlib.util.module_from_spec(sp);sp.loader.exec_module(o);return o
D=mod('3f95_short_waist_outer_metric_design');A=D.A;Eq=mod('3f95_short_waist_equator_c2')

class Physical:
    def __init__(self,S):
        self.S=S;self.desc=[(0,'z')]
        for k in S.ks:
            self.desc.append((int(k),'z' if k%3==0 else ('+' if k%3==1 else '-')))
        self.n=len(self.desc);a=S.bs(.5)
        ang=np.array([0 if typ=='z' else 1-(-1)**abs(((k if typ=='+' else -k)-1)//3) for k,typ in self.desc])
        self.constraint=np.ravel(np.outer(a,ang))
    def pack(self,z):
        S=self.S;v=np.zeros((S.nr,S.nu,3))
        for i,(k,t) in enumerate(self.desc):
            if t=='z':v[:,k,2]=z[:,i]
            else:v[:,k,0]=z[:,i];v[:,len(S.ks)+k,1]=(1 if t=='+' else -1)*z[:,i]
        return v.reshape(-1,3)
    def angular(self,u,b):
        a=np.zeros((len(u),self.n,3))
        for i,(k,t) in enumerate(self.desc):
            if k==0:
                if b==0:a[:,i,2]=1.
            else:
                co=k**b*np.cos(k*u+b*np.pi/2);si=k**b*np.sin(k*u+b*np.pi/2)
                if t=='z':a[:,i,2]=co
                else:a[:,i,0]=co;a[:,i,1]=(1 if t=='+' else -1)*si
        return a
    def linear(self,g,c,reference,weight):
        D.install(g,c if reference is None else reference);before,res,V,U,peak=g.evaluate(c,True)
        num=self.n*self.S.nr;H=np.zeros((6*self.n,num));grad=np.zeros(num);cost=0.
        angular=self.angular(g.u,0);ang_u=self.angular(g.u,1);nu=len(g.u);start=0
        for (s0,_),(s1,_) in zip(g.B[0].factors,g.B[1].factors,strict=True):
            rr=s0.toarray();rs=s1.toarray()
            for i in range(len(rr)):
                ix=slice(start,start+nu);start+=nu
                js=np.flatnonzero((rr[i]!=0)|(rs[i]!=0))
                if len(js)==0:continue
                aa=lambda q,s:(q[:,None,:]*s[None,:,None]).reshape(nu,-1)
                v,u=V[ix],U[ix]
                vf=np.einsum('uc,ukc->uk',v,angular);uf=np.einsum('uc,ukc->uk',u,angular)
                vv=np.einsum('uc,ukc->uk',v,ang_u);uw=np.einsum('uc,ukc->uk',u,ang_u)
                e=aa(vf,rs[i,js])*g.l[ix,None]
                f=(aa(uf,rs[i,js])*g.l[ix,None]+aa(vv,rr[i,js])*g.m[ix,None])/np.sqrt(2)
                h=aa(uw,rr[i,js])*g.m[ix,None]
                if reference is None:
                    l=e.mean(axis=0);m=h.mean(axis=0)
                    e-=(1+2*res[ix,0,None])*l;h-=(1+2*res[ix,2,None])*m;f-=res[ix,1,None]*(l+m)
                J=np.stack([e,f,h],axis=1)
                w=1+weight*(peak[ix]/before['peak'])**4
                J=(J*np.sqrt(w)[:,None,None]).reshape(3*nu,-1);target=(res[ix]*np.sqrt(w)[:,None]).ravel()
                idx=(js[:,None]*self.n+np.arange(self.n)[None,:]).ravel()
                rows,cols=np.tril_indices(len(idx));block=J.T@J
                H[idx[rows]-idx[cols],idx[cols]]+=block[rows,cols]
                grad[idx]+=J.T@target;cost+=target@target
        if start!=len(V):raise ArithmeticError('incomplete radial integration')
        return H,grad,cost

def main():
    p=argparse.ArgumentParser();p.add_argument('--seam-observer',action='store_true');p.add_argument('--equator-c2',action='store_true');p.add_argument('--warm',type=Path,required=True);p.add_argument('--reference',type=Path)
    p.add_argument('--spans',type=int,default=64);p.add_argument('--degree',type=int,default=19);p.add_argument('--sample',type=int,default=84)
    p.add_argument('--angles',type=int,default=120);p.add_argument('--steps',type=int,default=16);p.add_argument('--out',type=Path,required=True);o=p.parse_args()
    model=A.O.Outer();s=Eq.space(A,model,o.spans,np.arange(1,o.degree+1),3 if o.equator_c2 else 1);basis=Physical(s);c=Eq.load(o.warm,s)
    ref=Eq.load(o.reference,s) if o.reference else None
    if np.max(abs(D.Active(s).sym(c)-c))>3e-13:raise ValueError('warm must be an actual reflection and threefold field')
    tr=A.Grid(s,o.sample,o.angles,.327);ck=A.Grid(s,o.sample+13,o.angles+18,.688);third=A.Grid(s,o.sample+21,o.angles+30,.171)
    meshes=[tr,ck,third]
    if o.seam_observer:
        J2=mod('3f95_short_waist_exact_numeric_jets');meshes.append(A.Grid(s,o.sample+5,o.angles+24,0.))
        for g in meshes:J2.replace(g)
    def observe(g,c):
        D.install(g,c if ref is None else ref);return g.evaluate(c)
    def packed(g,c):
        D.install(g,c if ref is None else ref);return g.evaluate(c,True)[1]
    start=[observe(g,c) for g in meshes];hist=[];o.out.mkdir(parents=True,exist_ok=True)
    for it in range(o.steps):
        old=[observe(g,c) for g in meshes];cur=max(r['peak'] for r in old);winner=None;rejected={'geometry':0,'metric':0,'images':0};best_free=None
        for weight in (20.,120.,4.):
            H,grad,cost=basis.linear(tr,c,ref,weight)
            if it==0 and weight==20.:
                ran=np.random.default_rng(337);z=ran.normal(size=(s.nr,basis.n))*.0001
                dc=basis.pack(z);h=3e-6;r0=packed(tr,c);r1=packed(tr,c+h*dc);r2=packed(tr,c-h*dc)
                D.install(tr,c if ref is None else ref);b,_r,v,u,pe=tr.evaluate(c,True)
                y=(r1-r2)/(2*h);ww=1+weight*(pe/b['peak'])**4
                a=np.sum(ww[:,None]*y**2);p0=z.ravel()
                b0=np.dot(H[0],p0*p0)+2*sum(np.dot(H[j,:-j],p0[j:]*p0[:-j]) for j in range(1,len(H)))
                if abs(a-b0)>5e-4*max(abs(a),1e-9):raise ArithmeticError(('real quadratic differential',a,b0))
                print('true derivative',a,b0,flush=True)
            d=np.sqrt(np.maximum(H[0],1e-12));hh=H.copy();hh[0]/=d*d
            for j in range(1,len(hh)):hh[j,:-j]/=d[j:]*d[:-j]
            k=basis.constraint/d
            for damp in (5e-7,2e-5,8e-4,2e-2,5e-9):
                matrix=hh.copy();matrix[0]+=damp;fac=(cholesky_banded(matrix,lower=True),True)
                f=cho_solve_banded(fac,-grad/d);q=cho_solve_banded(fac,k);f-=q*(k@f)/(k@q)
                dx=basis.pack((f/d).reshape(s.nr,basis.n))
                for a in (1.,.7,.45,.27,.15,.08,.04,.02,.01,.004):
                    y=c+a*dx;v=[observe(g,y) for g in meshes]
                    kmax=max(r['K'] for r in v);pmax=max(r['peak'] for r in v)
                    if best_free is None or pmax<best_free['peak']:best_free=dict(peak=pmax,K=kmax,rows=v,damping=damp,scale=a)
                    if kmax>(2.695 if o.seam_observer else 2.685):rejected['geometry']+=1;continue
                    if not all(r['peak']<b['peak'] for r,b in zip(v,old)):rejected['metric']+=1;continue
                    peak=max(r['peak'] for r in v)
                    if winner is None or peak<winner[0]:
                        hold=ck.compare(y)
                        if hold['held_sample']<.19 or hold['D_sample']>(3.698 if o.seam_observer else 3.695):rejected['images']+=1;continue
                        winner=(peak,y,{'scale':a,'damping':damp,'weight':weight,'rows':v,'images':hold})
                if winner and winner[0]<.8*cur:break
            if winner:break
        if winner is None:
            print('stopped honest physical trials',it,dict(rejected=rejected,best_free=best_free),flush=True);break
        _,c,row=winner;hist.append(row)
        print('actual direct Newton',it+1,row,flush=True)
    np.savez(o.out/'field.npz',c=c,spans=o.spans,ks=s.ks,eps=model.eps,roots=model.bs,equator_multiplicity=s.equator_mult)
    out=dict(equator_multiplicity=s.equator_mult,warm=hashlib.sha256(np.load(o.warm)['c'].tobytes()).hexdigest(),reference=(hashlib.sha256(np.load(o.reference)['c'].tobytes()).hexdigest() if ref is not None else None),
             field=hashlib.sha256(c.tobytes()).hexdigest(),start=start,final=[observe(g,c) for g in meshes],geometry=ck.compare(c),accepted=len(hist),history=hist)
    (o.out/'actual.json').write_text(json.dumps(out,default=float));print('final',json.dumps({k:v for k,v in out.items() if k!='history'},default=float),flush=True)
if __name__=='__main__':main()

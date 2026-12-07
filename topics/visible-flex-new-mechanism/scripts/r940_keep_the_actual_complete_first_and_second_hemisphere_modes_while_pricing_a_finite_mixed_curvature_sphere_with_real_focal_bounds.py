"""Continue the actual periodic first and second displacement fields with a full physical focal price.

The source latches one previously selected initial metric. A C2 polar extension
uses the saved complete displacement fields themselves and realizes the central
plane reflection exactly. The low spatial coefficients are corrections only.
"""
from pathlib import Path
import argparse,json
import numpy as np
from scipy.interpolate import CubicSpline,BPoly
from scipy.linalg import null_space
from scipy.optimize import least_squares
from scipy.special import roots_legendre
import r940_continue_a_finite_height_on_the_reflected_complete_mixed_curvature_sphere_at_one_fixed_intrinsic_metric as fs

def dot(x,y):return np.sum(x*y,axis=-1)
class Template:
    def __init__(self,src,order):
        north=src['north_'+order];belt=src['belt_'+order]
        x=src['north_s'];b=src['belt_s']+x[-1];self.b=[]
        keep=x>.038
        for name in ['horizontal','vertical']:
            u=north[:,:,0]+1j*north[:,:,1] if name=='horizontal' else north[:,:,2]
            v=belt[:,:,0]+1j*belt[:,:,1] if name=='horizontal' else belt[:,:,2]
            a=np.fft.fft(u,axis=1)/len(src['u']);c=np.fft.fft(v,axis=1)/len(src['u'])
            modes=np.fft.fftfreq(len(src['u']),1/len(src['u'])).astype(int)
            for i,m in enumerate(modes):
                if name=='vertical' and m<0:continue
                factor=2 if name=='vertical' and m>0 else 1
                f=factor*a[:,i].real;g=factor*c[:,i].real
                if max(abs(f).max(),abs(g).max())<1.e-9:continue
                Sf=CubicSpline(x,f);Sg=CubicSpline(b,g)
                d=np.asarray([Sf(x[keep],j) for j in range(3)]).T
                e=np.asarray([Sg(b,j) for j in range(3)]).T
                # The global polar cap is C2 in Cartesian material coordinates.
                # At the pole only angular orders 0, 1 and 2 can have nonzero
                # Cartesian derivatives of order <=2.
                ab=abs(m);sample=(x>.041)&(x<.085)
                powers=ab+2*np.arange(3)
                if ab<=2:
                    coeff=np.linalg.lstsq((x[sample,None]/.06)**powers,f[sample],rcond=None)[0]
                    init=[sum(cj*(1 if j<2 else 2)/(.06**j) for p,cj in zip(powers,coeff) if p==j) for j in range(3)]
                else:init=[0.,0.,0.]
                d[-1]=(d[-1]+e[0])/2
                if name=='horizontal':e[-1,1]=0.
                else:e[-1,0]=0.;e[-1,2]=0.
                knots=np.r_[0.,x[keep],b[1:]]
                interp=BPoly.from_derivatives(knots,np.vstack((init,d,e[1:])))
                self.b.append((name,m,interp))
    def values(self,s,t):
        out=[np.zeros((len(s),len(t),3)) for j in range(6)]
        for name,m,fun in self.b:
            c=np.cos(m*t);sn=np.sin(m*t);zz=np.zeros_like(c)
            if name=='horizontal':A=np.stack([c,sn,zz],axis=-1);B=m*np.stack([-sn,c,zz],axis=-1)
            else:A=np.stack([zz,zz,c],axis=-1);B=m*np.stack([zz,zz,-sn],axis=-1)
            for j,(dr,angular) in enumerate([(0,A),(1,A),(0,B),(2,A),(1,B),(0,-m*m*A)]):
                out[j]+=fun(s,dr)[:,None,None]*angular[None]
        return out
def operators(field,s,t,V,W):
    base,B,P=field.product(s,t,True);v=V.values(s,t);w=W.values(s,t)
    return base,B,P,v,w
def centered(q,amp):
    base,B,P,v,w=q
    return [a+amp*b+amp*amp*c for a,b,c in zip(base,v,w)]
def evaluate(field,V,W,c,amp):
    radial=np.unique(np.r_[np.linspace(.00014,np.pi/2,141),np.linspace(np.pi/2,field.T,141)])
    t=np.linspace(.00013,np.pi/3-.00009,47);rows=[]
    for s in np.array_split(radial,24):
        q=operators(field,s,t,V,W);rows.append(fs.stats(centered(q,amp),q[1],q[2],c))
    return {k:(min if k.startswith('min_') else max)(z[k] for z in rows) for k in rows[0]}
class Energy:
    def __init__(self,q,Z,target,weight):
        base,B,P,v,w=q;self.q=q;self.Z=Z;self.target=target;self.weight=weight
        self.basis=[];self.scale=[]
        for x,k in zip(B,[0,0,1,0,1,2]):
            denom=P[:,None,None,None]**k
            self.basis.append((x/denom).reshape(-1,3,x.shape[-1])@Z)
            self.scale.append(P[:,None,None]**k)
        self.angles=np.linspace(0,np.pi,6,endpoint=False)
    def reset(self,a):
        self.fixed=[(v/d).reshape(-1,3) for v,d in zip(centered(self.q,a),self.scale)]
    def calc(self,x,jac):
        X,S,U,SS,SU,UU=[v+b@x for v,b in zip(self.fixed,self.basis)]
        bx,bs,bu,bss,bsu,buu=self.basis
        normal=np.cross(S,U);area=np.linalg.norm(normal,axis=1);N=normal/np.maximum(area[:,None],1.e-18)
        if jac:
            def dp(aa,bb):return np.einsum('ni,nij->nj',aa,bb)
            bN=np.cross(bs.transpose(0,2,1),U[:,None,:])+np.cross(S[:,None,:],bu.transpose(0,2,1))
            bN=bN.transpose(0,2,1);darea=dp(N,bN)
            bN=(bN-N[:,:,None]*darea[:,None,:])/np.maximum(area[:,None,None],1.e-18)
            rows=[2*dp(S,bs),dp(U,bs)+dp(S,bu),2*dp(U,bu)]
        else:rows=[dot(S,S)-1,dot(S,U),dot(U,U)-1]
        def pos(z,g,weight):
            if jac:rows.append(weight*(z>0)[:,None]*g)
            else:rows.append(weight*np.maximum(z,0))
        pos(.6-area,-darea if jac else None,.7)
        pos(1/self.target-dot(X,N),-dp(N,bx)-dp(X,bN) if jac else None,.27)
        for angle in self.angles:
            a,b=np.cos(angle),np.sin(angle);T=a*S+b*U;H=a*a*SS+2*a*b*SU+b*b*UU
            n=dot(N,H);gg=dot(T,T)
            if jac:
                bt=a*bs+b*bu;bh=a*a*bss+2*a*b*bsu+b*b*buu
                dn=dp(H,bN)+dp(N,bh);dg=2*dp(T,bt)
            for sign in [-1,1]:
                pos(sign*n-self.target*gg,(sign*dn-self.target*dg) if jac else None,self.weight)
        return np.vstack(rows) if jac else np.concatenate(rows)

def run(out,model,V,W,degree,sections):
    F=fs.Field(model,degree,sections);nodes=roots_legendre(3*sections+10)[0]
    s=np.unique(np.r_[(nodes+1)*np.pi/4,np.pi/2+(nodes+1)*F.L/2,np.pi/2,F.T])
    t=np.linspace(0,np.pi/3,degree+8)
    q=operators(F,s,t,V,W);eq=np.arange(36)*np.pi/18
    _,B,_=F.product([np.pi/2],eq);row=-2*np.mean(B[0][0,:,2]*np.cos(3*eq)[:,None],axis=0)
    Z=null_space(row[None]);target=1/(model['D']/10*1.012)
    E=Energy(q,Z,target,.06);y=np.zeros(Z.shape[1]);src=[]
    for amp in [.0005,.002,.005,.012,.03,.065,.12]:
        E.reset(amp);raw=evaluate(F,V,W,np.zeros(len(row)),amp)
        zero=np.zeros_like(y)
        if np.linalg.norm(E.calc(zero,False))<np.linalg.norm(E.calc(y,False)):y=zero
        res=least_squares(lambda yy:E.calc(yy,False),y,jac=lambda yy:E.calc(yy,True),method='trf',
                          max_nfev=32,ftol=1.e-10,xtol=8.e-12,gtol=2.e-11)
        y=res.x;c=Z@y;held=evaluate(F,V,W,c,amp)
        vv=V.values([np.pi/2],eq)[0][0,:,2];ww=W.values([np.pi/2],eq)[0][0,:,2]
        achieved=-2*np.mean(np.cos(3*eq)*(amp*vv+amp*amp*ww+(B[0]@c)[0,:,2]))
        rowout=dict(amp=amp,achieved=achieved,mode=degree,n=sections,evaluations=res.nfev,raw=raw,held=held,
                    work=float(np.max(abs(res.fun))),allowed_max_abs_k=target,corrector_norm=float(np.linalg.norm(c)))
        src.append(rowout);print('TRUE_COMPLETE_FIXED_METRIC_PREDICTOR_AND_FOCAL_FIELD',json.dumps(rowout),flush=True)
        np.savez_compressed(out/f'anchored-m{degree}-n{sections}-a{amp:.4f}.npz',coefficients=c,knots=F.sp.t,
                            hemispherical_height=amp,reference_model=json.dumps(model),stats=json.dumps(rowout))
        (out/f'anchored-m{degree}-n{sections}.json').write_text(json.dumps(src,indent=2))
def main(inp,out):
    out.mkdir(parents=True,exist_ok=True)
    model=json.loads(next(inp.rglob('chosen-complete-model.json')).read_text())['chosen']
    arc=next(inp.rglob('fixed-model-expansion/matched-sphere-n640.npz'))
    with np.load(arc) as src:V=Template(src,'first');W=Template(src,'second')
    for m,n in [(2,3),(3,4)]:run(out,model,V,W,m,n)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--input',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    arg=p.parse_args();main(arg.input,arg.out)

"""A complete disk from closed angular tangent primitives and a free two-dimensional height."""
import json
import sys
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial
from scipy.optimize import linprog
from r940_match_the_actual_circumference_and_material_speed_of_every_soft_cap_latitude_in_the_changed_full_waist_movie import Initial,FromInitialWaist,TAU,R,raw,normalized,price

S=Polynomial([0,0,0,10,-15,6])
K=64*Polynomial([0,1])**3*Polynomial([1,-1])**3

def avg(x):return x.mean(axis=1,keepdims=True)
def inner(a,b):return (np.conj(a)*b).real
def primitive(f):
    n=f.shape[1];k=np.fft.fftfreq(n)*n
    v=np.fft.fft(f,axis=1);v[:,0]=0;v[:,1:]/=1j*k[1:][None,:]
    return np.fft.ifft(v,axis=1)
def lin2(J,z):
    A=np.stack((J.real,J.imag),axis=1)
    rhs=np.stack((z.real,z.imag),axis=1)
    return np.linalg.solve(A,rhs[:,:,None])[:,:,0]
def tangent_factor(base):
    q,z,p=base;L=abs(q)**2;B=L-2*z*p-p*p
    if (L<1.e-25).any() or (B<.015*L).any():raise ValueError('prescribed height exhausts the horizontal angular tangent')
    g=np.sqrt(B/L);V=q*g
    def first(d):
        dq,dz,dp=d;l=2*inner(q,dq);b=l-2*(p*dz+(z+p)*dp)
        return l,b,.5*(b/B-l/L)
    def D(d):
        l,b,h=first(d);return g*(d[0]+q*h)
    def H(a,d):
        la,ba,ha=first(a);ld,bd,hd=first(d)
        l2=2*inner(a[0],d[0]);b2=l2-2*(a[1]*d[2]+d[1]*a[2]+a[2]*d[2])
        h2=.5*(b2/B-ba*bd/B**2-l2/L+la*ld/L**2)
        return g*(a[0]*hd+d[0]*ha+q*(ha*hd+h2))
    return V,D,H

class Disk:
    def __init__(self,W,rim,y,n):
        self.Y,self.U=np.meshgrid(y,TAU*np.arange(n)/n,indexing='ij');self.y=y;self.u=self.U[0]
        A,_,self.w=W.world(self.Y.ravel(),self.U.ravel());self.initial=A
        self.base=raw(self.w,A).reshape(len(y),n,6,3);self.x=self.base[...,0]+1j*self.base[...,1];self.z=self.base[...,2]
        self.g0=A[:,1:3]@A[:,1:3].transpose(0,2,1);self.L=np.linalg.inv(np.linalg.cholesky(self.g0))
        self.rim=rim;self.init=rim.rim(self.u,0.);self.c={};self.hh=np.c_[np.cos(self.u),np.sin(self.u)]
    def waist(self,t):
        if t not in self.c:
            B=self.rim.rim(self.u,t);A=self.init
            phase=np.unwrap(np.angle(B[:,1]/A[:,1]));phase-=TAU*round(phase.mean()/TAU)
            self.c[t]=(B-A,phase,np.imag(B[:,2]/B[:,1]-A[:,2]/A[:,1]))
        return self.c[t]
    def physical(self,t,p):
        if t==0:return self.initial,dict(closure=0.,min_jac=1.,seam=0.,max_b=0.)
        rim,delta,delta_u=self.waist(t);Y=self.Y;U=self.U;q=self.x[:,:,2];z=self.z[:,:,2]
        # Flat polar collar: the original disk is translated by only a constant vertical vector there.
        # This defines the actual Cartesian center without taking a polar inverse at a zero tangent.
        eta=.982;rr=np.minimum(Y/eta,1.);on=Y<eta
        sy=S(rr);ky=K(rr)*on;sy1=S.deriv()(rr)*on/eta;ky1=K.deriv()(rr)*on/eta
        sy2=S.deriv(2)(rr)*on/eta**2;ky2=K.deriv(2)(rr)*on/eta**2
        f=1-sy+p[0]*ky;fy=-sy1+p[0]*ky1;fyy=-sy2+p[0]*ky2
        a=p[1]*np.sin(2*U)+p[2]*np.sin(4*U);au=2*p[1]*np.cos(2*U)+4*p[2]*np.cos(4*U)
        theta=f*delta+t*ky*a;ty=fy*delta+t*ky1*a;tyy=fyy*delta+t*ky2*a;tu=f*delta_u+t*ky*au
        if hasattr(self,'turn_field'):
            av,ay,ayy,au=self.turn_field(t,Y,U)
            theta=theta+av;ty=ty+ay;tyy=tyy+ayy;tu=tu+au
        g=p[4]+p[5]*np.cos(2*U)+p[6]*np.cos(4*U)
        gu=-2*p[5]*np.sin(2*U)-4*p[6]*np.sin(4*U)
        guu=-4*p[5]*np.cos(2*U)-16*p[6]*np.cos(4*U)
        hz=t*(p[3]*sy+ky*g);hy=t*(p[3]*sy1+ky1*g);hu=t*ky*gu
        hyy=t*(p[3]*sy2+ky2*g);hyu=t*ky1*gu;huu=t*ky*guu
        V,D,H=tangent_factor((q,z,hu))
        By=(self.x[:,:,4],self.z[:,:,4],hyu);Bu=(self.x[:,:,5],self.z[:,:,5],huu)
        Fyy=(self.x[:,:,3],self.z[:,:,3],hyy)
        h=self.hh;dual=np.array([-h[:,1],h[:,0]])
        # Reference primitive matches the exact initial position and the exact new waist.
        # Only its periodic difference is numerically integrated.
        j=1-sy;jy=-sy1;jyy=-sy2
        ref=q+j*rim[:,1];refy=self.x[:,:,4]+jy*rim[:,1]
        refyy=jyy*rim[:,1]
        b=np.zeros((len(self.y),2))
        def evalb(bb):
            rot=np.exp(1j*(theta+bb@h.T));tangent=rot*V
            return rot,tangent,np.mean(1j*tangent[:,:,None]*h[None,:,:],axis=1)
        for _ in range(13):
            rot,T,J=evalb(b);res=avg(T-ref)[:,0]
            if np.max(abs(res)/(1e-12+np.mean(abs(q),axis=1)))<2e-13:break
            step=lin2(J,res);chosen=False;err=np.linalg.norm(res)
            for fct in (1.,.5,.25,.125,.0625):
                bb=b-fct*step
                if np.linalg.norm(avg(evalb(bb)[1]-ref))<err:b=bb;chosen=True;break
            if not chosen:break
        rot,T,J=evalb(b);err=float(np.max(abs(avg(T-ref))[:,0]/np.mean(abs(q),axis=1)))
        singular=np.linalg.svd(np.stack((J.real,J.imag),axis=1),compute_uv=False)
        minsv=float(np.min(singular[:,-1]/np.mean(abs(q),axis=1)))
        if err>2e-10 or minsv<.004:raise ValueError(('unclosed or singular material latitude',err,minsv))
        Ty0=rot*(D(By)+1j*ty*V);by=-lin2(J,avg(Ty0-refy)[:,0])
        ty=ty+by@h.T;tu=tu+b@dual
        Ty=rot*(D(By)+1j*ty*V);Tu=rot*(D(Bu)+1j*tu*V)
        boundary=rot*D(Fyy)-self.x[:,:,3]
        yy=rot*(H(By,By)-H(Bu,Fyy)-1j*tu*D(Fyy)+2j*ty*D(By)+(1j*tyy-ty*ty)*V)-refyy
        byy=-lin2(J,avg(yy)[:,0]);yy+=1j*T*(byy@h.T)
        # The boundary term here comes from integrating D(F_uyy,H_uyy) by parts.
        refX=self.x[:,:,0]+j*rim[:,0];refY=self.x[:,:,1]+jy*rim[:,0];refYY=self.x[:,:,3]+jyy*rim[:,0]
        horizontal=np.stack((refX+primitive(T-ref),refY+primitive(Ty-refy),T,
                    refYY+boundary-avg(boundary)+primitive(yy),Ty,Tu),axis=2)
        zz=self.z+np.stack((hz,hy,hu,hyy,hyu,huu),axis=2)
        xyz=np.stack((horizontal.real,horizontal.imag,zz),axis=-1)
        north=self.y>=eta
        if north.any():
            xyz[north]=self.base[north].copy();xyz[north,:,0,2]+=t*p[3]
        if self.y[0]==0.:
            expect=self.base[0].copy();expect[:,[0,2,5],0]+=rim.real;expect[:,[0,2,5],1]+=rim.imag
            seam=float(abs(xyz[0]-expect).max())
            if seam>3e-8:raise ValueError(('nonmatching actual cylinder jets',seam))
        else:seam=0.
        return normalized(self.w,xyz.reshape(-1,6,3)),dict(closure=err,min_jac=minsv,seam=seam,max_b=float(abs(b).max()))
    def prices(self,t,p,feet):
        X,stats=self.physical(t,p);T=self.L@X[:,1:3];rel=np.linalg.eigvalsh(T@T.transpose(0,2,1))-1
        a,q,k=price(np.stack((self.initial,X)),R,feet)
        j=int(np.argmax(k[-1]));e=abs(rel).max(axis=1);ix=int(np.argmax(e))
        N=np.cross(X[:,1],X[:,2]);N/=np.linalg.norm(N,axis=1)[:,None]
        support=abs(np.einsum('ni,ni->n',X[:,0],N));mir=X[:,0,2]-R*abs(N[:,2])
        ang=abs(np.einsum('ni,ni->n',X[:,2],X[:,2])/self.g0[:,1,1]-1)
        stats.update(time=float(t),gram=float(e[ix]),focal=float(k[-1,j]),angular=float(ang.max()),support=float(support.min()),mirror=float(mir.min()),
                     gram_hot=[self.Y.ravel()[ix],self.U.ravel()[ix]],focal_hot=[self.Y.ravel()[j],self.U.ravel()[j]])
        if feet:
            stats.update(ordinary=float(max(v[0] for v in a['held_ordinary_and_opposite'])),opposite=float(min(v[1] for v in a['held_ordinary_and_opposite'])))
        return stats,np.r_[rel[:,0],-rel[:,0],rel[:,1],-rel[:,1]],k[-1]

def rates(a):return max(z['gram'] for z in a)+3*max(0.,max(z['focal'] for z in a)-.99)+2*max(0.,R-min(z['support'] for z in a))+2*max(0.,-min(z['mirror'] for z in a))
def trial(B,ts,p,feet=False):return [B.prices(float(t),p,feet)[0] for t in ts]

def newstep(B,ts,p):
    rows=[];rhs=[]
    for t in ts:
        _,g,k=B.prices(float(t),p,False);ii=np.argsort(g)[-23:];jj=np.argsort(k)[-24:]
        base=np.r_[g[ii],k[jj]];Ds=[]
        for j in range(len(p)):
            dx=np.zeros_like(p);dx[j]=3e-5
            _,g1,k1=B.prices(float(t),p+dx,False);_,g2,k2=B.prices(float(t),p-dx,False)
            Ds.append(np.r_[(g1[ii]-g2[ii]),(k1[jj]-k2[jj])]/(2*dx[j]))
        A=np.zeros((len(base),len(p)+2));A[:,:len(p)]=np.stack(Ds,axis=1)
        A[:len(ii),-2]=-1;A[len(ii):,-1]=-1;rows.append(A);rhs.append(-base)
    lim=np.array([.33,.13,.075,.13,.08,.054,.026]);lp=linprog(np.r_[np.zeros(len(p)),1.,3.],A_ub=np.vstack(rows),b_ub=np.concatenate(rhs),
             bounds=list(zip(-lim,lim))+[(0,None),(.975,None)],method='highs')
    return lp.x[:-2] if lp.success else None
def independent(W,rim,p,n):
    h=5e-5;y=.417123;Y=np.array([y-h,y-h/2,y,y+h/2,y+h]);B=Disk(W,rim,Y,n)
    X=raw(B.w,B.physical(.68,p)[0]).reshape(5,n,6,3);ret=[]
    for v,i,j in ((h,0,4),(h/2,1,3)):
        first=(X[j,:,0]-X[i,:,0])/(2*v);second=(X[j,:,0]+X[i,:,0]-2*X[2,:,0])/v**2
        ret.append([float(np.max(abs(first-X[2,:,1])/(1+abs(first)))),float(np.max(abs(second-X[2,:,3])/(1+abs(second))))])
    return ret

def main(root,aux,out):
    W=Initial(root);f,=aux.rglob('changed-true-terminal-waist-on-the-same-114-initial-sphere.json')
    accepted=json.loads(f.read_text())['selected'];rim=FromInitialWaist(W,accepted['params'])
    base_run,=aux.rglob('true-latitude-length-and-clock-on-the-full-new-waist-sphere.json')
    old=json.loads(base_run.read_text())
    if old['selected_waist']['params']!=accepted['params'] or old['independent'][-1]['1.0']['focus']<6.8:
        raise ValueError('wrong physical changed-waist parent')
    active=rim.terminal.weights>0;rim.terminal.angles=rim.terminal.angles[active];rim.terminal.weights=rim.terminal.weights[active]
    out.mkdir(exist_ok=True);name=out/'closed-physical-angular-tangents-and-free-height-on-the-actual-changed-macro-waist.json'
    info=dict(input=accepted['params'],steps=[],trials=[])
    def save():name.write_text(json.dumps(info))
    ys=np.unique(np.r_[0.,.012,.055,.89,.965,.9999998,(np.arange(23)+.457)/23])
    B=Disk(W,rim,ys,97);H=Disk(W,rim,np.unique(np.r_[0.,.014,.059,.911,.978,.9999997,(np.arange(33)+.731)/33]),193)
    ts=(.25,.5,.75,1.);held=np.linspace(0.,1.,13);p=np.zeros(7)
    probe=np.array([.1,.041,-.025,-.064,.015,-.011,.006])
    info['independent_derivatives']={n:independent(W,rim,probe,n) for n in (129,513)}
    print('DIRECT DERIVATIVES OF THE HEIGHT AND ANGULAR TANGENT PRIMITIVE',info['independent_derivatives'],flush=True);save()
    original=trial(H,held,p,True);info['base']=original;info['actual_parameters']=p.tolist();save()
    print('INDEPENDENT FULL CHANGED RIM WITH CORRECT ANGULAR LENGTH AND CLOSURE',original,flush=True)
    score=rates(original)+2*max(0.,max(r['ordinary'] for r in original)-1,1-min(r['opposite'] for r in original))
    for it in range(13):
        try:d=newstep(B,ts,p)
        except (ValueError,np.linalg.LinAlgError):break
        if d is None:break
        ranked=[]
        for a in (1.,.5,.25,.1):
            x=p+a*d
            try:s=trial(B,ts,x)
            except (ValueError,np.linalg.LinAlgError):continue
            ranked.append((rates(s),x,a))
        chosen=False
        for _,x,a in sorted(ranked,key=lambda z:z[0])[:3]:
            try:rows=trial(H,held,x,True)
            except (ValueError,np.linalg.LinAlgError):continue
            score1=rates(rows)+2*max(0.,max(r['ordinary'] for r in rows)-1,1-min(r['opposite'] for r in rows))
            info['trials'].append([it,a,x.tolist(),score1]);save()
            if score1>=score-1e-6:continue
            p=x;score=score1;info['steps'].append(dict(it=it,a=a,p=p.tolist(),rows=rows,score=score));info['actual_parameters']=p.tolist();save()
            print('ACTUAL ANGULAR TANGENT AND HEIGHT WORLD STEP',it,a,p.tolist(),score,rows[-1],flush=True);chosen=True;break
        if not chosen:break
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))

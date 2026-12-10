"""Solve the squared-radius equation on an attained cap and integrate its actual periodic Cartesian position."""
from pathlib import Path
from types import SimpleNamespace
import sys
import json
import numpy as np
from scipy.interpolate import make_interp_spline
from scipy.spatial.transform import Rotation
from r940_fit_the_single_squared_radius_of_the_fixed_sphere_with_true_signed_focal_cones_and_the_finite_gauss_polynomial import Metric,Disk,proposal,square_jet,sym
from r940_repair_the_entire_real_macro_cap_by_equator_fixed_gauss_supports_with_both_signed_radius_pencils_and_one_registered_initial_metric import Parent,report,price,R,raw,normalized,oriented
from r940_advance_the_actual_macro_clock_from_a_saved_partial_waist_preparation_with_every_rejected_curvature_foot_in_the_next_cone import Bank,distinct

class World:
    def __init__(self,root,aux):
        self.M=Parent(root,aux);s=report(aux,'equator-fixed-supports-on-the-complete-macro-sphere-and-signed-ray-metric.json')
        if abs(float(s['input_q'])-self.M.start)>1e-13:raise ValueError('wrong signed world')
        if s['steps']:
            last=s['steps'][-1];self.q=float(last['q']);self.c=np.asarray(last['coeff'])
        elif s['initial']['focus']<1 and s['initial']['ordinary']<1.000003 and s['initial']['opposite']>.999997:
            self.q=self.M.start;self.c=np.zeros(self.M.fields.n)
        else:raise ValueError('no independently admitted support branch')
        self.t=self.q-self.M.start;self.disc=Disk(6);self.hot=distinct(self.M.contacts,19)
    def world(self,y,u):
        data=self.M.field(np.asarray(y),np.asarray(u),self.t)
        if not np.any(self.c):return data
        a,x,h=self.M.embedded(np.asarray(y),np.asarray(u),self.t,self.c,data);return a,x,data[2]
    def pack(self,y,u):
        a,x,w=self.world(y,u);j=self.disc(y,u,w)
        return a,x,w,j

class Table:
    def __init__(self,W,n,m,h):
        b=Bank(W.M,n,m,h,W.hot);self.y=b.y;self.u=b.u;self.pole=b.pole
        self.initial,self.X,self.w,self.loads=W.pack(self.y,self.u);self.metric=Metric(self.initial)
        H,v,D,p,f=self.metric.price(self.X,None,None)
        self.scale=1+abs(self.metric.K)*abs(p)+np.linalg.norm(D,axis=(1,2))**2
    def evaluate(self,c):
        _,_,D,p,R0=self.metric.price(self.X,self.loads,c);return abs(R0)/self.scale,R*np.max(abs(np.linalg.eigvalsh(D)),axis=1)/np.sqrt(np.maximum(p,1e-20)),p
    def picks(self,c,n=30):
        a,b,p=self.evaluate(c);return set(np.argsort(a)[-n:])|set(np.argsort(b)[-n:])|set(np.argsort(p)[:5])
    def summary(self,c):
        a,b,p=self.evaluate(c);return [float(a.max()),float(b.max()),float(p.min())]

def flat_spin(w):
    # w is the three independent entries (omega, eta, zeta) of U^T U_y.
    return np.column_stack((w[:,2],-w[:,1],w[:,0]))

def frame_field(W,nr,nu,cc):
    nodes=np.linspace(0.,.965,nr+1);h=nodes[1];us=np.arange(nu)*2*np.pi/nu
    y,u=np.meshgrid((nodes[1:]+nodes[:-1])/2,us,indexing='ij')
    A,X,w,J=W.pack(y.ravel(),u.ravel());A=raw(w,A);X=raw(w,X);J=raw(w,J);metric=Metric(A)
    T=A[:,2];length=np.linalg.norm(T,axis=1);T=T/length[:,None];V0=A[:,1];N=np.cross(T,V0);N/=np.linalg.norm(N,axis=1)[:,None]
    N*=np.where((N*A[:,0]).sum(axis=1)>0,1.,-1.)[:,None];V=np.cross(N,T)
    a=(A[:,1]*T).sum(axis=1);b=(A[:,1]*V).sum(axis=1);omega=(A[:,4]*V).sum(axis=1)/length
    if np.min(abs(b))<1e-9:raise ValueError('singular radial coframe')
    T0,F0,_=W.world(np.zeros(nu),us);n0,_,_=oriented(F0);t=F0[:,2]/np.linalg.norm(F0[:,2],axis=1)[:,None]
    initial=np.stack((t,np.cross(n0,t),n0),axis=-1);out=[];diagnostics=[]
    inv=np.linalg.inv(metric.L)
    for c in cc:
        hh,v,D,p,res=metric.price(X,J,c)
        if min(p)<=0:out.append(None);diagnostics.append(dict(min_p2=float(min(p))));continue
        II=(inv@D@inv.transpose(0,2,1))/np.sqrt(p)[:,None,None];eta=II[:,0,1]/length;zeta=(II[:,0,0]-a*eta)/b
        w3=flat_spin(np.column_stack((omega,eta,zeta))).reshape(nr,nu,3)
        U=initial.copy();pos=F0[:,0].copy();rows=[pos.copy()]
        for i in range(nr):
            half=Rotation.from_rotvec(.5*h*w3[i]).as_matrix();mid=U@half
            pos+=h*(a.reshape(nr,nu)[i,:,None]*mid[:,:,0]+b.reshape(nr,nu)[i,:,None]*mid[:,:,1])
            U=mid@half;rows.append(pos.copy())
        out.append(np.stack(rows))
        speed=np.linalg.norm(A[:,1],axis=1).reshape(nr,nu)
        omega_abs=(length*abs(b)*abs(res)/p*np.sqrt(2*hh/p)).reshape(nr,nu)
        component=np.sqrt(1+(a/b)**2).reshape(nr,nu)/length.reshape(nr,nu)
        first=np.zeros(nu);second=np.zeros(nu);relative=0.
        for j in range(nr):
            second+=speed[j]*h*(first+.5*h*omega_abs[j])
            first+=h*omega_abs[j];aa=second*component[j];relative=max(relative,float(max(2*aa+aa*aa)))
        diagnostics.append(dict(raw_scalar_residual=float(max(abs(res))),minimum_support=float(np.sqrt(min(p))),
                   midpoint_first=float(first.max()),midpoint_second=float(second.max()),
                   midpoint_relative_interior_term=float(relative)))
    return nodes,us,out,diagnostics

def cutoff(y,a,b):
    x=np.clip((y-a)/(b-a),0.,1.);f=x**3*(10+x*(-15+6*x))
    d=30*x*x*(1-x)**2/(b-a);dd=60*x*(1-x)*(1-2*x)/(b-a)**2
    return f,d,dd

class Position:
    def __init__(self,nodes,data):
        self.n=data.shape[1];self.k=np.fft.fftfreq(self.n,d=1/self.n);coef=np.fft.fft(data,axis=1)/self.n
        self.nodes=nodes;self.coef=coef;self.f=make_interp_spline(nodes,coef,k=5)
    def six(self,y,u,w):
        y=np.asarray(y);x=np.clip(y,self.nodes[0],self.nodes[-1]);A,B,C=cutoff(y,0.,.024);a,b,c=cutoff(y,.80,.965)
        weight=A*(1-a);dweight=B*(1-a)-A*b;ddweight=C*(1-a)-2*B*b-A*c
        Z=np.exp(1j*u[:,None]*self.k);parts=[]
        for d in range(3):
            coeff=self.f(x,nu=d)
            parts.append(np.stack([np.einsum('nka,nk->na',coeff,Z*(1j*self.k)**j).real for j in range(3-d)],1))
        u0,u1,u2=parts;p,du,duu=u0[:,0],u0[:,1],u0[:,2];dy,dyu=u1[:,0],u1[:,1];dyy=u2[:,0]
        w0=weight[:,None];w1=dweight[:,None];w2=ddweight[:,None]
        return normalized(w,np.stack((w0*p,w0*dy+w1*p,w0*du,w0*dyy+2*w1*dy+w2*p,w0*dyu+w1*du,w0*duu),axis=1))

def phys(A,X,R0,pole,balls=False):
    s,e,f=price(np.stack((A,X)),R0,balls)
    n=np.cross(X[:,1],X[:,2]);n/=np.linalg.norm(n,axis=1)[:,None]
    q=dict(g=float(max(s['peak'],pole)),focus=float(max(s['focal'])),support=float(min(s['support'])),mirror=float(min(X[:,0,2]-R0*abs(n[:,2]))))
    if balls:q.update(ordinary=float(max(v[0] for v in s['held_ordinary_and_opposite'])),opposite=float(min(v[1] for v in s['held_ordinary_and_opposite'])))
    return q,int(f[-1].argmax())

def track(W,P,a,y,u):
    best=0.
    for st in (.009,.003,.0009,.00022):
        yy=np.unique(np.clip(np.r_[y+st*np.arange(-1,2),np.floor(512*y)/512,np.ceil(512*y)/512],0.,1-4e-7));uu=u+st*4*np.arange(-1,2)
        yb,ub=np.meshgrid(yy,uu);ys=yb.ravel();us=ub.ravel();A,X,w=W.world(ys,us);X=X+a*P.six(ys,us,w)
        f=price(np.stack((A,X)),R)[-1][-1];j=int(f.argmax())
        if f[j]>best:best,y,u=float(f[j]),float(ys[j]),float(us[j])
    return [best,y,u]

def main(root,aux,out):
    out.mkdir(exist_ok=True);M=World(root,aux);W=Table(M,18,29,.267);H=Table(M,30,47,.623)
    c=np.zeros(M.disc.n);seq=[c.copy()];hist=[];sets=[x.picks(c,18) for x in (W,H)];trust=.0013
    sample=np.unique(np.linspace(0,len(H.y)-1,135,dtype=int));selftest=Metric(H.initial[sample])
    tests=[selftest.translation_test(H.initial[sample])]
    for k in range(3):
        A=H.initial[sample].copy();A[:,0,k]+=.21;tests.append(selftest.translation_test(A))
    load=H.loads[sample];Xtest=H.X[sample];dch=np.random.default_rng(931).normal(size=len(c))*.00021
    hh,v,D,p,f=selftest.price(Xtest,load,c);L,A,S=selftest.intrinsic(load);E=S@dch;dv=A@dch
    da=L@dch;line=D[:,1,1]*E[:,0,0]+D[:,0,0]*E[:,1,1]-2*D[:,0,1]*E[:,0,1]-2*selftest.K*(da-(v*dv).sum(axis=1))
    q=np.linalg.det(E)+selftest.K*(dv*dv).sum(axis=1)
    g=selftest.price(Xtest,load,dch)[-1];tests.append(float(np.max(abs(f+line+q-g)/(1+abs(f)+abs(g)))))
    if max(tests)>5e-8:raise ArithmeticError(('intrinsic scalar initial world self and translation audit',tests))
    def score(z):
        rules=[B.summary(z) for B in (W,H)]
        return max(a[0]+4*max(0.,a[1]-.998)+4*max(0.,R*R-a[2]) for a in rules)
    print('COMPLETE SCALAR GAUSS ON ACTUAL CAP AND ITS EXACT TRANSLATION GAUGES',M.q,tests,W.summary(c),H.summary(c),flush=True)
    for i in range(12):
        step=proposal((W,H),sets,c,R,trust,.00012)
        if step is None:trust*=.55;continue
        good=None;rate=score(c)
        for l in range(7):
            z=c+2.**-l*step;val=score(z)
            for B,S in zip((W,H),sets):S.update(B.picks(z,4))
            if val<rate-2e-9 and (good is None or val<good[0]):good=val,z,l
        if good:
            _,c,l=good;seq.append(c.copy());trust=min(.008,trust*1.25)
            np.savez_compressed(out/'actual-scalar-cap-fields.npz',coeff=np.stack(seq),q=M.q,initial_source='114')
            hist.append([i,l,W.summary(c),H.summary(c)]);print('FINITE GAUSS STEP ON ONE REAL MATERIAL SPHERE',hist[-1],flush=True)
        else:trust*=.55
        if trust<8e-6:break
    B=Table(M,47,73,.439);order=sorted(range(1,len(seq)),key=lambda i:B.summary(seq[i])[0])[:2];ids=[0]+order
    n,u,rows,bridge=frame_field(M,100,59,[seq[i] for i in ids]);save=dict(q=M.q,tests=tests,midpoint_bridge_interior_only=bridge,scalar=hist,held=[[i,B.summary(seq[i])] for i in ids],world=[])
    file=out/'squared-radius-fixed-metric-and-whole-cartesian-frame-reconstruction.json';file.write_text(json.dumps(save))
    if rows[0] is None:return
    A=B.initial;X=B.X;orig=phys(A,X,R,B.pole,True)[0]
    y0,u0=np.meshgrid(n,u,indexing='ij');_,Yref,_=M.world(y0.ravel(),u0.ravel());Yref=Yref[:,0].reshape(rows[0].shape)
    for j,i in enumerate(ids):
        if rows[j] is None:continue
        for kind,delta in [('direct',rows[j]-Yref)]+([('increment',rows[j]-rows[0])] if j else []):
            P=Position(n,delta);D=P.six(B.y,B.u,B.w)
            for amp in (1.,.5,.25,.125,.0625,.03125):
                st,foot=phys(A,X+amp*D,R,B.pole,True);st.update(kind=kind,i=i,amplitude=amp)
                st['tracked']=track(M,P,amp,float(B.y[foot]),float(B.u[foot]));st['focus']=max(st['focus'],st['tracked'][0])
                st['ready']=bool(st['g']<orig['g']-3e-8 and st['focus']<1 and st['mirror']>=0 and st['ordinary']<1.000003 and st['opposite']>.999997 and st['support']>R)
                save['world'].append(st);file.write_text(json.dumps(save));print('PHYSICAL RECONSTRUCTED CLOSED CAP',st,flush=True)
                if st['ready']:
                    path=[]
                    for a in np.linspace(0.,amp,9):
                        b,jj=phys(A,X+a*D,R,B.pole,True);hit=track(M,P,a,float(B.y[jj]),float(B.u[jj]));b['focus']=max(b['focus'],hit[0]);path.append(b)
                        if b['focus']>=1 or b['ordinary']>=1.000003 or b['opposite']<=.999997 or b['support']<=R or b['mirror']<0:break
                    st['path']=path;file.write_text(json.dumps(save))
                    if len(path)==9 and path[-1]['focus']<1 and path[-1]['ordinary']<1.000003 and path[-1]['opposite']>.999997 and path[-1]['support']>R and path[-1]['mirror']>=0:
                        old=save.get('selected')
                        if old is None or st['g']<old['g']:
                            save['selected']=dict(i=i,kind=kind,amplitude=amp,g=st['g']);np.savez_compressed(out/'selected-genuine-cartesian-scalar-frame-cap.npz',nodes=n,coefficients=P.coef,amplitude=amp,q=M.q,scalar=seq[i],kind=kind)
                    file.write_text(json.dumps(save))
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))

"""Integrable spatial ring deformations preserving angular length on the attained marked disk."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from r940_fit_the_two_horizontal_connection_components_and_integrate_the_free_latitude_centers_on_the_actual_closed_tangent_macro_cap import (
    Initial, Moving, TAU, ETA, R, DIM, clock, rates, raw, normalized)
from r940_release_the_entire_positive_terminal_waist_curvature_radius_at_fixed_width_perimeter_and_two_true_macro_marks import (
    Ellipses, NewRim, shape)

FREQ = (1,2,3,4,6,8)
MODES = [(k,j) for k in FREQ for j in (0,1)]
NR = 7
NF = NR*len(MODES)
NS = (NF+NR)*3
EYE = np.eye(3)

def dot(a,b):
    return np.sum(a*b,axis=-1,keepdims=True)

def magnitude(a):
    return np.linalg.norm(a,axis=-1,keepdims=True)

def projected(n,v):
    return v-n*dot(n,v)

def outer(a,b):
    return a[..., :,None]*b[..., None,:]

def primitive(f):
    n=f.shape[1];k=np.fft.fftfreq(n)*n
    z=np.fft.fft(f,axis=1);z[:,0]=0.
    z[:,1:]/=(1j*k[1:]).reshape((1,n-1)+(1,)*(f.ndim-2))
    return np.fft.ifft(z,axis=1).real

class Tangent:
    def __init__(self,Q,U):
        self.L=magnitude(Q)
        if np.any(self.L<=1e-14):raise ValueError('degenerate angular tangent')
        self.e=Q/self.L;h=self.e+U;self.d=magnitude(h)
        if np.any(self.d<.02):raise ValueError('singular spatial angular normalization')
        self.n=h/self.d;self.Phi=self.L*self.n
        self.J=(self.L/self.d)[...,None]*(EYE-outer(self.n,self.n))

    def first(self,q,u):
        l=dot(self.e,q);e=projected(self.e,q)/self.L
        h=e+u;m=projected(self.n,h)/self.d
        return l,e,h,m,l*self.n+self.L*m

    def D(self,q,u):
        return self.first(q,u)[-1]

    def H(self,q,u,v,w):
        l,e,h,m,_=self.first(q,u)
        ll,ee,hh,mm,_=self.first(v,w)
        l2=dot(q,ee)
        e2=-(l*ee+ll*e+self.e*l2)/self.L
        n2=(projected(self.n,e2)-dot(self.n,h)*mm-dot(self.n,hh)*m-self.n*dot(h,mm))/self.d
        return l2*self.n+l*mm+ll*m+self.L*n2

    def Jy(self,q,u):
        l,e,h,m,_=self.first(q,u)
        return ((l/self.L-dot(self.n,h)/self.d)[...,None]*self.J
                -(self.L/self.d)[...,None]*(outer(m,self.n)+outer(self.n,m)))

def matvec(A,x):
    return np.einsum('...ij,...j->...i',A,x)

def centers(A,rhs):
    return np.linalg.solve(A,rhs[:,:,None])[:,:,0][:,None,:]

def radial(y):
    n=NR+6;knots=np.r_[np.zeros(6),np.linspace(0.,1.,n-4)[1:-1],np.ones(6)]
    B=BSpline(knots,np.eye(n)[:,3:-3],5,axis=0)
    t=np.minimum(y/ETA,1.);on=(y<ETA)[:,None]
    return (B(t)*on,B.derivative()(t)*on/ETA,B.derivative(2)(t)*on/ETA**2,
            ETA*(B.antiderivative()(t)-B.antiderivative()(0.)))

class Spatial(Moving):
    def __init__(self,W,rim,y,n,old,parameters):
        super().__init__(W,rim,y,n)
        self.set=old.copy();self.pp=parameters.copy();self.ctrl=np.zeros(2*NS);self.cache={};self.canonical_cache={}
        br,bry,bryy,integ=radial(y);self.centers=[integ,br,bry]
        tr=np.stack([np.sin(k*self.u) if j else np.cos(k*self.u) for k,j in MODES],axis=1)
        tu=np.stack([k*np.cos(k*self.u) if j else -k*np.sin(k*self.u) for k,j in MODES],axis=1)
        def tensor(a,b):
            return np.einsum('yi,uj->yuij',a,b).reshape(len(y),n,NF)
        self.basis=[tensor(br,tr),tensor(bry,tr),tensor(bryy,tr),tensor(br,tu)]

    def oldworld(self,t):
        if t not in self.cache:
            result,stats=super().physical(t,self.pp)
            self.canonical_cache[t]=result
            self.cache[t]=(raw(self.w,result).reshape(self.base.shape),stats)
        return self.cache[t]

    def physical(self,t,p):
        if t==0:
            self.data=None
            return self.initial,dict(closure=0.,min_jac=1.,seam=0.,max_b=0.)
        X,oldstats=self.oldworld(t);Q=X[:,:,2];Qy=X[:,:,4];Qu=X[:,:,5];Xyy=X[:,:,3]
        state=(clock(t)@self.ctrl.reshape(2,NS)).reshape(-1,3)
        U,Uy,Uyy,Uu=(m@state[:NF] for m in self.basis)
        C,Cy,Cyy=(m@state[NF:] for m in self.centers)
        b=np.zeros((len(self.y),1,3))
        for _ in range(12):
            g=Tangent(Q,U-b);err=(g.Phi-Q).mean(axis=1);s=g.L.mean(axis=1)
            val=magnitude(err)/s
            if np.max(val)<2e-13:break
            J=g.J.mean(axis=1);db=centers(J,err);chosen=np.zeros(len(self.y),bool)
            nextb=b.copy()
            for step in (1.,.5,.25,.125,.0625):
                test=b+step*db;gg=Tangent(Q,U-test);v=magnitude((gg.Phi-Q).mean(axis=1))/s
                ok=(v[:,0]<val[:,0])&(~chosen);nextb[ok]=test[ok];chosen|=ok
                if np.all(chosen|(val[:,0]<2e-13)):break
            if not chosen.any():break
            b=nextb
        g=Tangent(Q,U-b);J=g.J.mean(axis=1)
        err=float(np.max(magnitude((g.Phi-Q).mean(axis=1))/g.L.mean(axis=1)))
        sv=float(np.min(np.linalg.eigvalsh(J)[:,0]/g.L.mean(axis=1)[:,0]))
        if err>2e-10 or sv<.001:raise ValueError(('spatial closure or its Jacobian',err,sv))
        by=centers(J,(g.D(Qy,Uy)-Qy).mean(axis=1));uy=Uy-by
        T=g.Phi;Ty=g.D(Qy,uy);Tu=g.D(Qu,Uu)
        zero=np.zeros_like(Q);end=g.D(Xyy,zero)-Xyy
        rem=g.H(Qy,uy,Qy,uy)-g.H(Qu,Uu,Xyy,zero)+g.D(zero,Uyy)
        byy=centers(J,rem.mean(axis=1));yy=rem-matvec(g.J,np.broadcast_to(byy,Q.shape))
        Z=X.copy()
        Z[:,:,0]+=C[:,None,:]+primitive(T-Q)
        Z[:,:,1]+=Cy[:,None,:]+primitive(Ty-Qy)
        Z[:,:,2]=T
        Z[:,:,3]+=Cyy[:,None,:]+end-end.mean(axis=1,keepdims=True)+primitive(yy)
        Z[:,:,4]=Ty;Z[:,:,5]=Tu
        # These rows define the literal original patch plus its constant translation.
        # Copy it before comparing near-pole polar jets, whose raw second derivatives grow without bound.
        if not np.any(state):
            Z=X.copy()
        else:
            fixed=(self.y>=ETA)|(self.y==0.)
            Z[fixed]=X[fixed]
            Z[fixed,:,0]+=C[fixed,None,:]
        local=0.
        if self.y[0]==0.:
            local=float(np.max(abs(Z[0]-X[0])))
            if local>3e-8:raise ValueError(('waist two-jet',local))
        self.data=(Z,g,J,g.Jy(Qy,uy))
        stats=dict(oldstats);stats.update(spatial_closure=err,spatial_jacobian=sv,spatial_seam=local)
        if not np.any(state):
            return self.canonical_cache[t],stats
        output=normalized(self.w,Z.reshape(-1,6,3))
        fixed=np.repeat((self.y>=ETA)|(self.y==0.),len(self.u))
        output[fixed]=self.canonical_cache[t][fixed]
        # A physical translation changes only the literal position in either jet convention.
        output[fixed,0]+=np.repeat(C,len(self.u),axis=0)[fixed]
        return output,stats

    def linear(self,t):
        X,stats=self.physical(t,self.pp);Z,g,J,Jy=self.data;yy,uu=self.Y.shape
        G0=self.base[:,:,1:3]@self.base[:,:,1:3].swapaxes(-1,-2)
        ell=np.sqrt(G0[:,:,1,1,None]);mix=G0[:,:,0,1,None]/ell**2
        sd=np.sqrt(G0[:,:,0,0,None]-mix**2*ell**2)
        T=Z[:,:,2]/ell;Y=(Z[:,:,1]-mix*Z[:,:,2])/sd
        e1=dot(T,Y)[:,:,0];e2=dot(Y,Y)[:,:,0]-1.
        mag=np.hypot(e1,e2/2)+abs(e2)/2
        ids=np.unique(np.r_[np.arange(0,yy*uu,5),np.argsort(mag.ravel())[-270:]])
        A1=np.zeros((len(ids),NS));A2=np.zeros_like(A1)
        v,vy=self.basis[:2]
        # For each block of scalar shape functions, solve the three exact differentiated closure equations.
        for k in range(0,NF,12):
            sl=slice(k,min(NF,k+12));B=v[:,:,sl];By=vy[:,:,sl]
            for a in range(3):
                JA=g.J[:,:,:,a,None];Jya=Jy[:,:,:,a,None]
                b=np.linalg.solve(J,(JA*B[:,:,None,:]).mean(axis=1))
                du=JA*B[:,:,None,:]-np.einsum('yuij,yjc->yuic',g.J,b)
                dyu=(Jya*B[:,:,None,:]+JA*By[:,:,None,:]-np.einsum('yuij,yjc->yuic',Jy,b))
                by=np.linalg.solve(J,dyu.mean(axis=1))
                dy=primitive(dyu-np.einsum('yuij,yjc->yuic',g.J,by))
                dr=(dy-mix[...,None]*du)/sd[...,None]
                d1=((Y[...,None]*du/ell[...,None]+T[...,None]*dr).sum(axis=2)).reshape(yy*uu,-1)
                d2=(2*Y[...,None]*dr).sum(axis=2).reshape(yy*uu,-1)
                cols=3*np.arange(k,sl.stop)+a;A1[:,cols]=d1[ids];A2[:,cols]=d2[ids]
        for a in range(3):
            v=self.centers[1][:,None,:]/sd
            A1[:,3*NF+a::3]=(T[:,:,a,None]*v).reshape(yy*uu,-1)[ids]
            A2[:,3*NF+a::3]=(2*Y[:,:,a,None]*v).reshape(yy*uu,-1)[ids]
        E=np.r_[e1.ravel()[ids],e2.ravel()[ids]]
        A=np.vstack((A1,A2));wt=np.sqrt(.2+mag.ravel()[ids]/max(float(mag.max()),1e-6))
        A*=np.tile(wt,2)[:,None];E*=np.tile(wt,2)
        self.finite_linear_rows=(ids,wt)
        return A,E,stats

def assess_world(B,times,x,feet):
    B.ctrl=np.array(x);rows=[B.prices(float(t),B.pp,feet)[0] for t in times]
    score=rates(rows)
    if feet:
        score+=2*max(0.,max(v['ordinary'] for v in rows)-1.,1.-min(v['opposite'] for v in rows))
    return score,rows

def adjusted(B,times):
    n=2*NS;M=np.zeros((n,n));b=np.zeros(n)
    for t in times:
        A,e,_=B.linear(t);x=clock(t);Z=np.hstack([w*A for w in x])
        M+=Z.T@Z;b-=Z.T@e
    d=np.maximum(np.sqrt(np.maximum(np.diag(M),0.)),.015)
    P=M/d[:,None]/d[None,:]
    v=np.linalg.solve(P+.045*np.eye(len(d)),b/d)/d
    v=v.reshape(2,NF+NR,3)
    # Each block has its own physical trust size, so a small center or height can enter alongside an angular turn.
    raw=[]
    for frame in range(2):
        for axis in range(3):
            for bank in (0,1,2):
                z=np.zeros_like(v)
                if bank==2:
                    z[frame,NF:,axis]=v[frame,NF:,axis]
                else:
                    mask=np.tile([int(k<=3)==(bank==0) for k,j in MODES],NR)
                    z[frame,:NF,axis][mask]=v[frame,:NF,axis][mask]
                mx=np.max(np.abs(z))
                if mx>1e-10:raw.append(z.ravel()*min(1.,(.22 if bank==2 else .39)/mx))
    joint=v.copy()
    for ix in range(2):
        z=joint[ix,:NF].reshape(NR,len(MODES),3)
        # Cap the actual tangent displacement bound for the joint trial.
        it=max(1.,np.max(magnitude(z).sum(axis=1))/.35);z/=it
        m=joint[ix,NF:];m/=max(1.,np.max(magnitude(m))/.22)
    return np.stack(raw),joint.ravel()

def select(B,times,x,columns):
    mats=[];rhs=[];h=1e-4
    for t in times:
        B.ctrl=x;_,a,b=B.prices(t,B.pp,False)
        ia=np.argsort(a)[-42:];ib=np.argsort(b)[-40:];base=np.r_[a[ia],b[ib]]
        J=[]
        for v in columns:
            B.ctrl=x+h*v;_,ap,bp=B.prices(t,B.pp,False)
            B.ctrl=x-h*v;_,am,bm=B.prices(t,B.pp,False)
            J.append(np.r_[ap[ia]-am[ia],bp[ib]-bm[ib]]/(2*h))
        A=np.zeros((len(base),len(columns)+2));A[:,:len(columns)]=np.stack(J,axis=1)
        A[:len(ia),-2]=-1;A[len(ia):,-1]=-1
        mats.append(A);rhs.append(-base)
    B.ctrl=x
    sol=linprog(np.r_[np.zeros(len(columns)),1.,3.],A_ub=np.vstack(mats),b_ub=np.concatenate(rhs),
                bounds=[(-1.,1.)]*len(columns)+[(0,None),(.985,None)],method='highs')
    return sol.x[:-2]@columns if sol.success else None

def main(root,aux,out):
    W=Initial(root)
    def read(name):
        f,=aux.rglob(name);return json.loads(f.read_text())
    endpoint=read('changed-true-terminal-waist-on-the-same-114-initial-sphere.json')['selected']
    first=read('closed-physical-angular-tangents-and-free-height-on-the-actual-changed-macro-waist.json')
    connection=read('two-component-metric-connection-and-integrated-center-on-the-selected-actual-closed-tangent-world.json')
    radii=read('actual-positive-fejer-terminal-support-and-the-whole-registered-cap.json')
    params=first['actual_parameters'];old=np.array(connection['actual_controls'])
    if connection['parent']!=params or first['input']!=endpoint['params']:
        raise ValueError('inconsistent physical parent')
    term=Ellipses(W.p,endpoint['params'])
    mask=term.weights>0;term.weights=term.weights[mask];term.angles=term.angles[mask]
    if radii.get('selected') is not None:
        if radii['actual_height_parameters']!=params or radii['actual_connection_parameters']!=old.tolist():
            raise ValueError('terminal change belongs to a different cap')
        term=shape(W.p,term,radii['selected'])
    rim=NewRim(W,term);p=np.array(params);old=old.copy()
    def bank(n,m,shift,hot=()):
        y=np.unique(np.r_[0.,.014,.039,.84,.96,ETA,.9999996,(np.arange(n)+shift)/n,hot])
        return Spatial(W,rim,y,m,old,p)
    B=bank(19,83,.393);H=bank(39,201,.569)
    ts=(.25,.5,.75,1.);held=np.linspace(0.,1.,17);x=np.zeros(2*NS)
    out.mkdir(exist_ok=True);name=out/'integrated-spatial-unit-tangents-and-centers-on-the-current-macro-cap.json'
    rec=dict(waist=radii.get('selected'),turn=old.tolist(),actual_parameters=params,steps=[],trials=[],controls=x.tolist())
    def save():name.write_text(json.dumps(rec))
    # Independent FD at the same material coordinate and parameterized position.
    hx=4e-5;yc=.423716;ys=yc+hx*np.array([-1.,-.5,0.,.5,1.])
    probe=np.zeros_like(x);probe[3*(2*len(MODES)+1)+2]=.12;probe[3*(5*len(MODES)+2)]=-.16;probe[3*NF+6]=.07
    jet_checks=[]
    for n in (97,257):
        F=Spatial(W,rim,ys,n,old,p);F.ctrl=probe
        Z=raw(F.w,F.physical(.73,p)[0]).reshape(F.base.shape)
        jet_checks.append([n]+[[float(np.max(abs((Z[j,:,0]-Z[i,:,0])/(2*h)-Z[2,:,1])/(1+abs(Z[2,:,1])))),
                  float(np.max(abs((Z[j,:,0]+Z[i,:,0]-2*Z[2,:,0])/h**2-Z[2,:,3])/(1+abs(Z[2,:,3]))))]
                 for i,j,h in ((0,4,hx),(1,3,hx/2))])
    # Compare the analytic complete metric Jacobian with two independent nonlinear evaluations.
    def rowvals(B,t,x,ids,weight):
        B.ctrl=x
        Z=raw(B.w,B.physical(t,p)[0]).reshape(B.base.shape)
        G=B.base[:,:,1:3]@B.base[:,:,1:3].swapaxes(-1,-2)
        ell=np.sqrt(G[:,:,1,1,None]);mu=G[:,:,0,1,None]/ell**2
        sd=np.sqrt(G[:,:,0,0,None]-mu**2*ell**2)
        T=Z[:,:,2]/ell;Y=(Z[:,:,1]-mu*Z[:,:,2])/sd
        return np.tile(weight,2)*np.r_[dot(T,Y).ravel()[ids],(dot(Y,Y)-1).ravel()[ids]]
    B.ctrl=probe;A,e,_=B.linear(.73);ids,wt=B.finite_linear_rows
    direction=.1*np.sin(.827*np.arange(2*NS)+.031)
    predicted=A@(clock(.73)@direction.reshape(2,NS))
    h=2e-5
    measured=(rowvals(B,.73,probe+h*direction,ids,wt)-rowvals(B,.73,probe-h*direction,ids,wt))/(2*h)
    jerr=float(np.max(abs(predicted-measured))/(1.+np.max(abs(measured))))
    if jerr>1e-5:raise ArithmeticError(('physical full metric JVP failure',jerr))
    B.ctrl=x
    base,_=H.oldworld(1.);H.ctrl=x;test,st=H.physical(1.,p)
    if not np.array_equal(test,H.canonical_cache[1.]):
        raise ArithmeticError('zero controls changed the recovered normalized parent jets')
    identity=float(np.max(np.abs(raw(H.w,test).reshape(base.shape)-base)))
    if identity>1e-7:raise ArithmeticError(('zero controls did not reproduce the actual complete cap',identity))
    score,rows=assess_world(H,held,x,True)
    rec.update(position_checks=jet_checks,metric_JVP_error=jerr,zero_control_recovery=identity,parent=rows);save()
    print('SPATIAL TANGENT CLOSURE ON THE RETAINED WHOLE MACRO CAP',identity,jet_checks,score,rows[-1],flush=True)
    best=x.copy();hot=[]
    for it in range(8):
        B.ctrl=best;columns,joint=adjusted(B,ts)
        lp=select(B,ts,best,columns)
        trial=[joint,columns.sum(axis=0)]+([] if lp is None else [lp])
        cand=[]
        for j,v in enumerate(trial):
            for f in (1.,.5,.25,.10):
                xx=best+f*v
                try:c,_=assess_world(B,ts,xx,False)
                except (ValueError,np.linalg.LinAlgError):continue
                cand.append((c,j,f,xx))
        yes=False
        for _,j,f,xx in sorted(cand,key=lambda e:e[0])[:5]:
            try:c,rows=assess_world(H,held,xx,True)
            except (ValueError,np.linalg.LinAlgError) as err:
                rec['trials'].append(dict(it=it,j=j,f=f,error=str(err)));save();continue
            rec['trials'].append(dict(it=it,j=j,f=f,score=c,terminal=rows[-1]));save()
            for w in sorted(rows,key=lambda w:max(w['focal'],w['gram']),reverse=True)[:3]:
                hot.extend([w['focal_hot'][0],w['gram_hot'][0]])
            if c>=score-1e-7:continue
            best=xx;score=c;rec['controls']=best.tolist()
            rec['steps'].append(dict(it=it,j=j,f=f,rows=rows));save();yes=True
            print('ACCEPTED INTEGRABLE TWO COMPONENT SPATIAL TANGENT STEP ON THE COMPLETE CAP',it,score,rows[-1],flush=True)
            break
        if not yes:break
        B=bank(19,83,.393,np.unique(hot))
    F=bank(53,293,.317,np.unique(hot));score,rows=assess_world(F,np.linspace(0,1,23),best,True)
    rec.update(held=rows,held_score=score);save()
    print('INDEPENDENT TWENTY THREE TIME SPATIAL TANGENT CAP PRICE',score,rows[-1],flush=True)

if __name__=='__main__':
    main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))

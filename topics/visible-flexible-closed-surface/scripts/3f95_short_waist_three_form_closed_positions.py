"""Develop the complete three-form lower meridian, join its free equators, and evaluate the six physical charts."""
import argparse,hashlib,importlib.util,json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BPoly,CubicSpline

sp=importlib.util.spec_from_file_location('three',Path(__file__).with_name('3f95_short_waist_three_form_meridian.py'))
H=importlib.util.module_from_spec(sp);sp.loader.exec_module(H)


class Arc:
    def __init__(self,body):
        self.body=body;self.prefix=[];acc=0.
        self.g,self.w=np.polynomial.legendre.leggauss(12)
        self.tables=[]
        for j in (3,4,5):
            edges=np.unique(np.r_[np.linspace(0,1,257),.045,.955,1/6,5/6])
            self.prefix.append(acc)
            widths=self.integral(j,edges[:-1],edges[1:])
            sums=np.r_[0,np.cumsum(widths)]
            self.tables.append((edges,sums));acc+=sums[-1]
        self.length=acc

    def integral(self,j,a,b):
        mid=(a+b)[:,None]/2;w=(b-a)[:,None]/2
        alpha=H.metric(self.body,j,(mid+w*self.g).ravel())[0].reshape(len(a),-1)
        return (w[:,0]*(alpha@self.w))

    def at(self,j,x):
        edges,sums=self.tables[j-3];k=np.clip(np.searchsorted(edges,x,side='right')-1,0,len(edges)-2)
        return self.prefix[j-3]+sums[k]+self.integral(j,edges[k],x)


class Whole:
    def __init__(self,body,shape,count,degree,stations,width,cut_archive=None,contact_width=.025):
        self.arc=Arc(body);self.body=body;self.n=count;self.degree=degree
        self.u=np.arange(count)*2*np.pi/count;self.ks=np.fft.fftfreq(count)*count
        self.keep=abs(self.ks)<=degree;self.fd=1j*self.ks
        self.digest=hashlib.sha256(shape.read_bytes()).hexdigest()
        with np.load(shape,allow_pickle=False) as f:
            x=f['x'];states=f['shape'];d=int(f['modes'])
            if H.C.F.R.sha(body.coeff)!=str(f['field']) or list(f['charts'])!=[3,4,5]:raise ValueError('input')
        self.orders=3*np.arange(1,d+1);self.cos=np.column_stack((np.ones(count),np.cos(np.outer(self.u,self.orders))))
        self.sin=np.sin(np.outer(self.u,self.orders));self.d=d
        # The second form may have a break in its coordinate derivatives across charts.
        charts=[CubicSpline(x[(x>=i)&(x<=i+1)]-i,states[(x>=i)&(x<=i+1)]) for i in range(3)]
        self.forms=charts
        outer=self.equator(states[-1],self.arc.body,5,1.,1)
        self.cut=1.;fixed=None;cut_curvature=None
        if cut_archive:
            with np.load(cut_archive,allow_pickle=False) as saved:
                self.cut=saved['v'][0];table=saved['coef'][0].copy()
            phases=np.exp(1j*np.outer(np.arange(len(table[0])),self.u));phases[1:]*=2
            k=np.arange(len(table[0]))
            def arcjet(a,b):
                return np.einsum('kc,ku->uc',table[a],phases*((1j*k)**b)[:,None]).real
            P=arcjet(0,0);V=arcjet(1,0);U=arcjet(0,1);A=arcjet(2,0);mix=arcjet(1,1)
            a,f,_,_,Ev=H.metric(body,5,[self.cut]);a=float(a[0]);f=float(f[0])
            fixed=table.copy();fixed[2]=(table[2]-float(Ev[0])/(2*a*a)*table[1])/(a*a);fixed[1]/=a
            e1=V/np.linalg.norm(V,axis=1)[:,None];N=np.cross(e1,U);N/=np.linalg.norm(N,axis=1)[:,None]
            e2=np.cross(N,e1);outer=np.stack((P,e1,e2,N),axis=1)
            init=charts[2](self.cut)
            cut_curvature=(np.sum(A*N,axis=1)/(a*a)-self.cos@init[2*d+1:],
                           np.sum(mix*N,axis=1)/(a*f)-self.sin@init[d+1:2*d+1])
        state=outer;raw=[];qaxis=[]
        for j in (5,4,3):
            begin=self.cut if j==5 else 1.
            grid=np.linspace(begin,0,stations)
            coeff=charts[j-3]
            def rhs(t,Y):
                p,V,T,N=np.moveaxis(Y.reshape(count,4,3),1,0)
                S=coeff(t);l=self.cos@S[2*d+1:];m=self.sin@S[d+1:2*d+1]
                if j==5 and cut_curvature is not None:
                    h=np.clip((t-self.cut+contact_width)/contact_width,0.,1.);w=h**3*(10-15*h+6*h*h)
                    l=l+w*cut_curvature[0];m=m+w*cut_curvature[1]
                alpha=H.metric(body,j,[t])[0][0]
                return (alpha*np.stack((V,l[:,None]*N,m[:,None]*N,-l[:,None]*V-m[:,None]*T),axis=1)).ravel()
            sol=solve_ivp(rhs,(begin,0.),state.ravel(),method='DOP853',t_eval=grid,rtol=5e-11,atol=3e-12,max_step=.0125)
            if not sol.success:raise ArithmeticError(sol.message)
            vals=sol.y.T.reshape(stations,count,4,3);state=vals[-1].copy()
            l=coeff(grid)[:,2*d+1:]@self.cos.T
            if j==5 and cut_curvature is not None:
                h=np.clip((grid-self.cut+contact_width)/contact_width,0.,1.);w=h**3*(10-15*h+6*h*h)
                l+=w[:,None]*cut_curvature[0]
            xyz=np.stack((vals[:,:,0],vals[:,:,1],l[:,:,None]*vals[:,:,3]),axis=1)
            data=np.fft.rfft(xyz,axis=2)[:,:,:degree+1]/count
            q=self.arc.at(j,grid)
            if j!=5:data=data[1:];q=q[1:]
            qaxis.extend(q);raw.extend(data)
        self.q=np.array(qaxis[::-1]);raw=np.array(raw[::-1])
        inner=self.equator(states[0],body,3,0.,-1)
        self.gaps=dict(vertical_raw=float(abs(state[:,0,2]).max()),
                       inner_position=float(np.linalg.norm(state[:,0]-inner[:,0],axis=1).max()),
                       inner_direction=float(np.linalg.norm(state[:,1]-inner[:,1],axis=1).max()))
        target=np.zeros_like(raw[0]);target[0]=np.fft.rfft(inner[:,0],axis=0)[:degree+1]/count
        target[1,0,2]=-1
        # A second-order C2 reflection requires vanishing vertical acceleration.
        target[2]=raw[0,2];target[2,:,2]=0
        delta=target-raw[0]
        end=self.arc.length*width
        zero=np.zeros_like(delta)
        window=BPoly.from_derivatives([0,end],[delta,zero])
        mask=self.q<=end;self.coeff=raw.copy()
        for a in range(3):self.coeff[mask,a]+=window(self.q[mask],a)
        self.coeff[0]=target
        self.coeff[-1,0,:,2]=0
        self.coeff[-1,1]=0;self.coeff[-1,1,0,2]=1
        self.coeff[-1,2,:,2]=0
        if fixed is not None:
            if degree+1<len(fixed[0]):raise ValueError('retain all certified boundary frequencies')
            self.coeff[-1]=0;self.coeff[-1,:,:len(fixed[0])]=fixed
        self.poly=BPoly.from_derivatives(self.q,self.coeff)

    def equator(self,shape,body,j,x,sign):
        f=H.metric(body,j,[x])[1][0]
        th=self.u+sign*f*self.sin@(shape[1:self.d+1]/self.orders)
        T=np.stack((-np.sin(th),np.cos(th),np.zeros_like(th)),axis=1)
        if abs(T.mean(axis=0)).max()>1e-12:raise ArithmeticError('equator period')
        factor=np.zeros(self.n,complex);sel=(self.ks!=0)&self.keep;factor[sel]=1/self.fd[sel]
        P=np.fft.ifft(np.fft.fft(f*T,axis=0)*factor[:,None],axis=0).real
        V=np.zeros_like(T);V[:,2]=sign;N=np.cross(V,T)
        return np.stack((P,V,T,N),axis=1)

    def six(self,j,x,u,h):
        flip=j<3;k=5-j if flip else j
        t=(1-x) if flip else x
        q=self.arc.at(k,t);alpha,_,_,_,Ev=H.metric(self.body,k,t)
        phase=np.exp(1j*np.outer(np.arange(self.degree+1),u-h))
        phase[1:]*=2;im=1j*np.arange(self.degree+1)[:,None]
        def evaluate(a,b):
            coeff=self.poly(q,a)
            return np.einsum('tkc,ku->tuc',coeff,phase*(im**b),optimize=True).real
        s=-1 if flip else 1
        X=evaluate(0,0);Vq=evaluate(1,0);V=s*alpha[:,None,None]*Vq;U=evaluate(0,1)
        A=alpha[:,None,None]**2*evaluate(2,0)+(Ev/(2*alpha))[:,None,None]*Vq
        B=s*alpha[:,None,None]*evaluate(1,1);D=evaluate(0,2)
        cs,sn=np.cos(h),np.sin(h)
        rot=np.array([[cs,sn,0],[-sn,cs,0],[0,0,-1 if flip else 1]])
        base=np.stack((X,V,U,A,B,D),axis=-2)@rot
        if j in (1,4):
            ref=self.body.ref
            # Fixed material marking and all its derivatives are sampled from the original flat chart.
            marked=ref._jets(j,x,u,0.,None,True)-ref._jets(j,x,u,0.,None,False)
            base+=marked
        return base

    def observe(self,nr,nu,angles):
        rows=[]
        for j in range(6):
            x=np.unique(np.r_[0.,1.,np.arange(nr)/(nr-1)])
            u=np.arange(nu)*2*np.pi/nu
            if j in (1,4):
                x=np.unique(np.r_[x,(np.arange(11)*.00058+1.0071-1)/.12,1-(np.arange(11)*.00058+1.0071-1)/.12])
                u=np.unique(np.r_[u,*[q+np.arange(-4,5)*.0007 for q in (0,2*np.pi/3,4*np.pi/3)]])
            g=self.body.ref.geometry(j,x,u)[0]
            l=np.sqrt(g[...,0,0]);s=g[...,0,1]/l;c=np.sqrt(g[...,1,1]-s*s)
            for h in angles:
                P,V,U,A,B,D=np.moveaxis(self.six(j,x,u,h),-2,0);dot=lambda a,b:np.sum(a*b,axis=-1)
                v=V/l[...,None];w=(U-s[...,None]*v)/c[...,None]
                a=dot(v,v)-1;b=dot(v,w);z=dot(w,w)-1
                err=(abs(a+z)+np.hypot(a-z,2*b))/2
                N=np.cross(V,U);area=np.linalg.norm(N,axis=-1);N/=area[...,None]
                E,F,G=dot(V,V),dot(V,U),dot(U,U);L,M,K=dot(A,N),dot(B,N),dot(D,N)
                tr=(L*G-2*M*F+K*E)/area**2
                cur=(abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*(L*K-M*M)/area**2)))/2
                i,k=np.unravel_index(np.argmax(err),err.shape)
                rows.append(dict(chart=j,h=float(h),v=float(x[i]),u=float(u[k]),error=err[i,k],curvature=cur.max(),
                                 local=[a[i,k],b[i,k],z[i,k]],rho=np.linalg.norm(P[...,:2],axis=-1).min()))
        return rows


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('parent',type=Path);p.add_argument('forms',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--cut-archive',type=Path);p.add_argument('--expected',required=True);p.add_argument('--samples',type=int,default=192);p.add_argument('--degree',type=int,default=48)
    p.add_argument('--stations',type=int,default=49);p.add_argument('--width',type=float,default=.55)
    p.add_argument('--radial',type=int,default=37);p.add_argument('--angular',type=int,default=97);p.add_argument('--phases',type=int,default=3)
    o=p.parse_args()
    with np.load(o.parent,allow_pickle=False) as f:
        co=f['c'].copy()
        if H.C.F.R.sha(co)!=o.expected or str(f['basis'])!=H.C.F.LAYOUT:raise ValueError('seed')
        body=H.C.F.Outer(int(f['spans']),co)
    model=Whole(body,o.forms,o.samples,o.degree,o.stations,o.width,o.cut_archive)
    rows=[] if o.cut_archive else model.observe(o.radial,o.angular,np.linspace(0,np.pi/3,o.phases))
    np.savez(o.out,q=model.q,coef=model.coeff,seed=o.expected,forms=model.digest,target='R395-original-angular-mean-and-original-inner-marks')
    if o.cut_archive:
        print(json.dumps(dict(shape=model.digest,raw_join=model.gaps,cut=model.cut,actual=hashlib.sha256(o.out.read_bytes()).hexdigest())));quit()
    print(json.dumps(dict(archive=hashlib.sha256(o.out.read_bytes()).hexdigest(),shape=model.digest,
                         before_inner_join=model.gaps,gram=max(r['error'] for r in rows),K=max(r['curvature'] for r in rows),
                         worst=max(rows,key=lambda row:row['error']),rows=rows)),flush=True)

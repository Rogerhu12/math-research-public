"""Fit the three moving Gram rows and four curvature inequalities on a D4 material sphere."""
import json
import os
from pathlib import Path
import numpy as np
from scipy.sparse.linalg import LinearOperator, lsmr
from scipy.interpolate import BSpline
import two_modes as prev


def azimuth(coeff, order):
    derivative = 1j * order * coeff.copy()
    derivative[..., 0] -= coeff[..., 1]
    derivative[..., 1] += coeff[..., 0]
    return derivative


def radial_basis(geo, j, n):
    x = geo['x']
    B = prev.B
    z = np.tanh(B*x)
    s2 = 1 / np.cosh(B*x)**2
    t = z*z
    dt = 2*B*z*s2
    ddt = 2*B**2*(s2*s2 - 2*z*z*s2)
    loc = np.linspace(0, 1, n-4+1)
    loc = np.tanh(B*(np.exp(np.log(9)*loc)-1))**2
    knots = np.r_[np.zeros(5), loc[1:-1], np.ones(5)]
    sp = BSpline(knots, np.eye(len(knots)-5), 4)
    bs = sp(t)
    dbs = sp(t,1)*dt[:,None]
    ddbs = sp(t,2)*dt[:,None]**2 + sp(t,1)*ddt[:,None]
    columns = [[],[],[]]
    for power, parity, cart in [(abs(j+1),False,(.5,-.5j,0)),
                                (abs(j-1),False,(.5,.5j,0)),(j,True,(0,0,1))]:
        c2 = .07**2
        w = (s2/(s2+c2))**(.5*power)
        logp = -B*power*z*c2/(s2+c2)
        logpp = -B**2*power*c2*(s2/(s2+c2)+2*z*z*s2/(s2+c2)**2)
        wp = w*logp
        wpp = w*(logp**2+logpp)
        if parity:
            w,wp,wpp = w*z, wp*z+w*B*s2, wpp*z+2*wp*B*s2-2*w*B**2*z*s2
        cc = np.array(cart)
        for group, val in zip(columns,[bs*w[:,None],
                 dbs*w[:,None]+bs*wp[:,None],
                 ddbs*w[:,None]+2*dbs*wp[:,None]+bs*wpp[:,None]]):
            group.append(val[...,None]*cc)
    val,dx,dxx = [np.concatenate(group,axis=1) for group in columns]
    dq = azimuth(val,j)
    return [val,dx,dq,dxx,azimuth(dx,j),azimuth(dq,j)]


def raw(geo, q, times, amp, m):
    r,u,z,Q = (geo[k] for k in ('r','u','z','Q'))
    rp = -u*r
    up = -Q-u*u
    zp = prev.L*r*r
    po = np.stack((r,0*r,z),axis=-1)
    ux = np.stack((rp,0*r,zp),axis=-1)
    uxx = np.stack(((Q+2*u*u)*r,0*r,-2*u*zp),axis=-1)
    base = [po,ux,azimuth(po,0).real,uxx,azimuth(ux,0).real,
            azimuth(azimuth(po,0),0).real]
    f = np.broadcast_to(np.array(base)[None,:,:,None,:],
                        (len(times),6,len(r),len(q),3)).copy()
    eps = .36/m**2
    for j,h,hp in geo['modes']:
        weight, clock = (amp*(1-eps),-1) if j==2 else (amp*eps,1)
        a = r*h
        ax = r*(hp-u*h)
        axx = r*((Q+2*u*u-j*j*Q)*h-2*u*hp)
        b = (u*h-hp/j**2)/prev.L
        bx = (u*hp-u*u*h)/prev.L
        bxx = (up*hp-u*j*j*Q*h-2*u*up*h-u*u*hp)/prev.L
        def coeff(a,b):
            return np.stack((a,1j*a/j,b),axis=-1)
        v,dx,dxx = coeff(a,b),coeff(ax,bx),coeff(axx,bxx)
        vv = [v,dx,azimuth(v,j),dxx,azimuth(dx,j),azimuth(azimuth(v,j),j)]
        phase = np.exp(1j*(times[:,None]*clock+q[None,:]*j))
        f += weight*np.real(np.array(vv)[None,:,:,None,:]*phase[:,None,None,:,None])
    return f


def dot(a,b):
    return np.sum(a*b,axis=-1)


def direction_table(E,G):
    for v in range(4):
        angle = v*np.pi/4
        yield np.cos(angle)/np.sqrt(E),np.sin(angle)/np.sqrt(G)


class Loop:
    def __init__(self, mother, order, nx, nq, times, K, tag):
        self.m = mother.m
        self.q = 2*np.pi*np.arange(nq)/nq
        self.times = times
        self.nq = nq
        self.x = np.unique(np.r_[np.linspace(0,2.55,nx), np.linspace(2.55,6,nx//2),
                                 np.linspace(6,14,nx//2)])
        self.geo = mother.data(self.x)
        r,u = self.geo['r'],self.geo['u']
        self.E = (r*u)**2 + (prev.L*r*r)**2
        self.G = r*r
        self.scale = np.stack([self.E,np.sqrt(self.E*self.G),self.G],axis=0)
        self.rows = []
        self.total = 0
        self.basis = {}
        self.cut = []
        indices = list(range(0,15 if tag=='wide' else 11,2))
        indices += list(range(self.m-4,self.m+5,2))+[2*self.m-4,2*self.m,2*self.m+4]
        for j in sorted(set(indices)):
            fields = radial_basis(self.geo,j,order)
            self.basis[j] = fields
            for n in range(-K,K+1):
                if (j//2+n)%2 or (j==0 and n<0):
                    continue
                live = np.arange(fields[0].shape[1])
                if j==0 and n==0:
                    third=len(live)//3
                    live=np.r_[live[:third],live[2*third:]]
                # Each spatial derivative is measured on the same physical orthonormal pair.
                deriv = [fields[1]/np.sqrt(self.E)[:,None,None],
                         fields[2]/np.sqrt(self.G)[:,None,None],
                         .023*fields[3]/self.E[:,None,None],
                         .023*fields[4]/np.sqrt(self.E*self.G)[:,None,None],
                         .023*fields[5]/self.G[:,None,None]]
                norms = np.sqrt(sum(np.sum(abs(a[:,live])**2,axis=(0,2)) for a in deriv)
                                *(2 if j else 1))
                norms = np.maximum(norms,.03)
                phase = np.exp(1j*n*times)*(2 if j==0 and n>0 else 1)
                sl = slice(self.total,self.total+len(live))
                self.rows.append((j,n,sl,live,norms,phase))
                self.total += len(live)
        C = [np.zeros(self.total)]
        for j,n,sl,live,norms,phase in self.rows:
            wm = self.basis[j][0][0,live,0].real*(2 if j else 1)/norms
            C[0][sl] = (1-np.cos(j*np.pi/2))*wm
            if j==self.m:
                extra = np.zeros(self.total)
                extra[sl] = wm
                C.append(extra)
        self.C = np.array(C)
        self.cut_inverse = self.C.T@np.linalg.pinv(self.C@self.C.T)
        self.dirs = list(direction_table(self.E,self.G))
    def feasible(self,c):
        return c-self.cut_inverse@(self.C@c)
    def xyz(self,c):
        c = self.feasible(c)
        nt, nx = len(self.times),len(self.x)
        F = np.zeros((nt,6,nx,self.nq//2+1,3),complex)
        for j,n,sl,live,norms,phase in self.rows:
            w = c[sl]/norms
            for d in range(6):
                v = np.einsum('xab,a->xb',self.basis[j][d][:,live],w)
                F[:,d,:,j,:] += phase[:,None,None]*v[None]
        return self.nq*np.fft.irfft(F,n=self.nq,axis=3)
    def back(self,w):
        F = np.fft.rfft(w,axis=3)
        out = np.zeros(self.total)
        for j,n,sl,live,norms,phase in self.rows:
            term = np.einsum('t,tdxb->dxb',phase.conj(),F[:,:,:,j,:])
            s = np.zeros(len(live),complex)
            for d in range(6):
                s += np.einsum('xab,xb->a',self.basis[j][d][:,live].conj(),term[d])
            out[sl] = s.real*(2 if j else 1)/norms
        return self.feasible(out)
    def load(self,A):
        self.base = raw(self.geo,self.q,self.times,A,self.m)
    def geometry(self,F):
        P,U,V,Ux,Uq,Vq = np.moveaxis(F,1,0)
        E,Z,G = dot(U,U),dot(U,V),dot(V,V)
        T = np.stack([E,Z,G],axis=1)
        det = E*G-Z**2
        if (det<=0).any():
            raise ValueError('rank lost on a sampled moving Cartesian chart')
        normal = np.cross(V,U)/np.sqrt(det)[...,None]
        gp = T/self.scale[None,:,:,None]
        gres = gp-gp.mean(axis=0)
        out = [gres[:,0],gres[:,1],gres[:,2]]
        gates = []
        for l,r in self.dirs:
            a,b,d = l[None,:,None]**2,2*(l*r)[None,:,None],r[None,:,None]**2
            vv = a[...,None]*Ux+b[...,None]*Uq+d[...,None]*Vq
            ii = dot(normal,vv)
            norm = a*E+b*Z+d*G
            sgn = np.sign(ii)
            slack = abs(ii)-3.06*norm
            active = slack>0
            out.append(.17*np.maximum(slack,0))
            e,z = dot(vv,U),dot(vv,V)
            cu=(G*e-Z*z)/det
            cv=(E*z-Z*e)/det
            gates.append((a,b,d,.17*active,sgn,cu,cv))
        return np.stack(out,axis=1),[F,normal,gates,T,det]
    def op(self,context):
        F,N,dirs,T,det = context
        U,V=F[:,1],F[:,2]
        def mv(dc):
            w=self.xyz(dc)
            du,dv=w[:,1],w[:,2]
            tr=np.stack([2*dot(U,du),dot(U,dv)+dot(V,du),2*dot(V,dv)],axis=1)
            g=tr/self.scale[None,:,:,None]
            g-=g.mean(axis=0)
            ret=[g[:,0],g[:,1],g[:,2]]
            nu,nv=dot(N,du),dot(N,dv)
            for a,b,d,weight,sgn,cu,cv in dirs:
                dn=(a*dot(N,w[:,3])+b*dot(N,w[:,4])+d*dot(N,w[:,5])-cu*nu-cv*nv)
                ret.append(weight*(sgn*dn-3.06*(a*tr[:,0]+b*tr[:,1]+d*tr[:,2])))
            return np.stack(ret,axis=1).ravel()
        def rmv(weights):
            y=weights.reshape(len(self.times),7,len(self.x),self.nq)
            g=y[:,:3]-y[:,:3].mean(axis=0)
            g=g/self.scale[None,:,:,None]
            out=np.zeros_like(F)
            for i,(a,b,d,weight,sgn,cu,cv) in enumerate(dirs):
                wk=y[:,3+i]*weight
                wn=wk*sgn
                out[:,1]-=(wn*cu)[...,None]*N
                out[:,2]-=(wn*cv)[...,None]*N
                for k,factor in zip([3,4,5],[a,b,d]):
                    out[:,k]+=(wn*factor)[...,None]*N
                for k,factor in enumerate([a,b,d]):
                    g[:,k]-=3.06*wk*factor
            out[:,1]+=2*g[:,0,...,None]*U+g[:,1,...,None]*V
            out[:,2]+=g[:,1,...,None]*U+2*g[:,2,...,None]*V
            return self.back(out)
        return LinearOperator((len(self.times)*7*len(self.x)*self.nq,self.total),
                              matvec=mv,rmatvec=rmv,dtype=float)

    def use_coordinates(self, training):
        # Training and audit use exactly the same physical spline coefficients.
        for i,(row,master) in enumerate(zip(self.rows,training.rows)):
            if row[:3]!=master[:3] or not np.array_equal(row[3],master[3]):
                raise ValueError('incompatible fine audit')
            self.rows[i]=(*row[:4],master[4],row[5])
        self.C=training.C
        self.cut_inverse=training.cut_inverse
    def inspect(self,c,K):
        F=self.base+self.xyz(c)
        loss,state=self.geometry(F)
        _,N,_,T,det=state
        P=F[:,0]
        e,z,g=T[:,0],T[:,1],T[:,2]
        a,b,d=[dot(N,F[:,i]) for i in (3,4,5)]
        H=(a*g+d*e-2*b*z)/(2*det)
        kabs=abs(H)+np.sqrt(np.maximum(0,H**2-(a*d-b*b)/det))
        E,Z,G=e[0],z[0],g[0]
        de=E*G-Z*Z
        y=g/G
        off=(z-Z*y)/np.sqrt(de)
        xx=(G*e-2*Z*z+Z**2*y)/de
        rows=.5*abs(xx+y-2)+np.hypot(.5*(xx-y),off)
        fourier=[np.fft.rfft(row,axis=0)/len(self.times) for row in (xx,off,y)]
        aa,ab,bb=[x[1:2*K+1] for x in fourier]
        upper=4*np.sum(np.sqrt(abs(aa)**2+2*abs(ab)**2+abs(bb)**2),axis=0)
        leak=max((np.max(abs(v[2*K+1:]),initial=0) for v in fourier))
        radius=float(np.max(np.linalg.norm(P[0],axis=-1)))
        target=.2*radius
        support=[]
        for eta in (.2,.35,.5,.7,1,1.5,2,3,5):
            w=np.array([1.,1.,eta])
            val=(dot(P,N*w)-target*dot(N,N*w))
            support.append(np.min(val,axis=(1,2)))
        return dict(grid=[len(self.times),len(self.x),self.nq],time_gram_peak=float(np.max(rows)),
                    temporal_continuum_upper_on_spatial_grid=float(np.max(upper)),
                    temporal_tail_roundoff=float(leak),max_curvature=float(kabs.max()),
                    min_rank=float(np.min(det/(self.E*self.G)[None,:,None])),
                    sampled_twice_initial_radius=2*radius,ratio_at_sampled_radius=.664/(2*radius),
                    rolling_support_margin=float(np.min(np.max(support,axis=0))),
                    focal_margin=float(1-target*kabs.max()),loss_peak=float(np.max(abs(loss))))
    def size(self,dx):
        return max(np.max(abs(dx[sl]/norms)) for j,n,sl,live,norms,p in self.rows)


def main():
    tag=os.environ['LOOP_WORD']
    K,order,nx,nq,outer,inner=(2,7,22,176,11,32) if tag=='short' else (3,9,28,208,14,44)
    times=2*np.pi*np.arange(4*K+1)/(4*K+1)
    audit_times=2*np.pi*np.arange(8*K+1)/(8*K+1)
    mother=prev.Mother(38,.015427137810255242,False)
    fit=Loop(mother,order,nx,nq,times,K,tag)
    audit=Loop(mother,order,2*nx+1,2*nq,audit_times,K,tag)
    audit.use_coordinates(fit)
    c=np.zeros(fit.total)
    out=[];save={}
    previous=1
    for i,A in enumerate((.05,.12,.22,.29,.332)):
        fit.load(A);audit.load(A)
        c=fit.feasible(c*(A/previous)**2)
        before=audit.inspect(c,K)
        hist=[]
        for step in range(outer):
            F=fit.base+fit.xyz(c)
            y,ctx=fit.geometry(F)
            score=np.linalg.norm(y)
            op=fit.op(ctx)
            row=dict(step=step,rms=float(score/np.sqrt(y.size)),max=float(np.max(abs(y))))
            hist.append(row)
            if i==0 and step==0:
                rng=np.random.default_rng(2917)
                v=rng.normal(size=op.shape[1])
                w=rng.normal(size=op.shape[0])
                m,d=np.dot(op@v,w),np.dot(v,op.rmatvec(w))
                rel=float(abs(m-d)/max(1,abs(m),abs(d)))
                row['adjoint_error']=rel
                if rel>1e-8:
                    raise ValueError('Cartesian Gram-curvature adjoint test failed')
                delta=2e-7/np.linalg.norm(v)
                yp,_=fit.geometry(F+delta*fit.xyz(v))
                ym,_=fit.geometry(F-delta*fit.xyz(v))
                err=np.linalg.norm((yp-ym).ravel()/(2*delta)-op@v)/np.linalg.norm(op@v)
                row['directional_error']=float(err)
                if err>2e-4:raise ValueError('Cartesian Gram-curvature differential test failed')
            dc=lsmr(op,-y.ravel(),damp=.035,atol=1e-7,btol=1e-7,maxiter=inner)[0]
            alpha=min(1.,.10/max(1e-15,fit.size(dc)))
            accepted=False
            while alpha>=1/1024:
                yy,_=fit.geometry(F+alpha*fit.xyz(dc))
                if np.linalg.norm(yy)<score:
                    c=fit.feasible(c+alpha*dc)
                    row['accepted_step']=float(alpha)
                    accepted=True
                    break
                alpha*=.5
            if not accepted:
                row['guard']='line search'
                break
        report=audit.inspect(c,K)
        record=dict(amplitude=A,before=before,iterations=hist,after=report)
        out.append(record)
        print('COUNTERPHASE',json.dumps([A,report],allow_nan=False),flush=True)
        save['controls_'+str(i)]=c.copy()
        Path('counterphase_loop.json').write_text(json.dumps(dict(word=tag,parameters=[K,order,nx,nq,outer,inner],
               number_controls=fit.total,mother_cut=mother.check,records=out),allow_nan=False)+'\n')
        np.savez_compressed('counterphase_loop.npz',**save)
        previous=A
if __name__=='__main__':
    main()

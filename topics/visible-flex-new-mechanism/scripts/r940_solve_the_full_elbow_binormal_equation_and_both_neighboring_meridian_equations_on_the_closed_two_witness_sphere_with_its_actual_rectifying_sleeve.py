"""Fit the two sides of a real embedded flat sleeve via their geodesic and meridian equations."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from scipy.optimize import linprog

import entire
import joint
import rect
import repair


def derivative_basis(x,edges,modes,u):
    knots=np.r_[[edges[0]]*6,edges[1:-1],[edges[-1]]*6]
    spline=BSpline(knots,np.eye(len(knots)-6)[:,3:-3],5,extrapolate=False)
    blocks=[]
    mask=(x>edges[0])&(x<edges[-1]);z=np.clip(x,edges[0],edges[-1])
    m=np.arange(1,modes+1);angle=u[:,None]*m
    cos=np.cos(angle);sin=np.sin(angle);one=np.ones(len(u))
    phase=[np.c_[one,cos,sin],np.c_[0*one,-sin*m,cos*m],np.c_[0*one,-cos*m*m,-sin*m*m]]
    radial=[]
    for i in range(3):
        a=spline(z,nu=i);a[~mask]=0.
        radial.append(sparse.csr_matrix(a))
    for i,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]:
        blocks.append(sparse.kron(radial[i],sparse.csr_matrix(phase[j]),format='csr'))
    return blocks


class Shape:
    def __init__(self,o,opt,data,cfg):
        self.o=o;self.opt=opt;self.data=data
        cc=data['b'];n=cfg['quadrature'];u=2*np.pi*np.arange(n)/n
        self.curve=rect.Strip(rect.trig(cc,u),o.a,n,len(cc)-1)
        self.Q=data['reference_rotation'];self.R=data['R'];self.B=data['B']
        self.l=float(o.edges[4]*cfg['lower_fraction'])
        self.r=float(o.lengths[5]*cfg['nose_fraction'])
        if self.r>=34/52*o.lengths[5]:raise ValueError('reaching the first nose marker')
        den,_=self.curve.guard([-self.l,o.lengths[4]+self.r])
        if den<.18:raise ValueError(('extended true strip coordinate',den))
        self.guard=den
        for k in ('lower_cells','upper_cells','modes'):setattr(self,k,cfg[k])
        a=o.edges
        LL=[]
        for j,nc in enumerate(self.lower_cells):
            LL.extend(np.linspace(a[j],a[j+1],nc+1)[:-1])
        self.left=np.unique(np.r_[LL,a[4],a[4]-self.l,a[3]+.024*o.lengths[3],a[4]-.024*o.lengths[3]])
        self.uend=a[5]+.963*o.lengths[5]
        self.right=np.unique(np.r_[np.linspace(a[5],self.uend,self.upper_cells+1),a[5]+self.r,
                                    a[5]+.024*o.lengths[5]])
    def source(self,x,u):
        o=self.o;M=entire.Mesh(o,x,u);B=entire.Mesh(self.opt,x,u);raw=M.raw.reshape(len(x),len(u),6,3)
        old=M.evaluate(self.data['first_coeff'])+np.stack([v@self.data['second_coeff'] for v in B.B],axis=1)
        new=repair.corrected(old.reshape(raw.shape),raw,self.curve,self.R,self.B,self.Q,x,u,o,self.l,self.r)
        return raw.reshape(-1,6,3),new.reshape(-1,6,3)
    def basis(self,x,u):
        lo=derivative_basis(x,self.left,self.modes,u);hi=derivative_basis(x,self.right,self.modes,u)
        # The old affine cap already has its true value and two derivatives. Use a separate
        # polynomial in its smooth native transverse coordinates, up to degree two, at the pole.
        o=self.o;n=len(u);raw=o.sample(x,u).reshape(-1,6,3)
        w,wp,wpp=entire.quintic((x-o.edges[5])/o.lengths[5])
        w=np.repeat(w,n);wp=np.repeat(wp/o.lengths[5],n);wpp=np.repeat(wpp/o.lengths[5]**2,n)
        y=raw[:,:,1].copy();z=raw[:,:,2].copy();z[:,0]-=o.pole[2]
        one=np.zeros_like(y);one[:,0]=1.
        def prod(a,b):
            v,i,j,k,l,m=a.T;s,o,p,q,r,t=b.T
            return np.column_stack((v*s,i*s+v*o,j*s+v*p,k*s+2*i*o+v*q,
                                    l*s+i*p+j*o+v*r,m*s+2*j*p+v*t))
        gate=np.column_stack((w,wp,0*w,wpp,0*w,0*w))
        cols=np.stack([prod(gate,t) for t in [one,y,z,prod(y,y),prod(y,z),prod(z,z)]],axis=-1)
        return [sparse.hstack([a,b,sparse.csr_matrix(cols[:,i,:])],format='csr') for i,(a,b) in enumerate(zip(lo,hi))]


class Layout:
    def __init__(self,o,x,u,shape):
        self.x=x;self.u=u;self.nx=len(x);self.nu=len(u);self.raw,self.base=shape.source(x,u)
        self.B=shape.basis(x,u);self.h=np.linalg.norm(self.raw[:,1],axis=1);self.p=np.linalg.norm(self.raw[:,2],axis=1)
        self.D=[joint.mult(self.B[1],1/self.h),joint.mult(self.B[2],1/self.p)]
        s=np.repeat(x,len(u));self.elbow=(s>o.edges[2])&(s<o.edges[4])
        self.nonflat=((s<o.edges[2])|(s>o.edges[5]))
        self.static=entire.complements(o,len(u))
        self.ref_second=np.einsum('ij,ij->i',self.raw[:,1],self.raw[:,5])/(self.h*self.p)
    def connection(self,Y):
        P=Y[:,1];Q=Y[:,2];J=Y[:,5];C=np.cross(Q,J);norm=np.linalg.norm(C,axis=1)
        B=C/np.maximum(norm,1.e-25)[:,None]
        ray=P/self.h[:,None]-B
        mixed=np.einsum('ij,ij->i',P,J)/(self.h*self.p)-self.ref_second
        return ray,mixed,B,norm
    def active(self,v,domain,count):
        ids=np.flatnonzero(domain);k=min(len(ids),count)
        local=ids[np.argpartition(abs(v[ids]),-k)[-k:]]
        n=np.arange(len(v));cell=(n//self.nu*8//self.nx)*6+(n%self.nu*6//self.nu)
        own=[]
        for key in np.unique(cell[ids]):
            jj=ids[cell[ids]==key];own.append(jj[np.argmax(abs(v[jj]))])
        return np.unique(np.r_[local,own])
    def extra(self,Y,count,jac):
        ray,mixed,B,norm=self.connection(Y)
        shape=np.max(abs(ray[self.elbow]));mer=np.max(abs(mixed[self.nonflat]))
        val=np.array([shape,mer])
        if not jac:return val
        J=[];res=[];gr=[]
        active=lambda v,d:self.active(v,d,count)
        for h in range(3):
            i=active(ray[:,h],self.elbow);p=Y[i,2];q=Y[i,5]
            n=(np.eye(3)[h]-B[i,h,None]*B[i])/np.maximum(norm[i,None],1e-25)
            D=joint.weighted_vectors([self.B[1][i],self.B[2][i],self.B[5][i]],
               [np.ones((len(i),1))*np.eye(3)[h]/self.h[i,None],-np.cross(q,n),-np.cross(n,p)])
            for sign in [-1.,1.]:J.append(sign*D);res.extend(-sign*ray[i,h]);gr.extend([3]*len(i))
        i=active(mixed,self.nonflat);v=(self.h[i]*self.p[i])[:,None]
        D=joint.weighted_vectors([self.B[1][i],self.B[5][i]],[Y[i,5]/v,Y[i,1]/v])
        for sign in [-1.,1.]:J.append(sign*D);res.extend(-sign*mixed[i]);gr.extend([4]*len(i))
        own=sparse.coo_matrix((-np.ones(len(res)),(np.arange(len(res)),gr)),shape=(len(res),5))
        return val,sparse.hstack([sparse.vstack(J),own],format='csr'),np.asarray(res)
    def measure(self,c,r,take=20,der=False):
        result=joint.bands(self.base,c,self,self.static,r,take,der)
        s,info,Y=result[:3]
        if not der:return np.r_[s,self.extra(Y,take,False)],Y
        e,V,b=self.extra(Y,take,True);J0=result[3]
        J=sparse.vstack([sparse.hstack([J0,sparse.csr_matrix((J0.shape[0],2))]),V],format='csr')
        return np.r_[s,e],J,np.r_[result[4],b],Y
    def fd(self,c):
        rng=np.random.default_rng(4701);d=rng.normal(size=c.shape)
        Y=self.base+np.stack([z@c for z in self.B],axis=1);D=np.stack([z@d for z in self.B],axis=1)
        _,J,b=self.extra(Y,20,True);v=J[:,:c.size]@d.T.ravel()
        # Re-evaluate each retained analytic row against its direction using the same frozen selector.
        eps=2e-7;ray,m,B,C=self.connection(Y)
        r0,m0,_,_=self.connection(Y-eps*D);r1,m1,_,_=self.connection(Y+eps*D)
        dc=np.cross(D[:,2],Y[:,5])+np.cross(Y[:,2],D[:,5])
        db=(dc-B*np.sum(B*dc,axis=1)[:,None])/np.maximum(C,1.e-25)[:,None]
        analytic=D[:,1]/self.h[:,None]-db
        am=np.einsum('ij,ij->i',D[:,1],Y[:,5])+np.einsum('ij,ij->i',Y[:,1],D[:,5])
        am/=self.h*self.p
        e1=np.max(abs((r1-r0)[self.elbow]/(2*eps)-analytic[self.elbow])/(1+abs(analytic[self.elbow])))
        e2=np.max(abs((m1-m0)[self.nonflat]/(2*eps)-am[self.nonflat])/(1+abs(am[self.nonflat])))
        check=[]
        for h in range(3):
            i=self.active(ray[:,h],self.elbow,20);d=(r1[i,h]-r0[i,h])/(2*eps);check.extend([-d,d])
        i=self.active(m,self.nonflat,20);d=(m1[i]-m0[i])/(2*eps);check.extend([-d,d])
        vfd=np.concatenate(check);e3=np.max(abs(v-vfd)/(1+abs(v)))
        if not np.isfinite(v).all() or max(e1,e2,e3)>1.e-5:raise ArithmeticError(('true jet variation',e1,e2,e3))
        return [float(e1),float(e2),float(e3)]


def main(cfg,oldcfg,prior,out):
    out.mkdir(exist_ok=True,parents=True)
    j=oldcfg['joint'];o=entire.Body(j['old']);opt=entire.Body(dict(j['old'],modes=j['modes'],radial_knots=j['radial_knots']))
    r=j['old']['ball_radius'];report=[]
    for t in cfg['times']:
        f=np.load(next(prior.rglob(f'rectified-original-bend-sleeves-{t:.8f}.npz')))
        q=Shape(o,opt,f,cfg)
        edges=np.unique(np.r_[q.left,q.right,o.edges,o.knots,opt.knots,o.edges[5]+o.lengths[5]*.976])
        # The starting grids include all original or new knot spans, both interfaces, and the repair windows.
        near=[]
        for jj in range(o.cfg['layout_tail_depth']):
            ell=.125/2**jj
            near.extend(o.kt*o.body.r0*(-np.expm1(-ell*(1+np.array([0,.375,.5,.875,1.])))))
        edges=np.unique(np.round(np.r_[edges,near],13));edges[0]=0.;edges[-1]=o.edges[-1]
        def layout(deg,na,offset):
            ga=np.polynomial.legendre.leggauss(deg)[0];x=(edges[:-1,None]+np.diff(edges)[:,None]*(1+ga)/2).ravel()
            u=(np.arange(na)+offset)*2*np.pi/na
            return Layout(o,x,u,q)
        W=layout(2,cfg['work_angles'],.219);H=layout(3,cfg['held_angles'],.617)
        hard=o.hard()
        E=sparse.vstack([q.basis(h.x,h.u)[0] for h in hard],format='csr')
        EQ=sparse.hstack([sparse.block_diag([E]*3,format='csr'),sparse.csr_matrix((6,5))],format='csr')
        n=W.B[0].shape[1];c=np.zeros((n,3));fd=W.fd(c)
        steps=[];a0,Y0=W.measure(c,r);h0,_=H.measure(c,r);normal=np.maximum.reduce([a0,h0,[.004,.015,.005,.005,.005]])
        for it in range(cfg['iterations']):
            a,J,b,Y=W.measure(c,r,cfg['active'],True);v,_=H.measure(c,r)
            score=np.max(np.stack([a,v]),axis=0)/normal
            obj=np.r_[np.zeros(c.size),np.asarray(cfg['weights'])/normal]
            trust=cfg['trust']*max(.02,t)
            ans=linprog(obj,A_ub=J,b_ub=b,A_eq=EQ,b_eq=np.zeros(6),
                bounds=[(-trust,trust)]*c.size+[(0.,float(k)) for k in np.maximum(a,v)+.02*normal],
                method='highs',options={'primal_feasibility_tolerance':2e-8})
            if not ans.success:steps.append(dict(message=ans.message));break
            d=ans.x[:-5].reshape(3,n).T
            merit=float(np.dot(cfg['weights'],score));best=None
            for amp in [1.,.5,.25,.125,.0625,.03125,.015625]:
                trial=c+amp*d
                try:
                    e,_=W.measure(trial,r);he,_=H.measure(trial,r)
                except np.linalg.LinAlgError:continue
                cost=float(np.dot(cfg['weights'],np.maximum(e,he)/normal))
                if cost<merit-1.e-7 and (best is None or cost<best[0]):best=(cost,amp,trial,e,he)
            if best is None:steps.append(dict(rejected=True));break
            cost,amp,c,wv,hv=best
            steps.append(dict(cost=cost,amplitude=amp,work=wv.tolist(),held=hv.tolist()))
        V=layout(4,cfg['last_angles'],.381);final=[]
        for name,M in [('work',W),('held',H),('final',V)]:
            val,Y=M.measure(c,r);z,raw=M.measure(c*0,r) if name=='final' else (None,None)
            final.append(dict(name=name,values=val.tolist(),native_baseline=z.tolist() if z is not None else None))
            np.savez_compressed(out/f'whole-binormal-elbow-{t:.6f}-{name}.npz',actual=Y,base=M.base,x=M.x,u=M.u)
        point=float(np.max(abs(E@c)))
        if point>1.e-7:raise ValueError(('two exact material witnesses were lost',point))
        np.savez_compressed(out/f'whole-binormal-controls-{t:.6f}.npz',c=c,left=q.left,right=q.right,
                            marker_correction=E@c)
        row=dict(time=t,field_coefficients=int(c.size),lower_extension=q.l,upper_extension=q.r,
                 material_guard_sample=q.guard,fd=fd,initial=[a0.tolist(),h0.tolist()],steps=steps,
                 layouts=final,hard_error=point)
        report.append(row);print('WHOLE_ELBOW_TWO_SIDED_BINORMAL_RETURN',json.dumps(row),flush=True)
        (out/'entire-elbow-two-free-sides-and-closed-sleeve.json').write_text(json.dumps(report,indent=1)+'\n')


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),json.loads(Path(sys.argv[2]).read_text()),Path(sys.argv[3]),Path(sys.argv[4]))

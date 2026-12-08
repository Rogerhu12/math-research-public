"""Interior Möbius composition on a positive base sphere, true area quadrature and its two-pole physical adjoint."""
import numpy as np
from scipy.sparse.linalg import splu
from refined_whole_parent import harmonics, physical_load, trace_basis, triple
from moving_whole_parent import chi_parts


def restore_regular_part(S,reg,need_adjoint):
    z=S.z;S.reg=reg;S.c=chi_parts(abs(z))[0]*S.flat;S.bd=S.verts[S.boundrow]
    S.b0,S.b1=trace_basis(S.period,S.na,S.src-S.s[0]);val=reg[S.bd].copy();take=S.c[S.bd]>0
    val[take]+=S.c[S.bd][take]/z[S.bd][take]
    S.vp=S.b0@val;S.vt=S.b1@val
    nu=S.c+(reg-S.vp)*z;de=S.vt*z;tot=abs(nu)**2+abs(de)**2;prod=nu*np.conj(de)
    S.qraw=np.stack([2*prod.real,2*prod.imag,abs(nu)**2-abs(de)**2],axis=1)/tot[:,None]
    if need_adjoint:S.lu=splu(S.stiff[:-1,:-1].tocsc())


def stereo(n,d):
    t=abs(n)**2+abs(d)**2;v=n*np.conj(d)
    return np.stack([2*v.real,2*v.imag,abs(n)**2-abs(d)**2],axis=1)/t[:,None],t


def stereoadj(n,d,q,tot,L):
    scale=2./tot
    a=L[:,0]+1j*L[:,1];dotq=triple(L,q)
    return scale*(a*d+(L[:,2]-dotq)*n),scale*(np.conj(a)*n-(L[:,2]+dotq)*d)


class ComposedStatic:
    """C(q,physical area): a degree-one source chart followed *inside each face* by one exact Möbius gauge."""
    def __init__(self,S,L=6,centroid=False):
        self.S=S;self.L=L
        poles=np.array([len(S.z)-2,len(S.z)-1])
        self.n=int(poles[np.argmax(S.v[poles,1])]);self.s=int(poles[np.argmin(S.v[poles,1])])
        self.o=int(S.verts[np.argmin(abs(S.rows-len(S.ww)//2)),np.argmin(abs(S.s-S.period/4))])
        self.wn=S.reg[self.n];self.ws=S.reg[self.s];self.wo=S.reg[self.o]+S.c[self.o]/S.z[self.o]
        self.k=1./np.sqrt(abs((self.wo-self.wn)/(self.wo-self.ws)))
        self.quad=[(np.ones(3)/3,1.)] if centroid else [(np.ones(3)/3,.225)]
        if not centroid:
            for u,v,w in [(.059715871789770,.470142064105115,.132394152788506),(.797426985353087,.101286507323456,.125939180544827)]:
                for j in range(3):
                    bc=np.full(3,v);bc[j]=u;self.quad.append((bc,w))
        self.weight=np.array([np.exp(-.09*l*l)/(l+1)**2*(m!=0) for l in range(L+1) for m in range(-l,l+1)])
        q=S.qraw[S.f];dets=triple(q[:,0],np.cross(q[:,1],q[:,2]));o=np.sign(dets.sum())
        self.base_flips=int(np.sum(o*dets<=0));self.base_min=float(np.min(o*dets));self.minimum_scale=np.inf;self.maximum_scale=0.
        self.moments=self._evaluate(None);self.value=.5*float(self.moments@(self.weight*self.moments))

    def _evaluate(self,coeff):
        S=self.S;adj=coeff is not None;allm=np.zeros(len(self.weight))
        if adj:
            gq=np.zeros_like(S.qraw);pface=np.zeros(len(S.f));gvt=gvp=gwn=gws=0j;glog=0.
        for st in range(0,len(S.f),8192):
            sl=slice(st,st+8192);f=S.f[sl];q=S.qraw[f];area=S.area[sl]
            for b,w in self.quad:
                point=np.einsum('j,fjk->fk',b,q);length=np.linalg.norm(point,axis=1);v=point/length[:,None];north=v[:,2]>0
                x=np.where(north,1+v[:,2],v[:,0]+1j*v[:,1]);y=np.where(north,v[:,0]-1j*v[:,1],1-v[:,2])
                n=self.k*(S.vt*x+(S.vp-self.wn)*y);d=S.vt*x+(S.vp-self.ws)*y
                U,t=stereo(n,d);sc=abs(self.k*S.vt*(self.wn-self.ws))*(abs(x)**2+abs(y)**2)/t
                self.minimum_scale=min(self.minimum_scale,float(sc.min()));self.maximum_scale=max(self.maximum_scale,float(sc.max()))
                A=w*area
                if adj:DU=np.zeros_like(U);phi=np.zeros(len(f))
                for ind,Y,dy in harmonics(U,self.L,adj):
                    if not adj:allm[ind]+=np.sum(A*Y)
                    elif coeff[ind]!=0:
                        phi+=coeff[ind]*Y
                        for k in range(3):DU[:,k]+=coeff[ind]*dy[k]
                if not adj:continue
                pface[sl]+=w*phi
                an,ad=stereoadj(n,d,U,t,DU*A[:,None])
                cn=self.k*an+ad
                gvt+=np.sum(cn*np.conj(x));gvp+=np.sum(cn*np.conj(y))
                gwn-=np.sum(self.k*an*np.conj(y));gws-=np.sum(ad*np.conj(y));glog+=np.sum(np.real(np.conj(an)*n))
                gu=np.conj(S.vt)*cn;gv=np.conj(self.k*(S.vp-self.wn))*an+np.conj(S.vp-self.ws)*ad
                L=np.stack([np.where(north,gv.real,gu.real),np.where(north,-gv.imag,gu.imag),np.where(north,gu.real,-gv.real)],axis=1)
                L=(L-v*triple(v,L)[:,None])/length[:,None]
                for j in range(3):np.add.at(gq,f[:,j],b[j]*L)
        if not adj:return allm
        # Backpropagate the common base normalization (including both trace multipliers) and actual antipode scale.
        z=S.z;nb=S.c+(S.reg-S.vp)*z;db=S.vt*z;qb,t=stereo(nb,db)
        an,ad=stereoadj(nb,db,qb,t,gq);g=an*np.conj(z)
        gvp-=g.sum();gvt+=np.sum(ad*np.conj(z))
        ca=-.5*glog/np.conj(self.wo-self.wn);cb=.5*glog/np.conj(self.wo-self.ws)
        g[self.o]+=ca+cb;g[self.n]+=gwn-ca;g[self.s]+=gws-cb
        g[S.bd]+=gvp*np.conj(S.b0)+gvt*np.conj(S.b1)
        return physical_load(S,g,pface)

    def physical_gradient(self):
        if not hasattr(self,'gradient'):self.gradient,self.pressure=self._evaluate(self.weight*self.moments)
        return self.gradient

    def jvp(self,world_delta):
        return float(np.sum(self.physical_gradient()*world_delta))

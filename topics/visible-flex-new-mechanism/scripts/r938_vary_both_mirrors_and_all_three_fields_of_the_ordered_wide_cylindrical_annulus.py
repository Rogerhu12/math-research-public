"""Vary all three cylindrical fields on both mirrors and the open quarter with true two-sided geometry guards."""
import numpy as np
from scipy.spatial import cKDTree
import r938_register_the_two_wide_hard_rims_in_a_cylindrical_chart_with_controlled_azimuth_and_meridian_speed as cyl
import r938_make_one_whole_wide_bridge_from_the_two_released_mirrors_and_frequency_resolved_hard_rim_jets as cart


def vecmul(v,b):
    return np.stack([cyl.multiply(v[...,i],b) for i in range(3)],axis=-1)


def phider(graph,C,x,ph,field):
    r=[graph.rad(x,nu=i)/graph.L**i@C[field] for i in range(3)]
    z=np.stack([np.einsum('rk,ruk->ru',r[i],cyl.harmonic(ph[0],C.shape[-1],False,j+1),optimize=True)
                for i,j in cyl.JETS])
    # Azimuth variations have identically zero support wherever true outer controls differ.
    return cyl.compose_angle(z,ph)


class Layout:
    def __init__(self,graph,axes,hard,op,nx,nu,shift):
        self.graph=graph;self.op=op
        self.x=np.unique(np.r_[0.,1.,graph.br,(np.arange(nx)+shift)/(nx-1+2*shift)])
        self.u=np.unique(np.r_[0.,np.pi/2,(np.arange(nu)+shift)/(nu-1+2*shift)*np.pi/2])
        self.p=axes.at(self.x)[1][0,:,None]
        if self.p.min()<=0:raise ValueError('Nonpositive integrated target')
        self.B=5/graph.radius;self.n=len(self.x)*len(self.u)
        self.controls=[(field,row,k) for field in range(3) for row in graph.active
                       for k in range((1 if field==0 else 0),op['free_modes']+(1 if field==0 else 0))]
        self.static=[];self.norm=[]
        for j in range(2):
            P=hard[j,0,::op['hard_stride']];N=np.cross(hard[j,2,::op['hard_stride']],hard[j,1,::op['hard_stride']])
            N/=np.linalg.norm(N,axis=1)[:,None]
            for sz in (1,-1):
                sg=np.array([1.,1.,sz]);self.static.extend(P*sg);self.norm.extend(N*sg)
        self.static.extend(([0.,0.,op['pole_height']],[0.,0.,-op['pole_height']]))
        self.norm.extend(([0.,0.,1.],[0.,0.,-1.]))
        self.static=np.array(self.static);self.norm=np.array(self.norm)
        self.flips=np.array([[a,b,c] for a in (1.,-1.) for b in (1.,-1.) for c in (1.,-1.)])

    def full(self,C,jac=False):
        g=self.graph;x=self.x;u=self.u
        ph,ep,kp=g.components(x,u,C);eta=cyl.compose_angle(ep,ph);gap=cyl.compose_angle(kp,ph)
        W=cyl.spatial(ph,eta,gap,g.radius,g.lam)
        if not jac:return W
        P=[ph,eta,gap];sens=[];tiny=1e-23
        for i in range(3):
            fields=[v.astype(complex) if k==i else v for k,v in enumerate(P)]
            fields[i][0]+=1j*tiny
            sens.append(cyl.spatial(*fields,g.radius,g.lam).imag/tiny)
        sens[0]+=vecmul(sens[1],phider(g,C,x,ph,1))+vecmul(sens[2],phider(g,C,x,ph,2))
        rd=[g.rad(x,nu=i)/g.L**i for i in range(3)]
        deriv=[]
        for field,row,k in self.controls:
            a=u[None,:] if field==0 else ph[0]
            osc=[(2*k)**j*(np.sin if field==0 else np.cos)(2*k*a+j*np.pi/2) for j in range(3)]
            b=np.stack([rd[i][:,row,None]*osc[j] for i,j in cyl.JETS])
            if field!=0:b=cyl.compose_angle(b,ph)
            deriv.append(vecmul(sens[field],b))
        return W,np.asarray(deriv)

    def spectra(self,W):
        Y,T,U,A,C,D=W
        eg,II,N,area,lo,hi,kappa,supp=cart.geometry(W,self.p,self.B)
        return eg,N,area,lo,hi,kappa,supp

    def choose(self,W):
        eg,N,*_=self.spectra(W);ps=[]
        for i,(E,F,G) in enumerate(np.moveaxis(eg,0,1)):
            E=np.tile(E,2);G=np.tile(G,2);F=np.r_[F,-F]
            det=np.maximum(E*G-F*F,1.e-22)
            tr=(G[:,None]*E[None,:]+E[:,None]*G[None,:]-2*F[:,None]*F[None,:])/det[:,None]
            lam=(tr+np.sqrt(np.maximum(0.,tr*tr-4*det[None,:]/det[:,None])))/2
            a,b=np.unravel_index(np.argmax(lam),lam.shape)
            mat=lambda j:np.array([[E[j],F[j]],[F[j],G[j]]])
            L=np.linalg.inv(np.linalg.cholesky(mat(a)))
            _,U=np.linalg.eigh(L@mat(b)@L.T);v=L.T@U[:,-1]
            ps.append((a%len(self.u),b%len(self.u),1. if a<len(self.u) else -1.,1. if b<len(self.u) else -1.,*v))
        P,n=self.cloud(W[0],N);tree=cKDTree(P);pairs=[]
        for side in (-1,1):
            _,idx=tree.query(P+side*n/self.B,k=10)
            ii=np.broadcast_to(np.arange(len(P))[:,None],idx.shape).ravel();jj=idx.ravel()
            D=P[jj]-P[ii];l2=np.sum(D*D,axis=1);good=(ii!=jj)&(l2>1.e-19)
            ii=ii[good];jj=jj[good];D=D[good];l2=l2[good]
            d=(2*side/self.B*np.sum(n[ii]*D,axis=1)-l2)/(l2+self.op['chord_floor']**2)
            take=np.argsort(d)[-self.op['pair_rows']:]
            pairs.append((side,ii[take],jj[take]))
        return np.array(ps),pairs

    def cloud(self,Y,N):
        p=np.vstack(((Y.reshape(1,-1,3)*self.flips[:,None,:]).reshape(-1,3),self.static))
        n=np.vstack(((N.reshape(1,-1,3)*self.flips[:,None,:]).reshape(-1,3),self.norm))
        return p,n

    def values(self,W,cut):
        eg,N,area,lo,hi,k,support=self.spectra(W);E,F,G=eg
        if min(lo.ravel())<=1e-15:raise ValueError('Physical chart near numerical rank loss')
        h=np.linalg.norm(W[0],axis=-1)
        res=np.stack((.5*np.log(hi),.5*np.log(lo),.5*F/np.sqrt(E*G),
                      1.2*np.log(np.maximum(1.,-k[0]/self.B)),1.2*np.log(np.maximum(1.,k[1]/self.B)),
                      3*np.maximum(0.,.012-support)))
        p,pairs=cut;a,b=p[:,:2].astype(int).T;sa,sb,vt,vu=p[:,2:].T;i=np.arange(len(a))
        val=lambda j,sg:E[i,j]*vt**2+2*sg*F[i,j]*vt*vu+G[i,j]*vu**2
        phase=.5*np.log(val(b,sb)/val(a,sa))
        P,n=self.cloud(W[0],N);balls=[]
        for sg,ii,jj in pairs:
            D=P[jj]-P[ii];l2=np.sum(D*D,axis=1)
            balls.append((2*sg/self.B*np.sum(n[ii]*D,axis=1)-l2)/(l2+self.op['chord_floor']**2))
        v=dict(rms=float(np.sqrt(np.mean(res**2))),gram=float(max(np.max(hi-1),np.max(1-lo))),
               kappa=float(np.max(abs(k))),phase=float(np.expm1(2*max(phase))),
               balls=[float(z.max()) for z in balls],support=float(support.min()),
               min_area=float(area.min()),min_relative_metric=float(lo.min()),max_norm=float(h.max()))
        return (res,phase,np.stack(balls)),v

    def measures(self,C):
        W=self.full(C);return self.values(W,self.choose(W))[1]

    def direction(self,C):
        W,der=self.full(C,True);cut=self.choose(W);arrays,v=self.values(W,cut)
        weights=[]
        for j,r in enumerate(arrays):
            scale=[self.n,len(self.x),self.op['pair_rows']][j]
            w=np.minimum(4.,1.+np.abs(r)/max(.08,float(np.quantile(abs(r),.9))))/np.sqrt(scale)
            weights.append(w*[1.,.8,.85][j])
        def residual(T):
            a,_=self.values(T,cut)
            return np.concatenate([(w*(np.maximum(0.,x) if j==2 else x)).ravel() for j,(w,x) in enumerate(zip(weights,a,strict=True))])
        r=residual(W);delta=self.op['jac_h']
        A=np.stack([(residual(W+delta*d)-residual(W-delta*d))/(2*delta) for d in der],axis=1)
        scale=np.maximum(np.linalg.norm(A,axis=0),.01)
        J=A/scale;v=np.linalg.solve(J.T@J+self.op['damping']*np.eye(len(scale)),-J.T@r)/scale
        max_c=np.max(abs(v));caps=np.asarray(self.op['jet_trust'])
        field=np.einsum('a,ajsuk->jsuk',v,der,optimize=True)
        norms=np.max(np.linalg.norm(field,axis=-1),axis=(1,2))
        div=max(1.,np.max(norms/caps),max_c/self.op['coefficient_trust']);v/=div
        D=np.zeros_like(C)
        for index,a in zip(self.controls,v,strict=True):D[index]=a
        probe=self.full(C+delta*D);back=self.full(C-delta*D)
        error=np.linalg.norm((probe-back)/(2*delta)-field/div)/max(1.,np.linalg.norm(field/div))
        return D,dict(work_rows=len(r),columns=len(v),physical_jet_trust_factor=float(div),
                      maxima_before_trust=norms.tolist(),actual_directional_check=float(error))


def score(v,B):
    return v['rms']+.65*np.log1p(v['kappa']/B)+.55*np.log1p(v['phase'])+.7*np.log1p(v['gram'])+\
           .7*max(0.,-v['support'])+.5*sum(max(0.,a) for a in v['balls'])


def solve(graph,axes,hard,C,op,directed,save):
    work=Layout(graph,axes,hard,op,*op['work'],0.)
    hold=Layout(graph,axes,hard,op,*op['guard'],.379)
    def measure(c):return [g.measures(c) for g in (work,hold)]
    v=measure(C);trace=[];save(C,trace,v)
    for it in range(op['steps']):
        D,rep=work.direction(C);row=dict(direction=rep,trials=[]);trace.append(row)
        best=(max(score(y,work.B) for y in v),C,v,0.)
        for amp in op['fractions']:
            z=C+amp*D;gate=directed(z)
            if not gate['passed']:
                row['trials'].append(dict(amp=amp,gate=gate));continue
            rr=measure(z);cost=max(score(y,work.B) for y in rr)
            good=all(y['min_area']>=.87*w['min_area'] and y['kappa']<=1.06*w['kappa'] and
                     y['gram']<=1.05*w['gram']+.001 and y['phase']<=1.12*w['phase']+.003
                     for y,w in zip(rr,v,strict=True))
            row['trials'].append(dict(amp=amp,gate=gate,actual=rr,cost=cost,accepted_by_geometry=good))
            if good and cost<best[0]-1.e-8:best=(cost,z,rr,amp)
        _,C,v,row['selected']=best;save(C,trace,v)
        if not row['selected']:break
    return C,trace,v

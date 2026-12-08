"""Enrich the Green trial space on the unchanged physical and material sphere, cross-testing both actual quadratures."""
import json
import sys
import shutil
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.integrate import solve_ivp
from numpy.polynomial.legendre import leggauss
from numpy.polynomial import Polynomial
from joined_material import member
from curvature_radial_weight import CurvatureMetric
from curved_material_quadratic import solve
from signed_fitted_height import BLOCKS
from frozen_shape_step import save_report

Q,GW=leggauss(3);Q=(Q+1)/2;GW=GW/2
BASIS={}
for degree in (2,3):
    nodes=np.arange(degree+1)/degree
    basis=[]
    for j in range(degree+1):
        v=Polynomial.fromroots(np.delete(nodes,j));basis.append(v/v(nodes[j]))
    BASIS[degree]=basis

def lagrange(p,q):
    return (np.stack([b(q) for b in BASIS[p]],axis=-1),
            np.stack([b.deriv()(q) for b in BASIS[p]],axis=-1))


class RadialPrimitive:
    def __init__(self,g):
        self.g=g;self.end=[]
        integral=0.
        for lo,hi in zip(g.edges,g.edges[1:]):
            def derivative(t,Y):
                a=np.log(5.)+2*np.log1p(g.g*t)+g.basis(t)@g.coeff
                return [np.exp(a)]
            ans=solve_ivp(derivative,(lo,hi),[integral],rtol=2.3e-14,atol=1e-16,
                          method='DOP853',max_step=(hi-lo)/8,dense_output=True)
            if not ans.success:raise ArithmeticError(ans.message)
            integral=ans.y[0,-1];self.end.append(ans.sol)
        self.all=integral; self.core=5*g.t0*(1+g.g*g.t0+(g.g*g.t0)**2/3)
        self.hlim=g.R**2*(g.v0+.5*(self.core+integral))
    def F(self,v):
        g=self.g;vv=np.abs(np.asarray(v));t=np.exp(-2*np.maximum(vv-g.v0,0.))
        a=np.log(5.)+2*np.log1p(g.g*t)+g.basis(np.maximum(t,g.t0))@g.coeff
        return np.where(vv<=g.v0,g.R**2,g.R**2*t*np.exp(a))
    def H(self,v):
        g=self.g;v=np.asarray(v);vv=abs(v);t=np.exp(-2*np.maximum(vv-g.v0,0.))
        ii=np.clip(np.searchsorted(g.edges,t,side='right')-1,0,len(g.edges)-2)
        val=np.empty_like(t)
        for k in np.unique(ii):
            mask=ii==k;sel=t[mask]
            val[mask]=np.where(sel<g.t0,5*sel*(1+g.g*sel+(g.g*sel)**2/3),
                       self.core+self.end[k](np.maximum(sel,g.t0))[0])
        return np.sign(v)*np.where(vv<=g.v0,g.R**2*vv,self.hlim-.5*g.R**2*val)


class Grid:
    def __init__(self,lv,pa,pr):
        self.lv=lv;self.pa=pa;self.pr=pr;self.ang=lv['angles'];self.nx=len(self.ang)-1
        self.rad=[np.asarray(lv[k]) for k in BLOCKS[:8]]
        self.offset=np.r_[0,np.cumsum([len(x)-1 for x in self.rad])]
        self.nang=pa*self.nx;self.tail=self.nang*pr*self.offset[-1];self.n=self.tail+1
    def ids(self,block,row,ia):
        a=(self.pa*ia[:,None]+np.arange(self.pa+1)[None,:])%self.nang
        rr=self.pr*(self.offset[block]+row)+np.arange(self.pr+1)
        ids=rr[None,:,None]*self.nang+a[:,None,:]
        return np.minimum(ids.reshape(len(ia),-1),self.tail)
    def quadrature(self):
        ptr=0;nx=self.nx;dx=np.diff(self.ang)
        x=(self.ang[:-1,None]+dx[:,None]*Q).ravel()
        for b,ys in enumerate(self.rad):
            for j,(lo,hi) in enumerate(zip(ys,ys[1:])):
                dt=hi-lo
                for k,qt in enumerate(Q):
                    sl=slice(ptr,ptr+3*nx);ptr+=3*nx
                    w=dt*GW[k]*(dx[:,None]*GW).ravel()
                    yield b,j,k,x,lo+dt*qt,w,self.lv['A'][sl],self.lv['area'][sl]
        if ptr!=len(self.lv['area']):raise ArithmeticError('full world metric source not exhausted')
    def basis_at(self,b,row,x,t):
        ia=np.clip(np.searchsorted(self.ang,x,'right')-1,0,self.nx-1)
        dx=np.diff(self.ang)[ia];lo=self.rad[b][row];dt=self.rad[b][row+1]-lo
        a,da=lagrange(self.pa,(x-self.ang[ia])/dx);v,dv=lagrange(self.pr,(t-lo)/dt)
        val=(v[None,:,None]*a[:,None,:]).reshape(len(x),-1)
        ds=(v[None,:,None]*(da/dx[:,None])[:,None,:]).reshape(len(x),-1)
        dh=((dv/dt)[None,:,None]*a[:,None,:]).reshape(len(x),-1)
        return self.ids(b,row,ia),val,np.stack((ds,dh),axis=2)
    def at(self,c,b,x,t,second=None):
        k=int(np.clip(np.searchsorted(self.rad[b],t,'right')-1,0,len(self.rad[b])-2))
        ids,v,dv=self.basis_at(b,k,x,t)
        values=np.einsum('ni,ni->n',c[ids],v);du=np.einsum('ni,nij->nj',c[ids],dv)
        dh=None if second is None else np.einsum('ni,nij->nj',second[ids],dv)
        return values,du,dh
    def ritz(self):
        # Local polynomial spaces Q(2,3) or Q(3,2). The unchanged three-by-three rule
        # detects a nonconstant gradient in either space on every material rectangle.
        rr=[];cc=[];vv=[];nx=self.nx;nd=(self.pr+1)*(self.pa+1)
        for b,j,k,x,t,w,A,_ in self.quadrature():
            ids,val,B=self.basis_at(b,j,x,t);ids=ids[::3]
            partial=np.einsum('nix,nxy,njy,n->nij',B,A,B,w,optimize=True).reshape(nx,3,nd,nd).sum(1)
            if k==0:block=partial
            else:block+=partial
            if k==2:
                rr.append(np.repeat(ids,nd,axis=1).ravel().astype(np.int32))
                cc.append(np.tile(ids,(1,nd)).ravel().astype(np.int32))
                vv.append(block.ravel())
        K=sparse.coo_matrix((np.concatenate(vv),(np.concatenate(rr),np.concatenate(cc))),
                            shape=(self.n,self.n)).tocsc()
        rhs=np.zeros(self.n);rhs[self.tail]=2*np.pi
        c=solve(K,rhs,np.arange(self.nang))
        defect=float(np.max(abs((K@c-rhs)[self.nang:])))
        if defect>3.e-7:raise ArithmeticError(('expanded weak residual',defect))
        return c,defect


def audit(source,c,check,g):
    prim=g.H(c);groups=[];mass=0.;interp=0.;world_area=0.;stats=np.zeros(2)
    maxe=0.;peak=[];cross={}
    for b,j,k,x,t,w,A,area in check.quadrature():
        u,du,dh=source.at(c,b,x,t,prim)
        flux=np.einsum('nij,nj->ni',A,du);speed=np.einsum('ni,ni->n',flux,du)
        if np.min(speed)<=0:raise ArithmeticError('nonpositive new Green speed at an actual integration point')
        density=g.F(u)*speed
        raw=w@density;discrete=w@np.einsum('ni,ni->n',flux,dh)
        if k==0:groups.append([b,j,0.,0.])
        groups[-1][2]+=raw;groups[-1][3]+=discrete
        mass+=raw;interp+=discrete;world_area+=w@area
        e=np.log(density/area)
        for ip,p in enumerate((2,6)):stats[ip]+=(w*area)@(np.exp(np.maximum(e,0))*e**p)
        ii=int(np.argmax(abs(e)))
        if abs(e[ii])>maxe:maxe=float(abs(e[ii]));peak=[b,j,float(x[ii]),float(t),float(e[ii])]
    avg=2*np.pi*g.hlim;end=2*np.pi*g.H(np.array([c[-1]]))[0]
    order=sorted(groups,key=lambda v:abs(v[2]-v[3]),reverse=True)
    return dict(area_prediction=mass,analytic_target_area=avg,physical_area=world_area,
                target_minus_prediction=avg-mass,ideal_pole_tail=avg-end,
                discrete_weak_defect=end-interp,nonlinear_chain_error=interp-mass,
                split_closure=(avg-mass)-((avg-end)+(end-interp)+(interp-mass)),
                sixth=float((stats[1]/world_area)**(1/6)),second=float(np.sqrt(stats[0]/world_area)),
                sup_quadrature=maxe,peak=peak,most_active_radial_material_cells=order[:6],
                per_chart_chain_error={BLOCKS[b]:sum(a[3]-a[2] for a in groups if a[0]==b) for b in range(8)})


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    parent=root/str(cfg['physical_archive']);g=CurvatureMetric()
    with np.load(member(parent,'one-positive-curvature-screened-material-weight-for-all-real-sphere-steps.npz')) as a:
        if not np.array_equal(a['knots'],g.knots):raise ArithmeticError('material metric changed')
        g.coeff[:]=a['coeff']
    weight=RadialPrimitive(g)
    if not 107.1788843<2*np.pi*weight.hlim<107.2475005:raise ArithmeticError('one-dimensional target primitive')
    lv=[]
    for j in range(2):
        with np.load(member(parent,f'closed-sphere-two-measure-Green-fields-and-current-loads-{j}.npz')) as z:
            lv.append({k:z[k] for k in ['angles','area','A','green',*BLOCKS[:8]]})
    partial=root/str(cfg['resume_quadrature_archive']) if cfg.get('resume_quadrature_archive') else None
    report_name='chain-rule-tail-and-independent-physical-area-prices.json'
    record=[] if partial is None else json.loads(member(partial,report_name).read_text())
    check=[Grid(x,2,2) for x in lv]
    for previous in record:
        print('RESTORED_EXISTING_EXACT_AREA_ROW',json.dumps(previous),flush=True)
    for j,base in enumerate(check):
        args=[(base,lv[j]['green'],None)]
        for pa,pr in cfg['new_conforming_orders']:
            trial=Grid(lv[j],pa,pr)
            name=f'new-conforming-Green-solution-{j}-angular-{pa}-radial-{pr}.npz'
            cached=[] if partial is None else list(partial.rglob(name))
            if len(cached)>1:raise ArithmeticError(('ambiguous completion',name))
            if cached:
                with np.load(cached[0]) as z:c=z['green']
                err=None;shutil.copyfile(cached[0],out/name)
                print('RESTORED_COMPLETE_RITZ_FIELD_WITHOUT_SOLVING',name,len(c),flush=True)
            else:
                c,err=trial.ritz()
                np.savez_compressed(out/name,green=c,angles=trial.ang,
                                    angular_order=pa,radial_order=pr,**{k:lv[j][k] for k in BLOCKS[:8]})
            args.append((trial,c,err))
        for trial,c,err in args:
            for k,test in enumerate(check):
                if any(z['source_level']==j and z['verification_level']==k and list(z['order'])==[trial.pa,trial.pr] for z in record):continue
                m=audit(trial,c,test,weight)
                if k==j and abs(m['discrete_weak_defect'])>1e-7:raise ArithmeticError(('chain-rule Galerkin identity',j,k,m))
                row=dict(source_level=j,verification_level=k,order=[trial.pa,trial.pr],dofs=int(trial.n),residual=err,**m)
                record.append(row)
                save_report(out,'chain-rule-tail-and-independent-physical-area-prices.json',record)
                print('SAME_WORLD_GREEN_RITZ_AND_INDEPENDENT_ACTUAL_QUADRATURE',json.dumps(row),flush=True)

if __name__=='__main__':main()

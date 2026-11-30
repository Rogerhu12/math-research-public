"""Couple both finite rigid-registration signs to the full Cartesian Gram and curvature problem."""
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from r935_finite_curvature_cones_in_the_measured_tangent_plane import Section,hessian
from r935_displacement_for_two_cartesian_endpoint_arrays_and_the_davenport_pencils import OrbitCut
from r935_free_translated_caps_and_cartesian_fields_over_a_measured_shell import Mesh
from r935_matched_material_motion_and_unlabelled_body_inertia_on_the_equatorial_shell import material_displacement


class CartesianSection(Section):
    def __init__(self,C,M):
        self.C=C;self.ids=np.r_[C.upper,C.lower];self.half=len(C.upper);self.Y=C.Y[self.ids]
        T=self.Y[:,1:3];self.L=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
        self.e=self.L@T;self.n=np.cross(self.e[:,0],self.e[:,1])
        self.M=np.tile(np.repeat(np.linalg.inv(np.linalg.cholesky(M)),len(C.grid.p),axis=0),(2,1,1))
        u,_,v=np.linalg.svd(self.M@T,full_matrices=False);self.U=u@v
        projected=np.einsum('nia,nabz,njb->nijz',self.L,hessian(self.Y),self.L)
        self.gamma=np.einsum('nijz,nkz->nijk',projected,self.e)
        self.design=C.basis;self.fields=C.basis.jet(C.y[self.ids],C.p[self.ids])
    def delta(self,v):
        q=v.reshape(2,self.design.n,3)
        return np.concatenate([np.einsum('nkj,kz->njz',self.fields[s*self.half:(s+1)*self.half],q[s]) for s in (0,1)])


class Shift:
    def __init__(self,C):
        self.n=C.basis.n;self.field=C.basis.jet(C.y,C.p)[:,:,0];self.side=C.bottom.astype(int)
    def __call__(self,v):
        q=v.reshape(2,self.n,3);r=np.empty((len(self.side),3))
        for j in (0,1):
            ii=np.flatnonzero(self.side==j);r[ii]=self.field[ii]@q[j]
        return r


def true_mesh(S,g,p):
    return S.book.unit('current measured physical mesh used by the finite displacement pencils',
             [S.tag(),g.id,float(p)],lambda:Mesh(S,g,float(p)))


def anchors(S,grids,phases,reg):
    out=[]
    for g in grids:
        zero=true_mesh(S,g,0.);by={}
        for p in phases:
            if p==0:continue
            C=true_mesh(S,g,p)
            info=S.book.unit('material matching on both components of O(3) for the complete two-branch shell',
                [S.tag(),g.id,float(p),reg],lambda:material_displacement(zero.Y[:,0],C.Y[:,0],reg))
            by[float(p)]=(C,info)
        out.append((zero,by))
    # The same time must carry both signs. Require one common working time across the two grids as well.
    phase=max(out[0][1],key=lambda p:min(x[1][p][1]['lower'] for x in out))
    return phase,[(X,by[phase][0],by[phase][1]) for X,by in out]


def fit(S,gs,ph,physical,c,D,macro_anchor):
    cfg=c['finite_davenport'];soc=c['finite_curvature']
    beta,parents=anchors(macro_anchor,gs,ph,c['registered_motion'])
    orbit=[];sections=[]
    for g,(A,B,info) in zip(gs,parents):
        X=true_mesh(S,g,0.);Y=true_mesh(S,g,beta)
        orbit.append(OrbitCut(X,Y,A,B,info,cfg['ratio'],Shift(X)))
        M=S.base.reference(g.y)['M']
        sections.extend(CartesianSection(true_mesh(S,g,p),M) for p in ph)
    names=('gram_upper','gram_lower','plane_lower','tilt','curvature_cone','curvature','ball','inner_diameter','rigid_component')
    slots={k:i for i,k in enumerate(names)};weights=np.asarray(cfg['weights'])
    n=S.basis.count;G=[];H=[];history=[]
    def add(k,off,a):
        row=np.zeros(n+len(names));row[:n]=a;row[n+slots[k]]=-1;G.append(row);H.append(-off)
    for batch in physical:
        for k,val,a in batch:
            if k in slots:add(k,val,a)
    def oracle(v):
        peaks={};rigid=[]
        for sec in sections:
            cuts,pk=sec.supports(v,soc,soc['curvature_ratio']/(.1*D),cfg['cuts_per_half'])
            for k,off,a in cuts:add(k,off,a)
            for k,z in pk.items():peaks[k]=max(peaks.get(k,-np.inf),z)
        for problem in orbit:
            cuts,doc=problem.cut(v);rigid.extend(doc)
            for k,off,a in cuts:
                add(k,off,a)
                peaks[k]=max(peaks.get(k,-np.inf),float(off+a@v))
        for batch in physical:
            for k,val,a in batch:
                if k in slots:peaks[k]=max(peaks.get(k,-np.inf),float(val+a@v))
        return sum(weights[slots[k]]*max(0.,z) for k,z in peaks.items()),peaks,rigid
    zero=np.zeros(n);f0,p0,r0=oracle(zero)
    # These physical controls include three free translations at each cap and all interior spline columns.
    each=np.r_[np.full(3,cfg['cap_unit']),np.full(S.basis.side_count-3,cfg['bulk_unit'])]
    scale=np.tile(each,2);bounds=list(zip(-scale,scale))+[(0.,None)]*len(names)+[(0.,None)]*n
    I=sparse.eye(n);A=sparse.hstack((sparse.vstack((I,-I)),sparse.csr_matrix((2*n,len(names))),-sparse.vstack((I,I))))
    A=sparse.vstack((A,sparse.hstack((sparse.csr_matrix((1,n+len(names))),sparse.csr_matrix((1/scale)[None])))),format='csr')
    obj=np.r_[np.zeros(n),weights,cfg['l1_cost']/scale]
    best=None;score=float('inf')
    for it in range(cfg['rounds']):
        cuts=sparse.hstack((sparse.csr_matrix(np.asarray(G)),sparse.csr_matrix((len(H),n))))
        result=linprog(obj,A_ub=sparse.vstack((cuts,A),format='csr'),
                  b_ub=np.r_[H,np.zeros(2*n),cfg['l1_budget']],bounds=bounds,method='highs',
                  options={'time_limit':cfg['lp_seconds']})
        if result.x is None:
            history.append(dict(status=int(result.status),reason=result.message));break
        v=result.x[:n];full,pk,signs=oracle(v);full+=cfg['l1_cost']*np.sum(abs(v)/scale)
        history.append(dict(iteration=it,relaxation=float(result.fun),full=float(full),peaks=pk,parity_rows=signs))
        if full<score:best,score=v.copy(),full
        if result.success and full<=result.fun+cfg['tolerance']:break
    return best,dict(phase=beta,center=f0,center_peaks=p0,center_parities=r0,
                anchor=macro_anchor.tag(),rings=len(sections),records=history,full_continuous_qualification=False)

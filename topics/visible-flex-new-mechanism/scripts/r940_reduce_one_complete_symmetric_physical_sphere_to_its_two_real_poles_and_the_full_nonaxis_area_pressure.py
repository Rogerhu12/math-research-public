"""Two real Poisson components followed by the genuine fixed-pole, antipodal spherical-density objective."""
import numpy as np
from scipy.spatial import cKDTree
import itertools


class StaticArea:
    """A solved closed simple-pole surface; derivatives assume actual motion vanishes on the source patch.

    Its complete material moment objective is approximated using finite order L and the supplied mesh.
    nodal_gradient is for raw Poisson values. Corrected charts are independently repriced after each trial.
    """
    def __init__(self, surface, order, harmonic_integrals, flux_to_world, chart_correct):
        self.S=surface;self.L=order;self.bulk=harmonic_integrals;self.flux_to_world=flux_to_world
        z=surface.z;raw=surface.reg;c=surface.c
        ij=np.array([len(z)-2,len(z)-1])
        self.pn=int(ij[np.argmax(surface.v[ij,1])]);self.ps=int(ij[np.argmin(surface.v[ij,1])])
        self.opposite=int(surface.verts[np.argmin(abs(surface.rows-len(surface.ww)//2)),np.argmin(abs(surface.s-surface.period/4))])
        self.nu=c+(raw-raw[self.pn])*z;self.den=c+(raw-raw[self.ps])*z
        self.paired=self.nu[self.opposite]/self.den[self.opposite]
        if abs(self.paired)<1e-12:raise ValueError("Central antipode coincides with an axis pole")
        self.scale=1/np.sqrt(abs(self.paired));self.num=self.scale*self.nu
        prod=self.num*np.conj(self.den);self.denom=abs(self.num)**2+abs(self.den)**2
        self.qraw=np.stack([2*prod.real,2*prod.imag,abs(self.num)**2-abs(self.den)**2],axis=1)/self.denom[:,None]
        forbid=np.zeros(len(z),bool);forbid[[self.pn,self.ps,self.opposite]]=True;forbid|=abs(z)<1e-10
        self.q,self.chart=chart_correct(self.qraw,surface.f,forbid)
        seq=np.array([(l,m) for l in range(order+1) for m in range(-l,l+1)])
        self.weight=(seq[:,1]!=0)*np.exp(-.09*seq[:,0]**2)/(1+seq[:,0])**2
        self.raw_moments=self.bulk(self.qraw,surface.f,surface.area,order)[0]
        self.moments=self.bulk(self.q,surface.f,surface.area,order)[0] if self.chart['changed_vertices'] else self.raw_moments.copy()
        self.value=float(.5*self.moments@(self.weight*self.moments))
        self.raw_value=float(.5*self.raw_moments@(self.weight*self.raw_moments))

    def nodal_gradient(self):
        if hasattr(self,'gradient'):return self.gradient
        S=self.S;n,d,Q,tot=self.num,self.den,self.qraw,self.denom;z=S.z
        _,load,self.pressure=self.bulk(Q,S.f,S.area,self.L,self.weight*self.raw_moments)
        def vary(dn,dd):
            pp=dn*np.conj(d)+n*np.conj(dd)
            v=np.stack([2*pp.real,2*pp.imag,2*np.real(np.conj(n)*dn-np.conj(d)*dd)],axis=1)
            v-=Q*(2*np.real(np.conj(n)*dn+np.conj(d)*dd))[:,None]
            return np.einsum('ij,ij->i',load,v)/tot
        a=vary(self.scale*z,0)+1j*vary(1j*self.scale*z,0)
        b=vary(0,z)+1j*vary(0,1j*z)
        g=a+b;g[self.pn]-=a.sum();g[self.ps]-=b.sum()
        scale_load=-.5*vary(n,0).sum()
        c=scale_load*np.conj(z[self.opposite]/self.nu[self.opposite])
        e=-scale_load*np.conj(z[self.opposite]/self.den[self.opposite])
        g[self.opposite]+=c+e;g[self.pn]-=c;g[self.ps]-=e
        self.gradient=self.flux_to_world(S,g,self.pressure)[0]
        return self.gradient

    def jvp(self, world_vertex_increment):
        return float(np.sum(self.nodal_gradient()*world_vertex_increment))

    def save(self,path):
        np.savez_compressed(path,material_rows=self.S.rows,material_angle_ids=self.S.angs,raw_unit_sphere=self.qraw,
                            repaired_unit_sphere=self.q,raw_moments=self.raw_moments,moments=self.moments,
                            nonaxis_weights=self.weight,regular_complex_part=self.S.reg,nodal_world_gradient=self.nodal_gradient(),
                            signed_face_pressure=self.pressure,physical_poles=[self.pn,self.ps],paired=self.paired,radius_scale=self.scale)


def symmetric_columns(x,grad,bad,radii):
    tree=cKDTree(x);avoid=cKDTree(bad)
    signs=np.array(list(itertools.product([-1.,1.],repeat=3)))
    candidates=np.arange(0,len(x)-2,11)
    candidates=candidates[(x[candidates]>=0).all(axis=1)]
    clear=np.stack([avoid.query(x[candidates]*v)[0] for v in signs]).min(axis=0)
    pool=[]
    for R in radii:
        for i in candidates[clear>1.09*R]:
            c=x[i];b=np.zeros(3)
            for sign in signs:
                ids=tree.query_ball_point(c*sign,R);dx=x[ids]-c*sign
                ww=np.maximum(0,1-np.einsum('ij,ij->i',dx,dx)/R**2)**5
                b+=sign*(ww@grad[ids])
            norm=np.linalg.norm(b)
            if norm>1e-10:pool.append((norm*R**2,c.copy(),R,-b/norm,norm))
    selected=[]
    for _,c,R,v,b in sorted(pool,key=lambda p:-p[0]):
        if any(np.linalg.norm(c-cc)<R+rr for cc,rr,*_ in selected):continue
        selected.append((c,R,v,b))
        if len(selected)>=16:break
    if not selected:raise ValueError("No free complete symmetry orbit")
    expanded=[(c*sg,R,v*sg,b) for c,R,v,b in selected for sg in signs]
    return expanded,-sum(R**2*b for c,R,v,b in selected)

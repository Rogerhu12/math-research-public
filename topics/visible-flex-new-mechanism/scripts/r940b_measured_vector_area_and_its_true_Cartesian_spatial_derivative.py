"""Material parallels, their oriented spherical area, and true Cartesian directions on R940B."""
import numpy as np
from r940b_tilted_blind_cap_and_curved_tube_physical_two_jets import L
from r940b_exact_screw_frames_and_full_circle_Gaussian_acceleration import target_K,pulse
from r940b_full_latitude_length_centers_and_physical_second_derivatives import target_radius
from r940b_returned_vertical_spine_and_registered_equal_length_meridians import density
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def dot(a,b):
    return np.sum(a*b,axis=-1)


def ring_integrands(y,v=None):
    _,T,P,_,TP,PP=np.moveaxis(y,-2,0)
    J=np.cross(T,P)
    Jp=np.cross(TP,P)+np.cross(T,PP)
    jj=dot(J,J)[...,None]
    if np.any(jj<=1e-15) or not np.all(np.isfinite(jj)):
        raise ArithmeticError('singular normal field in oriented circle integral')
    A=np.cross(J,Jp)/jj
    N=J/np.sqrt(jj)
    if v is None:return A,N
    _,dT,dP,_,dTP,dPP=np.moveaxis(v,-2,0)
    dJ=np.cross(dT,P)+np.cross(T,dP)
    dJp=np.cross(dTP,P)+np.cross(TP,dP)+np.cross(dT,PP)+np.cross(T,dPP)
    rel=dot(J,dJ)[...,None]/jj
    return (np.cross(dJ,Jp)+np.cross(J,dJp))/jj-2*A*rel,dJ/np.sqrt(jj)-N*rel


class Flux:
    """One finite rule on a fixed annulus. Boundary and interior samples are separate."""
    def __init__(self,surface,fields,order):
        self.edges=np.unique(np.r_[np.linspace(0,L,27),.1,.12325,4.397058823529411,4.72675,4.75])
        h=np.diff(self.edges);mid=(self.edges[:-1]+self.edges[1:])/2
        gauss,w=np.polynomial.legendre.leggauss(4)
        inn=mid[:,None]+h[:,None]*gauss/2
        self.nodes=np.r_[self.edges,inn.ravel()]
        self.weights=w[None,:]*h[:,None]/2*target_K(inn.ravel()).reshape(inn.shape)
        self.weights*=density(inn.ravel()).reshape(inn.shape)*target_radius(inn.ravel(),'tube')[0].reshape(inn.shape)
        self.order=order
        a,b=np.meshgrid(self.nodes,2*np.pi*np.arange(order)/order,indexing='ij')
        self.y=surface.six('tube',a.ravel(),b.ravel()).reshape(len(self.nodes),order,6,3)
        self.columns=[f.six('tube',a.ravel(),b.ravel()).reshape(self.y.shape) for f in fields]

    def parts(self,y,v=None):
        vec,n=ring_integrands(y,v)
        nedge=len(self.edges)
        areas=np.pi*np.mean(vec[:nedge],axis=1)
        normals=np.mean(n[nedge:],axis=1).reshape(len(self.weights),-1,3)
        charges=2*np.pi*np.sum(self.weights[...,None]*normals,axis=1)
        expected=areas[0]+np.vstack([np.zeros(3),np.cumsum(charges,axis=0)])
        return areas,expected

    @measured('evaluate_true_material_circle_vector_area_and_target_residual')
    def value(self,q,details=False):
        y=self.y.copy()
        for a,col in zip(q,self.columns,strict=True):
            if a:y+=a*col
        A,E=self.parts(y);r=A-E
        if not details:return r
        sizes=np.linalg.norm(r,axis=1);j=int(np.argmax(sizes))
        return dict(angular_order=self.order,radius=self.edges,area_vectors=A,
            normal_weighted_target=E,reference_integration='four Gauss nodes per listed interval',
            worst_residual=float(sizes[j]),worst_t=float(self.edges[j]),
            rms=float(np.sqrt(np.mean(sizes**2))),maximum_from_initial=float(np.max(np.linalg.norm(A-A[0],axis=1))),
            exact_isometry_total_variation_upper=.04,finite_only=True)

    @measured('actual_vector_area_residual_and_Cartesian_shape_derivative_on_one_material_rule')
    def gradient(self,q):
        y=self.y.copy()
        for a,col in zip(q,self.columns,strict=True):
            if a:y+=a*col
        A,E=self.parts(y);J=[]
        for col in self.columns:
            a,b=self.parts(y,col);J.append((a-b).ravel())
        return (A-E).ravel(),np.stack(J,axis=1)


@measured('physical_normals_on_complete_material_parallels_and_four_radial_Gauss_nodes')
def build_flux(surface,fields,order):
    return Flux(surface,fields,order)


def suggestions(flux,q):
    r,J=flux.gradient(q);d=np.cos(np.arange(len(q))+.4);d/=np.linalg.norm(d)
    check=[]
    for h in (2e-4,1e-4,5e-5):
        fd=(flux.value(q+h*d)-flux.value(q-h*d)).ravel()/(2*h)
        check.append(float(np.max(abs(fd-J@d))/max(1.,np.max(abs(fd)))))
    if not all(np.isfinite(check)) or min(check)>2e-5:
        return [],dict(FD=check,available=False)
    choices=[]
    for damp in (.08,.35):
        a=np.linalg.lstsq(np.vstack([J,damp*np.eye(len(q))]),np.r_[-r,np.zeros(len(q))],rcond=1e-10)[0]
        if np.linalg.norm(a)>1e-8:
            a/=max(1.,np.max(abs(a))/.85)
            choices.append(('signed-vector-area-'+str(damp),a))
    return choices,dict(FD=check,residual_norm=float(np.linalg.norm(r)),singular_values=np.linalg.svd(J,compute_uv=False),
                        available=True)


@measured('construct_full_rigid_latitude_spatial_screws_from_oriented_areas')
def normal_screws(flux):
    # Pick a finite combination of actual SE(3) interval generators. A sphere
    # area rotates with its whole latitude for constant motions. A t-dependent
    # motion also changes its surface normal, so recompute every physical value.
    A,E=flux.parts(flux.y);arms=np.cross(A,E)/(dot(A,A)[:,None]+.02)
    cuts=np.array([0.,1.3,2.65,4.1,5.15,L])
    endpoints=np.stack([np.interp(cuts,flux.edges,arms[:,j]) for j in range(3)],axis=1)
    endpoints-=endpoints[0].copy()
    center=np.mean(flux.y[:len(flux.edges),:,0],axis=1)
    inputs=np.zeros((len(cuts)-1,7))
    for i,(lo,hi) in enumerate(zip(cuts[:-1],cuts[1:],strict=True)):
        I=float(pulse(np.array([hi]),lo,hi)[0][0])
        w=(endpoints[i+1]-endpoints[i])/I
        c=np.array([np.interp((lo+hi)/2,flux.edges,center[:,j]) for j in range(3)])
        ref=np.array([0.,0.,-(lo+hi)/2])
        inputs[i,:3]=np.cross(w,ref-c)
        inputs[i,3:6]=w
    return cuts,inputs

@measured('coupled_true_registered_Gram_and_oriented_normal_area_spatial_system')
def joined_directions(data,flux,q):
    from scipy.optimize import linprog
    specs,info=suggestions(flux,q)
    if not info['available']:return specs,info
    rflux,Jflux=flux.gradient(q)
    y=data.y+data.z@q
    V=y[:,1:3]/np.sqrt(data.g)[:,:,None]
    B=data.z[:,1:3]/np.sqrt(data.g)[:,:,None,None]
    H=V@V.swapaxes(1,2)
    dH=np.einsum('nak,nbkd->nabd',V,B,optimize=True)
    dH+=np.swapaxes(dH,1,2).copy()
    eig,U=np.linalg.eigh(H);err=eig-1.
    J=np.einsum('nai,nabd,nbi->nid',U,dH,U,optimize=True)
    for w in (.015,.10):
        vals=[];grads=[]
        for part in data.slices:
            e=err[part];j=J[part]
            weight=(.08+np.max(abs(e),axis=1)**3) / len(e)
            vals.append((e*np.sqrt(weight)[:,None]).ravel())
            grads.append((j*np.sqrt(weight)[:,None,None]).reshape(-1,len(q)))
        vals.append(np.sqrt(w/len(rflux))*rflux)
        grads.append(np.sqrt(w/len(rflux))*Jflux)
        a=np.linalg.lstsq(np.vstack(grads+[.035*np.eye(len(q))]),np.r_[-np.concatenate(vals),np.zeros(len(q))],rcond=1e-10)[0]
        if np.all(np.isfinite(a)) and np.linalg.norm(a)>1e-8:
            a/=max(1.,np.max(abs(a))/.85);specs.append(('full-spectrum-and-flux-'+str(w),a))
    v=[];G=[]
    for part in data.slices:
        e=err[part];j=J[part]
        ix=np.argsort(np.max(abs(e),axis=1))[-100:]
        v.append(e[ix].ravel());G.append(j[ix].reshape(-1,len(q)))
    v=np.concatenate(v);G=np.vstack(G)
    nj=G.shape[1];one=-np.ones((len(G),1))
    z=linprog(np.r_[np.zeros(nj),1.],A_ub=np.vstack([np.c_[G,one],np.c_[-G,one]]),
        b_ub=np.r_[-v,v],bounds=[(-.55,.55)]*nj+[(0,None)],method='highs')
    if z.success:specs.append(('active-spectral-faces',z.x[:-1]))
    return specs,info

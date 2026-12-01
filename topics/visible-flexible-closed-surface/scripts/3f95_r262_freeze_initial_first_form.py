"""A separately identified fixed reference induced by a specified phase-zero embedding."""
from fractions import Fraction
import hashlib
import json
from pathlib import Path

import numpy as np


def digest(array):
    return hashlib.sha256(np.ascontiguousarray(array,dtype='<f8').tobytes()).hexdigest()


def initial_expansion(coefficients):
    """Sum the exact binary controls with the endpoint Legendre signs."""
    c=np.asarray(coefficients)
    if c.dtype!=np.float64 or c.ndim!=4 or c.shape[-1]!=3 or not np.isfinite(c).all():
        raise ValueError('finite binary64 time/radial/angular/Cartesian controls required')
    layers=[]
    for at in np.ndindex(c.shape[1:]):
        q=sum(((-1)**i*Fraction(float(c[(i,*at)])) for i in range(len(c))),Fraction())
        i=0
        while q:
            value=float(q)
            if value==0 or not np.isfinite(value):
                raise ArithmeticError('phase-zero expansion is not representable')
            if i==len(layers):
                layers.append(np.zeros(c.shape[1:],dtype='<f8'))
            layers[i][at]=value
            q-=Fraction(value)
            i+=1
    if not layers:
        layers.append(np.zeros(c.shape[1:],dtype='<f8'))
    expansion=np.stack(layers)
    expansion.setflags(write=False)
    return expansion


class FrozenInitialForm:
    def __init__(self,space,coefficients,basis,source_archive_sha):
        if len(source_archive_sha)!=64 or any(c not in '0123456789abcdef' for c in source_archive_sha):
            raise ValueError('literal source archive SHA-256 required')
        if coefficients.shape!=space.shape:
            raise ValueError('controls and registered spatial basis disagree')
        signs=(-1.)**np.arange(coefficients.shape[0])
        if not np.array_equal(space.time([0.])[0],signs):
            raise ValueError('source time expansion does not have the specified Legendre endpoint')
        self.old=space.reference
        self.space=space
        self.basis=basis
        self.expansion=initial_expansion(coefficients)
        self.definition=dict(kind='complete-induced-first-form-frozen-at-zero',
            physical_parent=space.parent.physical,source_archive_sha256=source_archive_sha,
            full_c_sha256=digest(coefficients),exact_phase_zero_expansion=digest(self.expansion),
            expansion_shape=list(self.expansion.shape),native_radial_roots=digest(space.m.bs),
            source_space_shape=list(space.shape),registered_inputs=space.identity(),
            spatial_basis_sha256=hashlib.sha256(Path(basis.__file__).read_bytes()).hexdigest(),
            meridian_basis_sha256=hashlib.sha256(Path(space.arc.__class__.__init__.__code__.co_filename).read_bytes()).hexdigest(),
            reference_source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            angle_origin=0,relative_time_legendre_endpoint=-1,material_labels='unchanged')
        payload=json.dumps(self.definition,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
        self.metric_id=hashlib.sha256(payload).hexdigest()

    @classmethod
    def from_archive(cls,space,path,basis):
        path=Path(path)
        archive_sha=hashlib.sha256(path.read_bytes()).hexdigest()
        with np.load(path,allow_pickle=False) as z:
            for key,value in space.identity().items():
                if key not in z or str(z[key].item())!=str(value):
                    raise ValueError('source archive differs in '+key)
            if float(z['phase_end'])!=space.time_endpoint or not bool(z['periodic']):
                raise ValueError('source material domain or periodicity differs')
            if not np.array_equal(z['roots'],space.m.bs):
                raise ValueError('material radial coordinates changed')
            if (int(z['spans']),int(z['modes']),int(z['time_degree']))!=(space.spans,space.modes,space.time_degree):
                raise ValueError('source tensor basis differs')
            return cls(space,z['c'],basis,archive_sha)

    def __getattr__(self,key):
        # The original reference supplies the material chart model and its
        # coordinate helpers. Only the first form, connection and K change.
        return getattr(self.old,key)

    def six(self,j,x,u):
        x=np.atleast_1d(np.asarray(x,dtype=float))
        u=np.atleast_1d(np.asarray(u,dtype=float))
        result=np.array(self.space.parent.six(j,x,u,0.),copy=True)
        radial=self.space.factors(j,x)
        angular=[self.basis.angular(u,self.space.modes,d) for d in range(3)]
        for i,(a,b) in enumerate(self.basis.JET):
            # Center the numerical summation at the parent; the mathematical
            # field is the finite exact sum of every dyadic expansion layer.
            change=np.zeros_like(result[i])
            for controls in self.expansion[::-1]:
                change+=np.einsum('xr,uk,rkc->xuc',radial[a],angular[b],controls,optimize=True)
            result[i]+=change
        return result

    def geometry(self,j,x,u):
        _,v,u,a,b,d=self.six(j,x,u)
        jac=np.stack((v,u),axis=-2)
        second=np.stack((a,b,d),axis=-2)
        gram=jac@jac.swapaxes(-1,-2)
        cross=np.cross(v,u)
        det=np.sum(cross*cross,axis=-1)
        if np.any(det<=0) or not np.isfinite(det).all():
            raise ArithmeticError('singular initial metric at a queried label')
        connection=(second@jac.swapaxes(-1,-2))@np.linalg.inv(gram)
        normal=cross/np.sqrt(det)[...,None]
        l,m,n=np.moveaxis(np.sum(second*normal[...,None,:],axis=-1),-1,0)
        return gram,connection,(l*n-m*m)/det

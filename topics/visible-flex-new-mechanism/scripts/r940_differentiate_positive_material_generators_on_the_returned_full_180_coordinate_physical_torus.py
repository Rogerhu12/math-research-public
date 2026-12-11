"""True registered coframes and positive generating charts on the retained 180-coordinate torus."""
from pathlib import Path
import json
import numpy as np
from flint import arb

import physical_180_coordinates_of_the_actual_mixture as prior
import positive_torus_symplectic_generator as gen
from selected_actual_180_coordinate_field_for_symplectic_registration import ID,ZIP

mix=prior.mix;fit=prior.fit;saved=prior.saved
MD=2**30;CD=2**24
MODES=[(1,0),(0,1),(1,1),(1,-1),(2,1),(1,2),(2,-1),(1,-2),(2,2),(3,1),(1,3)]
OUT='the_joint_symplectic_and_world_response_on_the_actual_accepted_180_coordinate_torus.json'
PAR='dyadic_positive_septic_chart_and_world_field_on_the_true_returned_180_coordinate_torus.npz'


def read():
    p=Path('previous');r=json.loads((p/prior.OUT).read_text());bd=json.loads((p/'bound_complete_physical_parent.json').read_text())
    if bd['run']!=ID or bd['sha256']!=ZIP or not r['finished'] or r['selected']!=5:raise ArithmeticError('wrong actual 180-field parent')
    idx,gg=r['choices'][r['selected']]
    with np.load(p/prior.PAR) as z:
        if str(z['source'])!=saved.WORLD or int(z['selected'])!=r['selected'] or int(z['denominator'])!=prior.DEN or not np.array_equal(z['wave_numbers'],prior.WAVES):raise ArithmeticError('different actual physical coefficients')
        bank=z['fields'][idx].copy();clock=z['clock'].copy()
    oldid=prior.ID,prior.ZIP
    try:
        prior.ID,prior.ZIP=ID,ZIP
        old,rr,sel,raw=prior.restore()
    finally:prior.ID,prior.ZIP=oldid
    def layer(t):return gg*mix.interpolate(clock,bank,t)/prior.DEN
    return old,layer,raw,r


def nodal_dictionary(x,y,marks):
    X,Y=np.meshgrid(x,y,indexing='ij');out=[]
    for k,l in MODES:
        wave=np.exp(2j*np.pi*(k*X+l*Y))/(4*np.pi**2*(k*k+l*l))
        jets=np.stack([wave*(2j*np.pi*k/len(x))**i*(2j*np.pi*l/len(y))**j
                       for i in range(4) for j in range(4)],axis=-1).reshape(len(x),len(y),4,4)
        for w in (jets.real,jets.imag):
            a=np.rint(MD*w).astype(np.int64)
            for i,j in marks:a[i,j,1,0]=a[i,j,0,1]=0
            out.append(a)
    return np.array(out)


def combine(ticks,dictionary):
    if int(np.max(abs(dictionary)))*sum(abs(int(z)) for z in ticks)>=2**62:raise ArithmeticError('septic integer overflow')
    return np.tensordot(ticks,dictionary,axes=1)


def chart_fields(q,dictionary,x,y):
    out=[]
    for u in dictionary:
        g=gen.Generator(u/MD,x,y);dq,dp,b,a,c=g.at(q[:,0],q[:,1],[(1,0),(0,1),(2,0),(1,1),(0,2)]).T
        V=np.stack((dp,-dq),axis=1)
        J=np.stack((np.stack((a,-b),axis=1),np.stack((c,-a),axis=1)),axis=1)
        out.append((V,J))
    return out


def chart_jet_response(F,fields):
    X=F[:,1:3];K=F[:,[3,4,4,5]].reshape(len(F),2,2,3)
    return np.stack([J@X+np.einsum('nijk,nj->nik',K,V) for V,J in fields])


def energy_reference(ref,q,shape):
    flat=np.zeros((len(q),2,3));flat[:,:,:2]=np.linalg.cholesky(ref.at(q))
    return saved.Periods(flat.reshape(*shape,2,3)).H


def amplitude(C):
    den=4*arb.pi()**2*CD
    modes=np.tile(np.sum(prior.WAVES**2,axis=1),2)
    return sum((arb(sum(int(x)**2 for x in row)).sqrt()/(den*int(k)) for k,row in zip(modes,C)),arb(0)).upper()


def endpoint(c0,c1,r,ep):
    marks=list(map(arb,r['strong_end_bounds'][r['selected']]['signed']));img=arb(r['strong_end_bounds'][r['selected']]['image'])
    d=mix.diam_lower(ep);a=amplitude(c0);b=amplitude(c1)
    new=[((v*d-a-b)/(d+2*a)).lower() for v in marks];im=(img-a-b).lower()
    dia=(arb(ep['initial_physical_diameter'])+2*a).upper()
    return dict(signed=list(map(str,new)),image=str(im),diameter_upper=str(dia),losses=[str(a),str(b)],valid=bool(min(new)>arb(3)/10 and im>0))


class World:
    def __init__(self,data):
        self.old,self.field,self.raw,self.rec=data
        K,ts,g,layers,*_=self.raw;self.movie=saved.Movie(K,ts,g,layers);self.cache=(None,None)
    def jets(self,t,q,order=1,delta=None):
        if self.cache[0]!=float(t):self.cache=(float(t),self.movie.state(float(t)))
        Y=self.movie.jets(float(t),q,self.cache[1],order)
        A=mix.fields.basis(q);B=prior.basis(q);extra=self.field(t)
        if delta is not None:extra=extra+delta
        if order==1:return Y+A[:,1:3]@self.old(t)+B[:,1:3]@extra
        return Y+A@self.old(t)+B@extra

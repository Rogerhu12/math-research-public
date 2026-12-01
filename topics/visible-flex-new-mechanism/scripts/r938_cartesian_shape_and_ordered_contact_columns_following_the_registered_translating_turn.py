"""Move genuine Cartesian perturbations with the registered bend, including both short-contact integrations."""
import numpy as np
from r938_the_complete_translating_turn_and_its_longitudinal_material_inverse import (
    R, TURN, S, canonical, chart, compose, constant, prod, theta,
)
from r938_free_both_material_witnesses_on_the_actual_118_change_translating_sphere import FourMobile
from r938_joint_metric_curvature_and_contact_columns_on_the_actual_twenty_four_change_rolling_path import physical_columns


def axial(u, h, strength):
    return u + strength*h*theta(np.asarray(u))[0]


def choose_stations(rows, strength, count):
    if abs(strength)*R/TURN >= 1.:
        raise ValueError('moving coordinate loses its monotone lower bound')
    inside=[r for r in rows if 0.<r['time']<1.]
    functions=(lambda r:r['operator'],lambda r:r['curvature'][0],lambda r:r['balls'][0],lambda r:-r['minimum'][1])
    ordered=[sorted(inside,key=f,reverse=True) for f in functions]
    result=[]
    used=set()
    for wave in zip(*ordered,strict=True):
        for kind,r in enumerate(wave):
            labels=([r['gram_peak'][0]],[r['curvature'][1]],r['balls'][1:3],[r['minimum'][0]])[kind]
            for label in labels:
                t=float(r['time'])
                key=(tuple(label),t)
                if key in used:
                    continue
                used.add(key)
                u,y,h=chart([label])[0,0]
                p=np.array([axial(u,h,strength)-.27*S(t),y,h],dtype=float)
                if any(np.linalg.norm(p-a['moving_coordinates'])<.022 for a in result):
                    continue
                result.append(dict(label=list(label),time=t,material=[float(u),float(y),float(h)],
                                   moving_coordinates=p.tolist(),quantity=('gram','curvature','ball','lower_stretch')[kind]))
                if len(result)==count:
                    return result
    return result


def additional_labels(stations,times,strength,radii,independent):
    labels=set()
    z=.41 if independent else .24
    for row in stations:
        a,y,h=row['moving_coordinates']
        for t in times:
            target=a+.27*S(t)
            # Monotone on R with |a(u)-u| <= |strength*h| pi.
            width=np.pi*abs(strength*h)+.001
            lo,hi=target-width,target+width
            for _ in range(54):
                m=(lo+hi)*.5
                if axial(m,h,strength)<target:
                    lo=m
                else:
                    hi=m
            u=(lo+hi)*.5
            for du,dy,dh in ((0,0,0),(z,0,0),(-z,0,0),(0,z,0),(0,0,-z)):
                p=np.array([u+du*radii[0],y+dy*radii[1],h+dh*radii[2]])
                if np.any(p):
                    labels.add(canonical(p))
    return labels


class MovingColumns:
    def __init__(self, material, stations, radii, strength):
        self.material=material
        self.stations=stations
        self.radii=np.asarray(radii,dtype=float)
        self.strength=strength
        self.cache={}
        self.width=10*len(stations)
        self.angle=compose(material[:,:,0],*theta(material[:,0,0]))

    def blocks(self,t):
        if t in self.cache:
            return self.cache[t]
        u,y,h=np.moveaxis(self.material,-1,0)
        ru,ry,rh=self.radii
        blocks=[]
        for row in self.stations:
            a,yc,hc=row['moving_coordinates']
            x=(u+self.strength*hc*self.angle-constant(a+.27*S(t)))/ru
            v=(y-constant(yc))/ry
            z=(h-constant(hc))/rh
            idx=np.flatnonzero(x[:,0]**2+v[:,0]**2+z[:,0]**2<1.)
            x,v,z=x[idx],v[idx],z[idx]
            xx,yy,zz=prod(x,x),prod(v,v),prod(z,z)
            sq=xx+yy+zz
            p=np.maximum(0.,1.-sq[:,0])
            w=compose(sq,p**4,-4*p**3,12*p**2)
            fields=[w]+[prod(w,k) for k in (x,v,z,.5*xx,prod(x,v),prod(x,z),.5*yy,prod(v,z),.5*zz)]
            blocks.append((idx,np.stack(fields,axis=-1)))
        self.cache[t]=blocks
        return blocks

    def dense(self,t):
        result=np.zeros((len(self.material),6,self.width))
        for j,(idx,block) in enumerate(self.blocks(t)):
            result[idx,:,10*j:10*j+10]=block
        return result


def restore(mesh,donor,child):
    prior=dict(new_spatial_centers=child['received_24_centers'],new_spatial_radius=child['received_24_radius'])
    w45,w24=physical_columns(mesh,donor,prior,child['new_spatial_centers'],child['new_spatial_radius'])
    return w45,w24,mesh.nvar


def install(mesh,donor,child,stations,radii):
    widths=restore(mesh,donor,child)
    mesh.moving=MovingColumns(mesh.material,stations,radii,donor['material_clock_strength'])
    mesh.received_width=widths[-1]
    mesh.nvar=mesh.received_width+mesh.moving.width
    return widths


def select(mesh,t):
    mesh.select(t)
    mesh.b=np.concatenate((mesh.b[:,:,:mesh.received_width],mesh.moving.dense(t)),axis=2)


class MovingMoments:
    def __init__(self,base,companion,stations,radii,strength):
        self.base=base
        self.original=companion.nvar
        self.field=MovingColumns(companion.material[base.indices],stations,radii,strength)
        self.cache={}

    def moments(self,t,seed,angles,coef):
        old=np.stack(self.base.moments(t,seed,angles,coef[:self.original]),axis=1)
        if t not in self.cache:
            self.cache[t]=self.base.reduce(self.field.dense(t))
            self.field.cache.pop(t,None)
        new=self.cache[t]
        self.coeff=np.concatenate((self.base.coeff,new),axis=2)
        out=old+new@coef[self.original:]
        return out[:,0],out[:,1],out[:,2]


def install_integrals(meshes,donor,child,stations,radii):
    labs=set()
    for m in meshes:
        m.attach_contacts()
        for tab in m.short.tables:
            labs.update(tab.labels)
    if labs:
        comp=FourMobile(2,labs,donor['original_centers'],donor['new_centers'],donor['peak_centers'],[],independent=False)
        restore(comp,donor,child)
        for m in meshes:
            if m.received_width!=comp.nvar:
                raise ValueError('short-arc base shape differs from endpoint shape')
            m.short.attach(comp)
            m.short.tables=[MovingMoments(tab,comp,stations,radii,donor['material_clock_strength']) for tab in m.short.tables]
    return len(labs)

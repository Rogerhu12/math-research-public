"""Clamped spatial neighborhoods with separately adjustable position, tangent and second-fundamental-form traces."""
import numpy as np

from r932_common_closed_phase_flow_and_visible_stationary_caps import rotate
from r935_long_shoulder_and_shallow_cap_material_for_reach_one_tenth import B
from r935_spatial_splines_across_the_long_shoulder_and_free_waist import WholeBasis


def product(f,g):
    a,b,c=f;d,e,h=g
    return a*d,b*d+a*e,c*d+2*b*e+a*h


def cutoff(t,t1,t2):
    """(1-t)^3 on t<=1. The supplied t has a fourth-order zero at its center."""
    v=np.maximum(1.-t,0.)
    return v**3,-3*v*v*t1,6*v*t1*t1-3*v*v*t2


def powers(t,d,dd):
    return ((np.ones_like(t),np.zeros_like(t),np.zeros_like(t)),(t,d,dd),
            (t*t,2*t*d,2*d*d+2*t*dd))


def read_anchor(location):
    if not location.get('core') or location.get('y') is None or location.get('phi') is None:return None
    y=float(location['y']);p=(float(location['phi'])+float(location['phase']))%(2*np.pi)
    return (y,p) if 0<y<B else None


def anchors(peaks,components,options):
    names=('curvature','ball','metric','macro')
    group=[(kind,peaks[kind][1]) for kind in names]
    if 'target' in peaks['ball'][1]:group.insert(2,('other side of rolling ball',peaks['ball'][1]['target']))
    for loc in components:
        if loc is not None:
            y,p,b,_=loc;group.append(('individual signed Gram entry',dict(core=True,y=y,phi=p,phase=b)))
    for candidate in options:
        for _,_,loc in candidate['cuts']:
            group.extend((('joint image source',loc['source']),('near inward center',loc['inner']),
                          ('near outward center',loc['outer'])))
    return group


class Atlas:
    def __init__(self,parent,breaks,locations,max_count,half_y,half_p):
        self.old=WholeBasis(breaks);self.records=[];self.offset=self.old.count
        if not 0<half_p<np.pi/2 or not 0<half_y<B:raise ValueError('unsupported neighborhood width')
        for name,location in locations:
            a=read_anchor(location)
            if a is None:continue
            y,p=a
            if any(abs(y-z['y'])<half_y*.45 and abs((p-z['p']+np.pi)%(2*np.pi)-np.pi)<half_p*.45
                    for z in self.records):continue
            hy=min(half_y,.9*y,.9*(B-y));hp=half_p
            if hy<1e-5:continue
            Y=parent.orbit(np.array([y]),np.array([p]),0.)['six'][0]
            tangent=Y[1:3];g=tangent@tangent.T
            n=np.cross(*tangent);area=np.linalg.norm(n)
            if not area>0:raise ValueError('anchor has no tangent plane')
            n/=area;H=Y[3:]@n;H=H[[0,1,1,2]].reshape(2,2)
            L=np.linalg.cholesky(g);Li=np.linalg.inv(L)
            k,E=np.linalg.eigh(Li@H@Li.T)
            dyad=L@E
            spacing=min(1.,hy*np.sqrt(g[0,0]),np.sin(hp)*np.sqrt(g[1,1]))
            self.records.append(dict(source=name,y=y,p=p,hy=hy,hp=hp,spacing=float(spacing),normal=n.tolist(),
                                     first_metric=g.tolist(),tangent=tangent.tolist(),fixed=parent.base.reference(np.array([y]))['M'][0].tolist(),
                                     second_form=H.tolist(),eigenvectors=E.tolist(),principal=k.tolist(),covectors=dyad.tolist()))
            if len(self.records)>=max_count:break
        if not self.records:raise ValueError('no actual interior physical labels')
        # Other marked centers lie strictly beyond at least one cutoff, so all prescribed traces may be changed together.
        for a in self.records:
            ratios=[max(abs(b['y']-a['y'])/a['hy'],abs((b['p']-a['p']+np.pi)%(2*np.pi)-np.pi)/a['hp'])
                    for b in self.records if b is not a]
            factor=min(1.,.9*min(ratios)) if ratios else 1.
            a['hy']*=factor;a['hp']*=factor
            g=np.asarray(a['first_metric'])
            a['spacing']=float(min(1.,a['hy']*np.sqrt(g[0,0]),np.sin(a['hp'])*np.sqrt(g[1,1])))
        self.count=self.old.count+18*len(self.records)
        self.description=['actual local Cartesian two-jets v1',self.old.description,self.records]
    def jets(self,y,p,beta):
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float))
        out=list(np.moveaxis(self.old.jets(y,p,beta),-3,0))
        raw=p+float(beta)
        ex=np.eye(3)
        for a in self.records:
            hy,hp=a['hy'],a['hp'];x=(y-a['y'])/hy
            dy=np.full_like(x,1/hy);zero=np.zeros_like(x)
            t=raw-a['p'];ss=np.sin(t);cs=np.cos(t);sh=np.sin(hp);ch=1-np.cos(hp)
            z=ss/sh;zp=cs/sh;zpp=-ss/sh
            radial=cutoff(x**4,4*x**3/hy,12*x**2/hy**2)
            h=(1-cs)/ch;dh=ss/ch;ddh=cs/ch
            angular=cutoff(h*h,2*h*dh,2*dh**2+2*h*ddh)
            rr=[product(radial,b) for b in powers(x,dy,zero)]
            aa=[product(angular,b) for b in powers(z,zp,zpp)]
            # Fields have exactly the requested degree<=2 monomial as their center 2-jet.
            for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
                r,ry,ryy=rr[i];f,fp,fpp=aa[j]
                six=a['spacing']**2*np.stack((r*f,ry*f,r*fp,ryy*f,ry*fp,r*fpp),axis=-1)
                for axis in ex:out.append(rotate(six[...,None]*axis,beta))
        return np.stack(out,axis=-3)
    def clip_curvature(self,index,tau,margin):
        """At the anchor, change both curvatures finitely; its position, tangents and Gram stay fixed."""
        a=self.records[index];k=np.asarray(a['principal']);E=np.asarray(a['covectors'])
        change=np.clip(k,-margin/tau,margin/tau)-k
        H=(E*change)@E.T
        hy,sp=a['hy'],np.sin(a['hp']);n=np.asarray(a['normal'])/a['spacing']**2
        q=np.zeros(self.count);start=self.old.count+18*index+9
        q[start:start+9]=np.concatenate((.5*hy**2*H[0,0]*n,hy*sp*H[0,1]*n,.5*sp**2*H[1,1]*n))
        return q

    def prescribed_grams_and_curvatures(self,tau,margin):
        """One finite Cartesian field restores all selected Gram matrices and clips both principal curvatures there."""
        q=np.zeros(self.count)
        for j,a in enumerate(self.records):
            L=np.linalg.cholesky(a['first_metric']);target=np.linalg.cholesky(a['fixed'])
            T=np.asarray(a['tangent']);dT=target@np.linalg.solve(L,T)-T
            E=target@np.asarray(a['eigenvectors']);k=np.clip(a['principal'],-margin/tau,margin/tau)
            dH=(E*k)@E.T-np.asarray(a['second_form'])
            n=np.asarray(a['normal']);hy,sp=a['hy'],np.sin(a['hp'])
            start=self.old.count+18*j+3
            q[start:start+15]=np.concatenate((hy*dT[0],sp*dT[1],
                 .5*hy*hy*dH[0,0]*n,hy*sp*dH[0,1]*n,.5*sp*sp*dH[1,1]*n))/a['spacing']**2
        return q

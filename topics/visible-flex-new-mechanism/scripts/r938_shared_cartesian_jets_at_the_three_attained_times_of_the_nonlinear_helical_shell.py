"""Three independent smooth temporal supports acting on the entire retained nonlinear helical position."""
import numpy as np
from r938_a_circular_helical_tube_and_the_shared_area_and_curvature_density import chart
from r938_joint_terminal_cartesian_tangents_curvature_and_ordered_contacts_of_the_nonlinear_helical_motion import (
    TerminalArc,weight,frames,columns,Moments)


def select_centers(rows,maximum):
    candidates=[]
    for group in (rows,[r for r in rows if r['physical_time']==1.]):
        for key,labels in ((lambda r:r['operator'],lambda r:[r['gram_peak'][0]]),
                           (lambda r:r['curvature'][0],lambda r:[r['curvature'][1]]),
                           (lambda r:r['balls'][0],lambda r:r['balls'][1:3]),
                           (lambda r:-r['minimum'][1],lambda r:[r['minimum'][0]])):
            for r in sorted(group,key=key,reverse=True)[:8]:
                for label in labels(r):candidates.append(tuple(label))
    selected=[];points=[]
    for label in candidates:
        if label in selected:continue
        x=chart([label])[0,0]
        if all(np.linalg.norm(x-p)>.016 for p in points):
            selected.append(label);points.append(x)
        if len(points)==maximum:break
    return selected


def time_weights(t,windows):
    terms=[]
    for c,r in windows[:-1]:
        v=(t-c)/r
        terms.append(max(0.,1.-v*v)**4)
    terms.append(weight(t,windows[-1][0]))
    return np.array(terms)


class WholePath(TerminalArc):
    def restore(self,donor,terminal,labels,radius,windows,tau,pair):
        self.configure(np.asarray(donor['nonlinear_time_controls']),donor['frozen_edge_frames'],
                       donor['new_cartesian_centers'],donor['new_support_radius'])
        self.paid_B=self.B
        self.paid_short=self.Bshort
        self.paid_terminal=terminal
        self.paid_start=donor['start_of_terminal_change']
        self.fresh=frames(labels)
        self.B=columns(self.mesh.material,self.fresh,radius)
        self.Bshort=[base.reduce(columns(base.raw,self.fresh,radius)) for base,_ in self.short]
        self.radius_for_observation=tau
        self.windows=windows
        ids={tuple(l):i for i,l in enumerate(self.mesh.labels)}
        self.anchor_ids=[ids[tuple(l)] for l in pair]

    def at(self,e,h):
        t,phys,Y,ms=super().at(e,h)
        w=weight(phys,self.paid_start)
        if w:
            Y=Y+self.paid_B@(w*self.paid_terminal)
            ms=[z+B@(w*self.paid_terminal) for z,B in zip(ms,self.paid_short,strict=True)]
        return t,phys,Y,ms

    def observe(self,e,h,q,active=None):
        t,phys,Y,base=self.at(e,h)
        weights=time_weights(phys,self.windows)
        z=np.einsum('i,ijk->jk',weights,q)
        actual=Y+self.B@z
        ms=[x+B@z for x,B in zip(base,self.Bshort,strict=True)]
        m=self.mesh;tables=m.short.tables
        try:
            m.phase=t;m.fields={(t,m.seed):actual};m.primitives={t:actual}
            m.cache=m.actual_key=m.derivative_key=m.frenet_key=m.registration_key=None
            m.short.tables=[Moments(x) for x in ms]
            row,packet=m.sample(self.zero,1.,self.radius_for_observation)
            row=dict(row,time=phys,geometric_time=t,physical_time=phys,edge=int(e),fraction=float(h))
            if t==1.:row['both_parities']=m.parity(packet)
            cuts=[]
            if active is not None and weights[active]:
                cuts=[r for r in self.cuts(packet,row,ms,weights[active]) if r[0]!=3]
                if t==1.:
                    i,j=self.anchor_ids
                    d=actual[j,0]-actual[i,0];l=np.linalg.norm(d)
                    old=np.linalg.norm(m.f[j,0]-m.f[i,0])
                    if l>0. and l!=old:
                        gradient=.5*np.sign(l-old)*np.outer(self.B[j,0]-self.B[i,0],d/l)
                        cuts.append((3,.5*abs(l-old),weights[active]*gradient))
            return row,cuts
        finally:
            m.short.tables=tables;m.phase=None;m.cache=None
            m.frenet_key=m.registration_key=m.actual_key=m.derivative_key=None

"""Full R932 two-path shooting and its signed variations, including changes of all hard port shapes."""
import numpy as np

from r885_complete_named_scientific_operands import aid
from r925_nonrigid_mixed_harmonic_waist_and_asymmetric_cap import IDENT as OLD,basis
from r925_two_routes_through_the_whole_nonrigid_bridge import (
    GAUSS,anglegaps,cells_by_patch,connection,step,minors)
from r932_released_two_hard_ports_and_whole_geometry import (
    IDENT,PORTS,material_grid,source,six_arrays)


def actual_trial(reader,q,d):
    cells=material_grid(reader.order,reader.independent);p=anglegaps(reader.count,reader.independent)
    ph=p[:-1,None]+np.diff(p)[:,None]*GAUSS
    w=np.broadcast_to([0.,.825,0.],(len(p),3)).copy();dw=np.zeros_like(w)
    errors=[];variation=[];radial=[];angular=[];all_geo=[];all_dgeo=[];coordinates=[];angle_rows=[];angle_derivatives=[]
    for patch,ids in cells_by_patch(cells):
        bounds=np.asarray([[cells[i][1],cells[i][2]] for i in ids]);nodes=np.r_[bounds[0,0],bounds[:,1]]
        t=bounds[:,:1]+np.diff(bounds,axis=-1)*GAUSS
        Y,dY=reader.physical(q,d,t[...,None],p[None,None,:],patch)
        A,B,*_=connection(Y,dY,0);A=np.moveaxis(A,1,2);B=np.moveaxis(B,1,2)
        R=[w];dR=[dw]
        for i,(l,h) in enumerate(bounds):
            w,dw=step(w,dw,A[i],B[i],h-l)
            R.append(w);dR.append(dw)
        R=np.asarray(R);dR=np.asarray(dR)
        Y,dY=reader.physical(q,d,nodes[:,None,None],ph[None,...],patch)
        A,B,g,dg,b,db=connection(Y,dY,1)
        a,da=R[:,0,:],dR[:,0,:];P=[a];dP=[da]
        for j,h in enumerate(np.diff(p)):
            a,da=step(a,da,A[:,j],B[:,j],h)
            P.append(a);dP.append(da)
        P=np.stack(P,axis=1);dP=np.stack(dP,axis=1)
        errors.append(R-P);variation.append(dR-dP);radial.append(R);angular.append(P)
        # Fixed positive denominators from one reference geometry at q=0, even when port controls move.
        Y0,_=reader.physical(np.zeros_like(q),np.zeros_like(d),nodes[:,None,None],ph[None,...],patch)
        U,V=Y0[...,1,:],Y0[...,2,:]
        denom=np.stack([np.sum(U*U,axis=-1),np.sum(V*V,axis=-1),
                        np.sum(np.cross(U,V)**2,axis=-1)],axis=-1)
        if not np.isfinite(denom).all() or np.any(denom<=0):raise ValueError('singular registered reference')
        # The angular measure is the same physical angle on every radial circle.
        weights=np.diff(p)/(4*np.pi)
        centered=lambda X: X-np.einsum('j,ujkc->uc',weights,X)[:,None,None,:]
        scales=np.stack([denom[...,0],np.sqrt(denom[...,0]*denom[...,1]),denom[...,1]],axis=-1)
        angle_rows.append(centered(g)/scales);angle_derivatives.append(centered(dg)/scales)
        geo=[];dgeo=[]
        for M,DM in ((g,dg),(g+b*reader.radius,dg+db*reader.radius),
                     (g-b*reader.radius,dg-db*reader.radius)):
            val,change=minors(M,DM);geo.append(val/denom);dgeo.append(change/denom)
        all_geo.append(np.concatenate(geo,axis=-1));all_dgeo.append(np.concatenate(dgeo,axis=-1))
        coordinates.extend((patch,float(x)) for x in nodes)
    end=np.zeros_like(R);end[...,1]=(.8-nodes)[:,None];end[...,2]=-1.
    return dict(residual=np.concatenate(errors),direction=np.concatenate(variation),cap=R-end,dcap=dR,
                coordinates=coordinates,angles=p,radial=np.concatenate(radial),angular=np.concatenate(angular),
                geo=np.concatenate(all_geo),dgeo=np.concatenate(all_dgeo),raw_intervals=cells,
                angular_metric_variation=np.concatenate(angle_rows),d_angular_metric_variation=np.concatenate(angle_derivatives))


class Reader:
    def __init__(self,book,labs,order,count,independent,radius=.09):
        self.book=book;self.labels=tuple(map(tuple,labs));self.order=order;self.count=count
        self.independent=bool(independent);self.radius=float(radius);self.cache={}
        if self.labels[:3]!=PORTS:raise ValueError('R932 requires three actual independent hard ports')

    def key(self,q):
        return [IDENT,list(map(list,self.labels)),aid(q),self.order,self.count,self.independent,self.radius]

    def physical(self,q,d,t,p,patch):
        grid=[patch,aid(t),aid(p)];q=np.asarray(q,float);d=np.asarray(d,float)
        if q.shape!=d.shape or q.shape!=(len(self.labels),):raise ValueError('different stored physical controls')
        # A bound on the number of hot arrays limits RAM during many true trial configurations.
        if len(self.cache)>128:self.cache.clear()
        def field(port,change):
            k=[IDENT,grid,aid(port),aid(change)];token=('port',str(k))
            if token not in self.cache:
                def read():
                    Y,shape=source(patch,t,p,port,change)
                    return six_arrays(Y,shape,bool(np.any(change)))
                self.cache[token]=self.book.unit('R932_nonlinear_released_port_six_at_physical_material_grid',k,read)
            return self.cache[token]
        zero=np.zeros(3)
        Y=field(q[:3],zero).copy();dy=np.zeros_like(Y)
        for i in np.flatnonzero(d[:3]):
            axis=zero.copy();axis[i]=1.
            dy+=d[i]*field(q[:3],axis)
        if patch!='plate':
            for i in range(3,len(q)):
                if not (q[i] or d[i]):continue
                k=[[OLD,patch,aid(t),aid(p)],list(self.labels[i])]
                token=('linear',str(k))
                if token not in self.cache:
                    self.cache[token]=self.book.unit('R925_clamped_cartesian_six_variation_without_material_substitution',
                                                    k,lambda i=i:basis(self.labels[i],t,p,patch))
                z=self.cache[token]
                if q[i]:Y+=q[i]*z
                if d[i]:dy+=d[i]*z
        return Y,dy

    def read_six(self,seed,labs,q,d,t,p,patch):
        # The common R925 periodic interpolation calls this method with its host namespace.
        if seed not in (IDENT,OLD) or tuple(map(tuple,labs))!=self.labels:
            raise ValueError('unknown input to R932 velocity reconstruction')
        return self.physical(q,d,t,p,patch)

    def evaluation(self,q,d=None):
        diff=d is not None;key=self.key(q)
        if diff:key=[key,aid(d)]
        def calculate():
            v=actual_trial(self,q,d if diff else np.zeros_like(q))
            E=v['direction' if diff else 'residual'];F=v['dcap' if diff else 'cap']
            rg=v['geo'];active=np.minimum(rg,0.)
            G=(v['dgeo']*active*(2-active)/(1-active)**2 if diff else active*active/(1-active))
            A=v['d_angular_metric_variation' if diff else 'angular_metric_variation']
            rows=np.r_[E.ravel()/np.sqrt(E.size),F.ravel()/np.sqrt(F.size),G.ravel()/np.sqrt(G.size),
                       A.ravel()/np.sqrt(A.size)]
            if not np.isfinite(rows).all():raise ArithmeticError('nonfinite whole Cauchy or curvature residual')
            if diff:return rows
            return dict(rows=rows,direct_rows=np.arange(E.size+F.size+G.size),
                        angular_rows=np.arange(E.size+F.size,len(rows)),phase_zero_angular_spread=float(np.max(abs(A))),
                        radial=v['radial'],angular=v['angular'],
                        coordinates=v['coordinates'],angles=v['angles'],raw_intervals=v['raw_intervals'],
                        full_route_peak=float(np.max(abs(E))),disk_target_peak=float(np.max(abs(F))),
                        direct_geometry_debit=float(np.max(-active)),physical_debit=float(np.max(-active)),
                        rms_scaled=float(np.linalg.norm(rows)),registered_curvature_test_radius=self.radius)
        name=('R932_full_spatial_and_port_derivative_of_complete_Killing_and_curvature_fields' if diff else
              'R932_actual_waist_to_disk_both_Killing_paths_and_nine_direct_curvature_entries')
        return self.book.unit(name,key,calculate)

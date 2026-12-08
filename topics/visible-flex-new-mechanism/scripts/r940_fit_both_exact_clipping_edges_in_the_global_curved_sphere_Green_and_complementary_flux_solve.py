"""A whole material disk with both moving polar clipping edges on true element interfaces."""
import json
import sys
from pathlib import Path

import numpy as np
from complete_frozen_world import CompoundedCarrier, read
from curved_material_quadratic import ReciprocalDerivatives, angular_mesh, radial_mesh, make_rows, fields, parts
from arclength_eighteenth import ArcAtlas, Windows
from curved_green_stress import independent_adjoint, physical_stress
from open_orbit_green import OrbitFields
from joined_material import member
from polar_width_sweep import hidden_height, material_feet
import strong_polar_source as polar
from full_height_law import data as height_data,solve_real_height_trials


class Fitted(ArcAtlas):
    def __init__(self,model,ns,save_stress=False):
        super().__init__(model,ns,Windows())
        self.records=[] if save_stress else None
        self.root_cache={}
        self.base_width=polar.DEL

    def roots(self,phi,value):
        key=phi.tobytes(),value
        if key not in self.root_cache:
            xy=material_feet(phi,np.full_like(phi,value))
            rho=np.linalg.norm(xy,axis=1)
            # The saturated radial formula is analytic on these branches. Complex-step
            # derivatives of its explicit expression do not differentiate the bisection.
            h=1.e-24
            dr=hidden_height(rho+1j*h,phi).imag/h
            db=hidden_height(rho,phi+1j*h).imag/h
            if min(dr)<.0021:raise ArithmeticError('polar level transversality')
            self.root_cache[key]=rho,-db/dr,1/dr
        return self.root_cache[key]

    def tensors(self,kind,x,t):
        if kind in ('waist','strip','side','pole'):
            if self.records is None:
                return super().tensors(kind,x,t)
            # The stored registration carries material x and t (not Cartesian polar rows).
            if kind=='side':y,yx,yt=self.labels(x,t)
            else:y=x;yx=1.;yt=0.
            from curved_material_quadratic import Atlas
            tmp=[]
            self.observer=lambda k,s,z,W,Ds,Dt:tmp.append((W,Ds,Dt))
            Atlas.tensors(self,kind,y,t)
            self.observer=None
            W,dataX,dataT=tmp[0]
            Ds,Dt=dataX*yx if np.isscalar(yx) else dataX*yx[:,None],dataT+(dataX*yt if np.isscalar(yt) else dataX*yt[:,None])
            code={'waist':0,'strip':1,'side':2,'pole':5}[kind]
        else:
            rim,phi0,rim_x,phi0x=self.rim(x)
            phi=phi0;phi_x=phi0x;phi_t=np.zeros_like(x)
            e=self.base_width
            if kind=='rim_to_clip':
                r1,r1p,unused=self.roots(phi,e)
                rho=(1-t)*rim+t*r1;rho_x=(1-t)*rim_x+t*r1p*phi_x;rho_t=r1-rim
                code=3
            elif kind=='actual_clip':
                rho,rp,rv=self.roots(phi,e*(1-2*t))
                rho_x=rp*phi_x;rho_t=-2*e*rv
                code=6
            elif kind=='clip_to_core':
                r0,r0p,unused=self.roots(phi,-e)
                rho=(1-t)*r0+t*.0951;rho_x=(1-t)*r0p*phi_x;rho_t=.0951-r0
                code=7
            elif kind=='turn_angle':
                s=t**3*(10-15*t+6*t*t);sp=30*t*t*(1-t)**2
                phi=phi0+s*(x-phi0);phi_x=(1-s)*phi0x+s;phi_t=sp*(x-phi0)
                rho=(1-t)*.0951+t*self.radius;rho_x=np.zeros_like(x);rho_t=self.radius-.0951
                code=4
            else:raise ValueError(kind)
            if np.min(phi_x)<=0 or np.max(rho_t)>=0:raise ArithmeticError(('folded fitted material chart',kind))
            u=np.exp(1j*phi);qs=u*(rho_x+1j*rho*phi_x);qt=u*(rho_t+1j*rho*phi_t)
            W=self.model.move(self.model.base.polar_patch(rho*u.real,rho*u.imag))
            Ds=qs.real[:,None]*W[:,1]+qs.imag[:,None]*W[:,2]
            Dt=qt.real[:,None]*W[:,1]+qt.imag[:,None]*W[:,2]
        ar=np.linalg.norm(np.cross(Ds,Dt),axis=1)
        if np.min(ar)<=0 or not np.all(np.isfinite(ar)):raise ArithmeticError(('world rank',kind))
        A=np.empty((len(x),2,2))
        A[:,0,0]=np.einsum('ni,ni->n',Dt,Dt)/ar
        A[:,1,1]=np.einsum('ni,ni->n',Ds,Ds)/ar
        A[:,0,1]=A[:,1,0]=-np.einsum('ni,ni->n',Ds,Dt)/ar
        self.window.add(kind,x,t,W)
        if self.records is not None:
            self.records.append((code,x.copy(),t,W,np.stack((Ds,Dt),axis=1)))
        return A,ar,[0.,0.,0.]


def build_model(cfg,root):
    with np.load(member(root,cfg['parent_member'])) as f:base={k:f[k] for k in f.files}
    model=CompoundedCarrier(base,base);model.base.waist.inverse_k=ReciprocalDerivatives(model.base.waist)
    for j in range(1,5):
        p=read(root,cfg['end_archive'],f'accepted-single-model-three-screen-step-{j:02d}.npz')
        model.orbits.append((OrbitFields(p['centers'],p['radii'],p['components']),p['c']))
    p=read(root,cfg['nineteenth_archive'],'accepted-recovered-Riesz-five-price-nineteenth-world-map.npz')
    model.orbits.append((OrbitFields(p['centers'],p['radii'],p['components']),p['c']))
    return model,float(p['d'])


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    model,d=build_model(cfg,root)
    if 'width_result_archive' in cfg:
        q=read(root,cfg['width_result_archive'],'selected-nonidentical-polar-material-and-reproducible-parent.npz')
        width=float(q['width'])
    else:width=float(cfg['geometry_width'])
    polar.DEL=width
    if not .00012<=width<=.00060:raise ArithmeticError('uncertified smoothing width')
    if 'recover_width_archive' in cfg:
        from curved_pressure_exchange import Capture,sample_metrics,window
        from curved_green_stress import new_price
        prior=json.loads(member(root/str(cfg['recover_width_archive']),'actual-polar-width-and-whole-prices.json').read_text())
        if len(prior)!=8 or abs(prior[-1]['width']-width)>1e-16 or len(prior[-1]['closed'])!=2:
            raise ArithmeticError('incomplete registered nonlinear width sweep')
        rr=read(root,cfg['extrema_archive'],'jointly-enriched-and-compactly-registered-Q2-world-Green-and-complementary-field.npz')
        radial=[(k,rr[k]) for k,_ in radial_mesh(True)]
        ca=Capture(model,cfg['speed_coefficients'])
        rows,n,waist,tail,summary=make_rows(ca,rr['angles'],radial,3)
        value=float(new_price(rows,n,waist,tail))
        np.savez_compressed(out/'restored-last-enriched-scalar-on-the-actual-wider-carrier.npz',J=value,width=width,n=int(n))
        print('RECOVERED_ONLY_THE_UNSERIALIZED_ENRICHED_WHOLE_SPHERE_PRICE',width,int(n),value,flush=True)
        guard=[sample_metrics(np.concatenate([a[-2] for a in ca.rows[k:k+160]])) for k in range(0,len(ca.rows),160)]
        print('ENRICHED_REGISTERED_GEOMETRY_FOR_RECOVERED_WIDTH',window(guard),flush=True)
        del guard
        del rows,ca
    items=[];worlds=[]
    for level,nx in enumerate(cfg['angular_intervals']):
        fine=level>0
        geom=Fitted(model,cfg['speed_coefficients'],save_stress=True)
        ang=angular_mesh(geom.P,nx)
        rr=dict(radial_mesh(fine))
        sizes=([16,8,12,8] if not fine else [32,16,24,16])
        edges=['rim_to_clip','actual_clip','clip_to_core','turn_angle']
        radial=[(k,rr[k]) for k in ('waist','strip','side')]+[(k,np.linspace(0,1,n+1)) for k,n in zip(edges,sizes)]+[('pole',rr['pole'])]
        rows,n,waist,tail,summary=make_rows(geom,ang,radial,3)
        U=fields(rows,n,waist,tail)
        train=parts(rows,*U)
        resp=dict(geometry_width=width,d=d,n=int(n),angular=len(ang)-1,training=train,material=summary,
                  physical_guard=geom.window.report(d))
        save=out/f'complete-shape-with-the-actual-polar-clipping-edges-fitted-{level}.json'
        save.write_text(json.dumps(resp,indent=2,default=lambda q:q.item()))
        np.savez_compressed(out/f'global-fitted-curved-polar-primal-flux-and-closed-test-{level}.npz',
                            green=U[0],theta=U[1],stream=U[2],test=U[3],width=width,angles=ang,**dict(radial))
        print('TRUE_FITTED_COMPLETE_FAMILY_GREEN_STREAM_AND_PRESSURE',level,width,n,json.dumps(train),flush=True)
        adj,J=independent_adjoint(rows,n,waist,U[0],U[3])
        X,M,labels,hard,gauge=physical_stress(rows,geom.records,U[0],U[3],adj,U[1])
        tr=float(np.trace(M,axis1=1,axis2=2).sum())
        if abs(tr-2*J)>2e-8:raise ArithmeticError(('whole fitted area-variation audit',tr,J))
        if fine:
            np.savez_compressed(out/'real-world-adjoint-on-one-seam-fitted-polar-material-sphere.npz',
                                X=X,M=M,labels=labels,hard=hard,gauge=gauge,adjoint=adj,J=J,width=width)
        pod=height_data(rows,geom.records,X,M,J)
        items.append((pod,ang,radial))
        np.savez_compressed(out/f'whole-height-exact-material-metric-and-pressure-{level}.npz',**pod,
                            angles=ang,width=width,**dict(radial))
        worlds.append(np.concatenate([rr[-2] for rr in geom.records]))
        resp.update(pressure=J,trace=tr);save.write_text(json.dumps(resp,indent=2,default=lambda q:q.item()));del X,M,labels,hard,gauge,adj
        del geom,rows
        blind=Fitted(model,cfg['speed_coefficients'],save_stress=True)
        hold,nn,w,tt,hm=make_rows(blind,ang,radial,4)
        if nn!=n or tt!=tail:raise ArithmeticError('blind material mismatch')
        check=parts(hold,*U)
        resp.update(independent=check,independent_geometry=blind.window.report(d))
        if fine:worlds.append(np.concatenate([rr[-2] for rr in blind.records]))
        save.write_text(json.dumps(resp,indent=2,default=lambda q:q.item()));del hold,blind
        print('INDEPENDENT_FITTED_COMPLETE_POLAR_MATERIAL_CHECK',level,n,json.dumps(check),flush=True)

    solve_real_height_trials(items,worlds,width,out)


if __name__=='__main__':main()

#!/usr/bin/env python3
"""True metric-shape sensitivities of the finite reduced boundary flux.

Read the actual frozen annulus/disk state. An analytic transpose solve per
bending state gives derivatives with respect to every compact meridian bump
at once. Each perturbed p remains a genuine shared, unit-speed reference.
Independent nonlinear re-solves check the reported columns. The unchanged
prior calibration is never repeated.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
import time
import numpy as np
from numpy.polynomial import Polynomial
from scipy.linalg import solve
from scipy.optimize import lsq_linear
import r938_finite_annular_boundary_map_with_a_smooth_nonlinear_Hopf_disk as op

flat=op.flat


def bernstein_bound(poly):
    a=poly.coef;d=len(a)-1
    return max(abs(sum(a[k]*math.comb(i,k)/math.comb(d,k) for k in range(i+1))) for i in range(d+1))


class PhysicalModes:
    def __init__(self,model):
        x=Polynomial([0.,1.]);B=x**3*(1-x)**3
        self.poly=[B,B*(2*x-1),B*(6*x*x-6*x+1)]
        self.poly=[f/bernstein_bound(f.deriv(2)) for f in self.poly]
        self.segments=model.pieces;self.scales=[];self.names=[]
        for i,s in enumerate(self.segments):
            sig=min(np.sin(s['b'][0]),np.sin(s['b'][-1]))
            self.scales.append(float(sig*s['width']**2))
            self.names.extend(['piece_'+str(i)+'_legendre_'+str(j) for j in range(3)])
    def jets(self,i,x):
        w=self.segments[i]['width'];sc=self.scales[i]
        return np.stack([np.column_stack([sc*P.deriv(j)(x)/w**j for P in self.poly]) for j in range(3)])


class Perturbed(op.Shape):
    def attach(self,control):
        if not hasattr(self,'original_pieces'):
            self.original_pieces=self.pieces;self.modes=PhysicalModes(self)
        self.coeff=np.asarray(control,float).copy();segments=[]
        for i,old in enumerate(self.original_pieces):
            co=self.coeff[3*i:3*i+3];D,Dh,Dhh=self.modes.jets(i,old['x'])
            def angle(x,old=old,co=co,i=i):
                b,n=old['angle'](x);_,u,v=self.modes.jets(i,np.atleast_1d(x))
                h=-np.cos(b)+u@co;ss=1-h*h
                if np.any(ss<=0):raise ValueError('perturbed curve has a nonpositive vertical speed')
                sy=np.sqrt(ss);return np.arccos(-h),(np.sin(b)*n-v@co)/sy
            h=-np.cos(old['b'])+Dh@co;s2=1-h*h
            if min(s2)<=0:raise ValueError('nonpositive vertical speed at a material node')
            p=old['p']+D@co
            if min(p)<=.12:raise ValueError('material radius too small')
            seg={**old,'p':p,'b':np.arccos(-h),'n':(np.sin(old['b'])*old['n']-Dhh@co)/np.sqrt(s2),'angle':angle}
            segments.append(seg)
        self.pieces=segments
        return self

    def adjoint(self,z):
        y,Q=self.split(z);self.residual(z)
        c=np.zeros(self.total);c[(self.N-1)*self.Z+self.K+1]=1
        # At x=1, T_j(1)=1. The sine-two disk mixed entry
        # is (Q_0(1)-Q_-4(1))/lambda(d)^2, exactly.
        for k,sign in ((0,-1),(-4,1)):
            i=int(np.flatnonzero(self.nm==k)[0]);lo=self.N*self.Z+i*self.S;c[lo:lo+self.S]=sign*self.R**2
        J=self.jacobian(z);adj=solve(J.T,c,assume_a='gen')
        grad=[];at=0
        for i,seg in enumerate(self.pieces):
            idx=seg['ids'];p=seg['p'][:,None];b=seg['b'][:,None];n=seg['n'][:,None]
            h=-np.cos(b);sg=np.sin(b);D,Dh,Dhh=self.modes.jets(i,seg['x'])
            L=y[idx,:self.K+1]@self.cm/p;M=y[idx,self.K+1:]@self.sm/p**2
            lref=sg/p;lt=lref+self.a*L;N=(self.a*M*M-n*L)/lt
            nc=N@self.cm.T/len(self.u);nc[:,1:]*=2
            arow=adj[at:at+self.deg*self.Z].reshape(self.deg,self.Z);at+=self.deg*self.Z
            for j in range(3):
                ep=D[:,j,None];eh=Dh[:,j,None];ehh=Dhh[:,j,None]
                es=-h*eh/sg;en=(-ehh-n*es)/sg;elref=es/p-sg*ep/p**2
                el=-L*ep/p;em=-2*M*ep/p
                enormal=(2*self.a*M*em-en*L-n*el-N*(elref+self.a*el))/lt
                modes=enormal@self.cm.T/len(self.u);modes[:,1:]*=2
                da=eh*nc+h*modes;da[:,1:]+=-2*y[idx,self.K+1:]*self.k*ep/p**3
                db=-self.k*(ep*nc[:,1:]+p*modes[:,1:])
                # G=y_i-y_0-width*Q*f, S depends on shape only at the unchanged disk seam.
                grad.append(float(seg['width']*np.sum(arow*(self.mass[1:]@np.column_stack((da,db))))))
        check=float(np.linalg.norm(J.T@adj-c,np.inf))
        return np.asarray(grad),dict(transpose_residual=check,adjoint_inf=float(np.max(abs(adj))))

    def geometry(self):
        hi=1.;z=.1175;radius=np.hypot(hi,z);kap=0.;mins=1.;q,w=np.polynomial.legendre.leggauss(32);q=(q+1)/2;w=w/2
        for s in self.pieces:
            hc=s['width']/128
            for j in range(128):
                a,n=s['angle']((j+q)/128);a=np.asarray(a);n=np.asarray(n)
                zz=z+hc*np.dot(w,np.sin(a));p=hi-hc*np.dot(w,np.cos(a))
                radius=max(radius,np.hypot(max(hi,p),max(z,zz)));kap=max(kap,max(abs(n)),max(np.sin(a))/min(hi,p))
                mins=min(mins,min(np.sin(a)));hi=p;z=zz
        radius=max(radius,np.hypot(hi,z),z+1-np.cos(self.d));kap=max(kap,1.)
        return dict(sampled_D_envelope=2*radius,sampled_principal_max=kap,minimum_sampled_vertical_speed=mins,
                    true_disk_seam_radius_error=float(hi-np.sin(self.d)))


def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--shape-summary',required=True)
    ap.add_argument('--expected-shape-sha',required=True);ap.add_argument('--input-states',required=True)
    ap.add_argument('--output',default='r938_functional_moment_adjoint.json');ap.add_argument('--state-dir',default='r938_functional_states')
    ap.add_argument('--updates',type=int,default=3);args=ap.parse_args();clock=time.perf_counter_ns()
    inp=Path(args.shape_summary).read_bytes()
    if hashlib.sha256(inp).hexdigest()!=args.expected_shape_sha:raise ValueError('wrong finite shape receipt')
    old=json.loads(inp);dest=Path(args.state_dir);dest.mkdir(parents=True,exist_ok=True)
    out=dict(source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             prior_shape_receipt=args.expected_shape_sha,unchanged_shape_solves=0,levels=[],updates=[])
    def save():
        out['elapsed_ns']=time.perf_counter_ns()-clock;flat.save(args.output,out)
    save();active=None
    for level in old['fixed']:
        if 'state' not in level:continue
        meta=level['state'];fn=Path(args.input_states)/meta['name'];raw=fn.read_bytes()
        if hashlib.sha256(raw).hexdigest()!=meta['sha256']:raise ValueError('physical fixed shape state differs')
        tab=np.load(fn,allow_pickle=False);amps=tab['amplitudes'];Z=tab['solutions']
        K,deg,S=map(int,(tab['K'],tab['degree'],tab['disk_terms']))
        pars=(tab['row'],float(tab['beta']),float(tab['cone']),float(tab['recovery']))
        c=None;states={};gr=[];ff=[];aa=[];note=dict(K=K,degree=deg,source_state=meta,rows=[])
        for a,z,prior in zip(amps,Z,level['states']):
            if not prior.get('converged'):continue
            m=Perturbed(*pars,K,deg,S,float(a));n=3*len(m.pieces)
            if c is None:c=np.zeros(n)
            m.attach(c);rep=m.residual(z,True)
            if abs(rep['omitted_frequency_two_flux']-prior['omitted_frequency_two_flux'])>2e-8*(1+abs(prior['omitted_frequency_two_flux'])):
                raise ValueError('archived boundary map mismatch')
            row,cert=m.adjoint(z);note['rows'].append(dict(a=float(a),gradient=row.tolist(),check=cert,actual=rep))
            states[float(a)]=(m,z.copy());gr.append(row);ff.append(rep['omitted_frequency_two_flux']);aa.append(float(a))
        if aa:
            note['mode_names']=m.modes.names;sv=np.linalg.svd(np.array(gr),compute_uv=False)
            note['singular_values']=sv.tolist()
        out['levels'].append(note);save()
        if len(aa)>=3:active=(pars,K,deg,S,c,states,np.array(aa),np.array(gr),np.array(ff))
    if active is None:
        out['status']='fewer than three completed finite bending states; archived derivatives retained';save();return
    pars,K,deg,S,c,states,av,G,res=active
    # Choose a spread of actual nonzero amplitudes plus the first trace. Independent
    # original amplitudes left out of training remain available for validation.
    ix=np.unique(np.rint(np.linspace(0,len(av)-1,min(5,len(av)))).astype(int));chosen=av[ix]
    def trial(co,keys,last):
        models={};F=[];rec=[]
        for a in keys:
            src=Perturbed(*pars,K,deg,S,float(a)).attach(co)
            z,v=src.solve(last[float(a)])
            if not v['converged']:raise ValueError('new material boundary solution failed at '+str(a))
            models[float(a)]=(src,z);F.append(v['omitted_frequency_two_flux']);rec.append(v)
        return np.array(F),models,rec
    # Independent nonlinear central difference checks an actual material direction.
    direction=G[ix[-1]].copy();direction/=max(1e-15,np.max(abs(direction)))
    audited=[]
    for h in ((.003,.001) if np.max(abs(direction))>0 else ()):
        try:
            plus=trial(h*direction,[chosen[0],chosen[-1]],states)[0];minus=trial(-h*direction,[chosen[0],chosen[-1]],states)[0]
            fd=(plus-minus)/(2*h);exact=G[ix[[0,-1]]]@direction
            audited.append(dict(h=h,nonlinear_central=fd.tolist(),analytic=exact.tolist(),absolute_error=abs(fd-exact).tolist()))
        except (ValueError,np.linalg.LinAlgError) as er:audited.append(dict(h=h,error=str(er)))
    out['directional_checks']=audited;save()
    f=res[ix];g=G[ix];last=states;out['calibration_amplitudes']=chosen.tolist()
    for j in range(args.updates):
        # Each curvature-normalized compact column changes at most one local
        # source segment. Bound all coefficients so a wide initial tube remains plausible.
        scale=np.maximum(np.linalg.norm(g,axis=1),1e-12)
        A=g/scale[:,None];b=-f/scale
        # Keep the levels close to the actual archived reference and penalize
        # unnecessary curvature in the common initial surface.
        damp=max(2e-9,1e-4*np.linalg.norm(A,2))
        rr=lsq_linear(np.vstack((A,damp*np.eye(len(c)))),np.r_[b,np.zeros(len(c))],
            bounds=(np.maximum(-.12,-.33-c),np.minimum(.12,.33-c)),tol=1e-10)
        d=rr.x
        if np.max(abs(d))<1e-13:break
        row=dict(step=j,initial_flux=f.tolist(),linear_prediction=(f+g@d).tolist(),trials=[]);out['updates'].append(row)
        accepted=False
        for rate in (1.,.5,.25,.125,.0625):
            try: nf,mv,rec=trial(c+rate*d,chosen,last)
            except (ValueError,np.linalg.LinAlgError) as er:
                row['trials'].append(dict(rate=rate,reason=str(er)));continue
            rs=float(np.linalg.norm(nf/scale));row['trials'].append(dict(rate=rate,flux=nf.tolist(),normalized_norm=rs))
            if rs>=np.linalg.norm(f/scale):continue
            geo=next(iter(mv.values()))[0].geometry()
            row['trials'][-1]['sampled_initial_geometry']=geo
            if geo['sampled_D_envelope']*geo['sampled_principal_max']>10 or abs(geo['true_disk_seam_radius_error'])>5e-9:continue
            c=c+rate*d;f=nf;last={**last,**mv};g=np.stack([mv[float(a)][0].adjoint(mv[float(a)][1])[0] for a in chosen])
            row['accepted_controls']=c.tolist();row['fresh_gradients']=g.tolist();row['new_material_geometry']=geo
            file=dest/('updated_'+str(j)+'.npz');np.savez_compressed(file,controls=c,row=pars[0],beta=pars[1],cone=pars[2],recovery=pars[3],
                 amplitudes=chosen,solutions=np.stack([mv[float(a)][1] for a in chosen]),K=K,degree=deg,disk_terms=S)
            row['state']=dict(name=file.name,sha256=hashlib.sha256(file.read_bytes()).hexdigest());accepted=True;break
        save()
        if not accepted:break
    out['frozen_controls']=c.tolist();out['independent_fixed_levels']=[]
    if np.any(c):
        for kk,nd,ss in ((max(3,K-1),max(9,deg-4),max(4,S-1)),(K,deg,S),(K+1,deg+3,S+1)):
            note=dict(K=kk,degree=nd,disk_terms=ss,cases=[]);out['independent_fixed_levels'].append(note)
            for a in av:
                try:
                    m=Perturbed(*pars,kk,nd,ss,float(a)).attach(c);z,r=m.solve(last[float(a)])
                    r['offgrid']=m.offgrid(z)
                    if r['converged']:r['true_XYZ']=m.cartesian(z,nu=24+8*kk)
                    note['cases'].append(r)
                except (ValueError,np.linalg.LinAlgError) as er:
                    note['cases'].append(dict(a=float(a),error=str(er)));break
                save()
    out['status']='completed genuine physical directions from frozen boundary states';save()


if __name__=='__main__':main()

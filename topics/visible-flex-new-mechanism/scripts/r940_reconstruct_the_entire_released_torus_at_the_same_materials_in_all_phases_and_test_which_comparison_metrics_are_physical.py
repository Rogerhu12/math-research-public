"""Restore arbitrary real material points and compare one smooth metric to actual physical slices."""
from fractions import Fraction as F
from pathlib import Path
import json
import numpy as np
from flint import ctx
import r940_couple_the_selected_complete_torus_phase_origin_to_both_actual_rolling_ball_contacts_and_a_free_smooth_world_metric as next_step
phase=next_step.phase;family=phase.family;a=phase.anchored;joint=phase.joint;fit=phase.fit;tr=phase.tr
def time_weights(t,n):
    i=min(n-2,int(t*(n-1)));u=float(t*(n-1)-i)
    return [(j,w) for j,w in ((i,1-u),(i+1,u)) if w]
def jets(z,coef,origin=(0,0)):
    return np.stack([B@coef.reshape(-1,3) for B in fit.spline_all((z-origin)%1.,*coef.shape[:2])],axis=1)
def const(x,a):
    q=np.zeros_like(x);q[:,0]=a;return q
def mul(x,y):
    q=np.empty_like(x);q[:,:1]=x[:,:1]*y[:,:1];q[:,1:]=x[:,:1]*y[:,1:]+y[:,:1]*x[:,1:]
    q[:,3:]+=x[:,[1,1,2]]*y[:,[1,2,2]]+x[:,[1,2,2]]*y[:,[1,1,2]]
    return q
def unary(x,v,d,dd):
    q=np.empty_like(x);q[:,0]=v;q[:,1:]=d[:,None]*x[:,1:]
    q[:,3:]+=dd[:,None]*x[:,[1,1,2]]*x[:,[1,2,2]]
    return q
def ex(x):
    w=np.exp(x[:,0]);return unary(x,w,w,w)
def power(x,k):
    u=x[:,0];return unary(x,u**k,k*u**(k-1),k*(k-1)*u**(k-2))
def congruence(l,b,c,e,f,g):
    h0=mul(mul(l,l),e);h1=mul(l,mul(b,e)+mul(c,f));h2=mul(mul(b,b),e)+2*mul(mul(b,c),f)+mul(mul(c,c),g)
    return h0,h1,h2
def metricjet(z,P,y):
    frame=jets(z,P['source_frame'],P['source_origin'])
    T=jets(z,P['common_coefficients']);m=(T[:,:,0]+T[:,:,2])/2;p=(T[:,:,0]-T[:,:,2])/2;b=T[:,:,1]
    u=mul(p,p)+mul(b,b);ch=const(u,1);sh=ch.copy();pc=ch.copy();ps=sh.copy()
    for j in range(1,25):
        pc=mul(pc,u)/((2*j)*(2*j-1));ps=mul(ps,u)/((2*j)*(2*j+1))
        ch+=pc;sh+=ps
    if np.max(abs(pc))+np.max(abs(ps))>2e-14:raise ArithmeticError('matrix exponential remainder too large')
    E,F0,G=mul(ex(m),ch+mul(p,sh)),mul(ex(m),mul(b,sh)),mul(ex(m),ch-mul(p,sh))
    l=ex(frame[:,:,0]);h=congruence(l,mul(l,frame[:,:,1]),ex(frame[:,:,2]),E,F0,G)
    if y is not None:
        corr=jets(z,y.reshape(7,5,3));A=power(h[0],.5);B=mul(h[1],power(A,-1));C=power(h[2]-mul(B,B),.5)
        h=congruence(A,B,C,corr[:,:,0]+const(A,1),corr[:,:,1],corr[:,:,2]+const(A,1))
    return h
def gramjet(z,P,y):
    h0,h1,h2=metricjet(z,P,y)
    det=h0[:,0]*h2[:,0]-h1[:,0]**2
    inv=fit.unpacked(np.column_stack((h2[:,0],-h1[:,0],h0[:,0]))/det[:,None])
    g11=np.column_stack((h0[:,1]/2,h1[:,1]-h0[:,2]/2))
    g12=np.column_stack((h0[:,2],h2[:,1]))/2
    g22=np.column_stack((h1[:,2]-h2[:,1]/2,h2[:,2]/2))
    bil=lambda l,r:np.einsum('pi,pij,pj->p',l,inv,r)
    K=(h1[:,4]-(h0[:,5]+h2[:,3])/2+bil(g12,g12)-bil(g11,g22))/det
    return fit.unpacked(np.column_stack((h0[:,0],h1[:,0],h2[:,0]))),K,np.sqrt(det)

class Restore:
    def __init__(self,guide_factory=None):
        self.guide_factory=family.FixedMaterialGuide if guide_factory is None else guide_factory
        self.m=family.old.ray.FastMovie();self.m.s.m.outward=self.m.s.gauge
        self.model=phase.read('whole-continuous-shear-and-genuine-shape-six-jets-on-released-torus-markers.npz')
        self.A=phase.read('true-focal-repair-of-the-coupled-physical-and-material-torus-proposal.npz');self.raw=phase.read('released-endpoint-parabolic-shape-controls.npz')
        self.first=phase.read('joint-released-marker-torus-world-and-positive-metric-step.npz')
        self.second=phase.read('joint-material-two-moving-marker-neighborhoods-and-common-metric.npz')
        self.prior=phase.read('actual-complete-torus-registered-with-one-physical-origin-and-one-smooth-tensor.npz')
        pp=list(Path('.').rglob('world-material-and-all-actual-rolling-pairs-on-the-selected-torus-registration.npz'))
        self.current=np.load(pp[0]) if pp else {}
        self.sites=list(zip(*[self.A[k] for k in ('focal_centers','focal_normals','focal_tangents')]))
        self.m.anchor=self.A['world_centers'];self.m.direction=self.A['world_directions']
        self.pars=tuple(self.model[k] for k in ('unimodular_chart','shear_first','shear_second'))
        self.mat=a.MaterialMap(self.prior['macro_material'])
    def at(self,t,z):
        m=self.m;P=self.prior;interp=time_weights(t,9);nt=len(z)
        if 'material_controls' in self.current:
            c=sum(w*self.current['material_controls'][i] for i,w in interp);xi=z.copy()
            for it in range(15):
                q,jj=self.mat.apply(xi,c);err=family.wrap(q-z)
                if np.max(abs(err))<1e-13:break
                xi-=np.linalg.solve(tr(jj),err[:,:,None])[:,:,0]
            else:raise ArithmeticError('inverse additional material map')
            ie=np.linalg.inv(jj)
        else:xi=z;ie=np.broadcast_to(np.eye(2),(nt,2,2))
        old=phase.undo(xi-float(t)*P['translation'],float(t)*float(P['shear_amplitude']),self.pars)
        _,jr=family.transport(old,float(t)*float(P['shear_amplitude']),*self.pars)
        zbase,j0=family.transport(np.vstack((self.model['source_harmonic'],old)),t,*self.pars)
        raw,j1,res=family.chart.invert(family.ph.linear(m.co,t),zbase+family.ph.linear(m.origins,t))
        loc=self.guide_factory(m.phase(t),raw[:2])
        W,stats=loc.evaluate(raw[2:]);ref=family.chart.grid(99,57,(.339,.163));wref=m.geo(t,ref)
        sc=family.ph.state(m,t,(wref,np.broadcast_to(np.eye(2),(len(ref),2,2)),ref),self.A['coef'])['scale']
        # The spatially constant first area normalization is common to every evaluation.
        def gaussian(w):
            g=w.copy()
            for i,v in interp:
                if np.any(self.A['coef'][i]):g+=v*(family.ph.columns(w,m.anchor[i],m.direction[i])@self.A['coef'][i])
            return sc*g
        corrected=lambda w:family.correct(gaussian(w),self.sites,self.A['repair_proposal'],t)
        scale=np.sqrt(m.s.area/family.ph.areas(corrected(wref)).mean())
        base=scale*corrected(W);y=base.copy()
        for i,k in [(0,1-float(t)),(1,float(t))]:
            if k:
                cs=tuple(self.raw[q+str(i)] for q in ('centers','normals','tangents'))
                y+=k*self.model['physical_steps'][i]*(family.phys.values(base,cs,float(self.raw['width']))@self.raw['coeff'+str(i)])
        def next_world(w,table,prefix,coeff,pin):
            r=w.copy()
            for i,k in interp:
                fs=phase.shape_bases(table,prefix,i);B=joint.basis(w,fs)
                if pin is not None:B=np.concatenate((B,a.ball_basis(w,pin[i])),axis=-1)
                r+=k*(B@coeff[i])
            return r
        fc=self.first;nc=len(fc['world_fields_0_0'])
        y=next_world(y,fc,'world_fields_',fc['raw_world_delta'].reshape(9,nc)*fc['accepted_step'],None)
        if 'alpha' in self.second:y=next_world(y,self.second,'stage_world_',self.second['physical_coeff'],self.second['pins'])
        if 'world_controls' in self.current:y=next_world(y,self.current,'field_',self.current['world_controls'],self.current['world_centers'])
        tang=ie@np.linalg.inv(jr)@j0[2:]@j1[2:]@y[:,1:3]
        return y,tang,float(stats['min_speed'])
def main():
    ctx.prec=128;obj=Restore();P=obj.prior
    phase_grid=[F(j,48) for j in range(49)];grid=family.chart.grid(43,23,(.187,.731))
    labs=np.vstack((P['macro_material'],grid));W=[];G=[];K=[];rad=[];trans=[]
    hcoeff=obj.current['target_controls'] if 'target_controls' in obj.current else None
    h,cur,ar=gramjet(labs,P,hcoeff);inv=np.linalg.inv(np.linalg.cholesky(h))
    dense=family.chart.grid(117,61,(.177,.861));hh,cc,aa=gramjet(dense,P,hcoeff)
    # Directly check all three transported spatial first and second derivatives on the target.
    audit=grid[::61];num=2e-5;hh=metricjet(audit,P,hcoeff)
    sample=lambda p:np.stack([v[:,0] for v in metricjet(p%1.,P,hcoeff)],axis=1)
    center=sample(audit);deriv=[]
    for i in (0,1):
        e=num*np.eye(2)[i];l=sample(audit-e);rr=sample(audit+e)
        true=np.stack([v[:,i+1] for v in hh],axis=1)
        row=np.stack([v[:,3 if i==0 else 5] for v in hh],axis=1)
        deriv.extend([float(np.max(abs((rr-l)/(2*num)-true))/(1+np.max(abs(true)))),
                      float(np.max(abs((rr+l-2*center)/num**2-row))/(1+np.max(abs(row))))])
    e,f=num*np.eye(2);fd=(sample(audit+e+f)-sample(audit+e-f)-sample(audit-e+f)+sample(audit-e-f))/(4*num**2)
    v=np.stack([w[:,4] for w in hh],axis=1);deriv.append(float(np.max(abs(fd-v))/(1+np.max(abs(v)))))
    if max(deriv)>2e-4:raise ArithmeticError(('actual target directional derivatives',deriv))
    for j,t in enumerate(phase_grid):
        w,T,c=obj.at(t,labs);g=phase.measure(T);curv=joint.data.geometry(w)[4]
        W.append(w);G.append(g);K.append(np.prod(curv,axis=1));rad.append(joint.sample_geometry(w));trans.append(c)
        if j%4==0:
            np.savez_compressed('same-materials-all-real-times-physical-reference.npz',time=np.arange(j+1)/48,labels=labs,world_six=W,gram=G,gaussian=K,target=h)
            print('TRUE COMMON COORDINATE',j,c,rad[-1],flush=True)
    W=np.array(W);G=np.array(G);K=np.array(K);r=np.array(rad);live=np.log(np.linalg.eigvalsh(inv[None]@G@tr(inv)[None]))
    real=[]
    for j,g in enumerate(G):
        L=np.linalg.inv(np.linalg.cholesky(g))
        eig=np.log(np.linalg.eigvalsh(L[None]@G@tr(L)[None]));lo=float(eig.min());hi=float(eig.max());k=(lo+hi)/2
        real.append(dict(phase=j,world_scale=float(np.exp(k/2)),raw=max(abs(lo),abs(hi)),optimal=(hi-lo)/2,Kmin=float(K[j].min()/np.exp(k)),Kmax=float(K[j].max()/np.exp(k))))
    selected=min(real,key=lambda v:v['optimal'])
    # Every two phase generalized-Riemannian log distance is at most twice a common log radius.
    lower=max(k['raw'] for k in real)/2
    out=dict(phase_count=len(G),material_count=len(labs),actual_reference=selected,pairwise_log_lower=lower,target_spatial_jet_finite_difference=deriv,
       explicit_target_log=float(abs(live).max()),even_log=float(abs(live[::2]).max()),odd_log=float(abs(live[1::2]).max()),
       rms=float(np.sqrt(np.mean(live**2))),numeric_target_K=[float(cc.min()),float(cc.max())],
       numeric_target_area=float(aa.mean()),numeric_negative_mass=float(np.mean(np.maximum(-cc,0)*aa)),
       worst_radius=float(r[:,:2].min()),D0=float(r[0,2]),chords=[float(r[j,3]) for j in (0,-1)],
       macro=float(abs(r[-1,3]-r[0,3])/2),minimum_guide_speed=min(trans),all_real_slices=real)
    np.savez_compressed('same-materials-all-real-times-physical-reference.npz',time=np.arange(49)/48,labels=labs,world_six=W,gram=G,gaussian=K,target=h,reference_index=selected['phase'],reference_scale=selected['world_scale'])
    Path('the-same-material-real-torus-comparison-and-physical-anchors.json').write_text(json.dumps(out,indent=2))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)
if __name__=='__main__':main()

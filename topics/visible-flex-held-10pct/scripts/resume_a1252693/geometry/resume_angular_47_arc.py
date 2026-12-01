"""Resume the actual M47 fold with the original augmented nonlinear equations and one physical phase condition."""
import argparse
import json
from pathlib import Path
import sys

import numpy as np

from affine_macro_model import install_background,metric_key,specification
from annulus_lobatto import Annulus,Q,fl,assemble,restrict_or_lift
from annulus_bordered_homotopy import step as bordered_step
from run_angular_refinement import digest,read,write,refresh_if_due,run

HERE=Path(__file__).resolve().parent
METRIC='7dbece97bee21ef7c3c7ea5c340752e391896712bd0edc115d6dd1c910ca077c'
F42='e7eff83dd7774fa5ff4d1699d9f72794ee7c3921015bd4eea9dfe9ed4b3af873'
F46='29fd86ecb2e2849fd1b9a2e8bf2f8292a640e800a8b74e6604d13f3f26b13724'
CUT='a2ed4e3fc80e11bc2572bea8b3bb5e4bbd4fed2be8d4d879e987668f4eac9c34'
PORT='ee380f867a8566710ec212e23612da0659e11f80c9c29ee613c42f02ae8422e6'


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,required=True)
    p.add_argument('--max-steps',type=int,default=64);p.add_argument('--max-attempts',type=int,default=95)
    a=p.parse_args();r=a.root.resolve();out=r/'arc-47';out.mkdir()
    modes=r/'earned';manifest=read(modes/'one-mode-sha256.json');path=read(modes/'one-mode-path.json')
    for name,sha in manifest.items():assert digest(modes/name)==sha
    f46=modes/'m46/ring-single/field-000.npz';initial=modes/'m47/ring-single/latest-homotopy.npz'
    assert digest(f46)==F46 and path['initial_field']==F42 and path['source_m42_cut']==CUT
    assert path['stages'][-1]['modes']==47 and path['stages'][-1]['exit']!=0 and path['stages'][-1]['last_homotopy_sha256']==digest(initial)
    old=read(f46.parent/'final.json');geom=f46.parent/old['geometry'];g=read(geom);f=np.load(f46)
    m=47;k=2*m+1;H=np.r_[f['Hphysical'],0.];coef=f['coefficients'];t=f['x']
    r42=r/'source-42';sel=read(r42/'m42/selected.json');sh=r42/sel['packet'];sf=r42/sel['field']
    assert digest(sf)==F42 and sel['label']=='free-002'
    assert np.array_equal(np.r_[np.load(sf)['Hphysical'],np.zeros(5)],H)
    assert g==specification(g['log_bernstein'],coef) and metric_key(g)==METRIC==f['geometry'].item()
    cut=r/'deep-42/actual-native/jets/boundary.npz';bb=np.load(cut);cr=read(cut.with_name('return.json'))
    port=r/'graphs/m48/linear-port.json';pr=read(port)
    assert digest(cut)==CUT and cr['saved_root']=='381b605ef89449c45469848dc0cfb51cca57270589f30f0c14edf19214f3c0d6'
    assert digest(port)==PORT and digest(port.with_name('graph.json.gz'))==pr['graph_sha256'] and pr['modes']==48
    fl.RO=Q(1,100000);cells=[(Q(l),Q(u),list(map(Q,v))) for l,u,v in g['log_bernstein']]
    md=Annulus(fl.numerical(cells),H.copy(),np.asarray(pr['D'][:m]),400);install_background(md,coef)
    md.U0[:42]=bb['U'];md.P0[:43]=bb['P'];md.J0[:43,:42]=bb['J']
    seed=np.c_[restrict_or_lift(f['y'].T,m),restrict_or_lift(f['dy'].T,m)]
    F0,d0=assemble(md,t,seed,1.);base=F0.reshape(seed.shape);z=np.load(initial)
    x=np.c_[z['y'].T,z['dy'].T];tau=float(z['fraction'])
    assert np.array_equal(t,z['x']) and z['metric'].item()==METRIC and x.shape==seed.shape and tau==path['stages'][-1]['last_homotopy_fraction']
    def residual(field,level):
        eq,domain=assemble(md,t,field,1.)
        return eq-(1.-level)*F0,domain
    rr,dd=residual(x,tau);assert max(abs(rr))<2e-9 and d0>0 and dd>0
    # A fixed Hilbert norm on the finite state. Include both physical jet rows,
    # with Fourier weights fixed before the continuation and radial trapezoidal mass.
    radial=np.r_[np.diff(t)[0]/2,(t[2:]-t[:-2])/2,np.diff(t)[-1]/2]/(t[-1]-t[0])
    n=2*np.arange(1,m+1)
    weight=radial[:,None]*np.r_[n.astype(float)**4,1.,n.astype(float)**2,n.astype(float)**2,1.,np.ones(m)][None,:]
    assert weight.shape==x.shape and np.all(weight>0)
    def length(x,dt):return float(np.sqrt(np.sum(weight*x*x)+dt*dt))
    def accurate_unit(guess):
        y=guess.copy();audit=[]
        zero=np.zeros_like(y)
        for it in range(11):
            eq,dom=residual(y,1.);err=float(np.max(abs(eq)))
            if dom>0 and err<2e-9:return y,err,audit
            delta,dt,d=bordered_step(md,t,y,1.,base,zero,1.,0.)
            audit.append(d);assert abs(dt)<1e-8
            merit=eq@eq
            for b in range(13):
                test=y-2.**(-b)*delta;en,dn=residual(test,1.)
                if dn>0 and en@en<merit:y=test;break
            else:return None,None,audit
        return None,None,audit
    tangent,tt,first=bordered_step(md,t,x,tau,base)
    scale=length(tangent,tt);sign=1. if tt>=0 else -1.
    tangent*=sign/scale;tt*=sign/scale
    source=dict(seed=F46,partial=digest(initial),metric=METRIC,cut=CUT,port=PORT,starting_tau=tau,starting_original_family_residual=float(np.max(abs(rr))),
                H_hex=[float(v).hex() for v in H],coefficients_hex=[float(v).hex() for v in coef],first_extended_tangent=first)
    write(out/'source.json',source);history=[];ds=.003;passed=0
    for attempt in range(a.max_attempts):
        refresh_if_due(r)
        px=x+ds*tangent;pt=tau+ds*tt;test=px.copy();lev=pt
        covec=weight*tangent;norms=[];checks=[];accepted=False
        try:
            for j in range(10):
                refresh_if_due(r)
                rr,dd=residual(test,lev);ph=float(np.sum(covec*(test-px))+tt*(lev-pt))
                raw=float(np.max(abs(rr)));norms.append([raw,abs(ph)])
                if dd>0 and max(raw,abs(ph))<2e-9:accepted=True;break
                dX,dT,cc=bordered_step(md,t,test,lev,base,covec,tt,ph);checks.append(cc);merit=rr@rr+ph*ph
                for b in range(13):
                    alpha=2.**(-b);gx=test-alpha*dX;gt=lev-alpha*dT;dz,dn=residual(gx,gt)
                    gp=float(np.sum(covec*(gx-px))+tt*(gt-pt))
                    if dn>0 and dz@dz+gp*gp<(1-1e-5*alpha)*merit:test,lev=gx,gt;break
                else:break
            failure=None
        except (ArithmeticError,np.linalg.LinAlgError,FloatingPointError) as exc:
            failure=str(exc)
        item=dict(attempt=attempt,accepted=accepted,predictor_dtau_ds=tt,previous_tau=tau,predicted_tau=pt,tau=float(lev),ds=ds,original_homotopy_and_phase=norms,
                  augmented_linear_rechecks=checks,failure=failure)
        history.append(item);write(out/'history.json',history)
        if not accepted:
            ds*=.5
            if ds<2e-7:break
            continue
        passed+=1;last=x;lasttau=tau;x=test;tau=float(lev);jump=x-last;dt=tau-lasttau;nn=length(jump,dt)
        if nn==0:raise ArithmeticError('Zero step on augmented branch')
        tangent=jump/nn;tt=dt/nn
        dest=out/f'arc-{passed:03d}.npz';np.savez_compressed(dest,x=t,state=x,tau=tau,physical_H=H,coefficients=coef,metric=METRIC)
        item.update(checkpoint=dest.name,checkpoint_sha256=digest(dest),secant_dtau_ds=tt);write(out/'history.json',history)
        print('ACCEPTED_AUGMENTED_47',passed,tau,tt,ds,norms[-1],flush=True);refresh_if_due(r)
        if (lasttau-1.)*(tau-1.)<=0:
            guess=last+(1.-lasttau)/(tau-lasttau)*jump
            unit,err,uq=accurate_unit(guess)
            if unit is not None:
                point=out/'unit.npz';np.savez_compressed(point,state=unit,x=t,Hphysical=H,coefficients=coef,geometry=METRIC,angles=400)
                write(point.with_suffix('.json'),dict(sha256=digest(point),seed=F46,source_port=PORT,source_cut=CUT,metric=METRIC,fraction=1.,root_original_residual=err,original_linear_rechecks=uq))
                ring=out/'ring-original'
                code=run([sys.executable,'-u',HERE/'annulus_angular_response.py','--field',f46,'--geometry',geom,'--port',port,
                    '--native-anchor-field',sf,'--boundary',cut,'--rim-shoulder',sh,'--modes',47,'--angles',400,'--tol',2e-9,
                    '--verified-unit-iterate',point,'--out',ring],r);assert code==0
                row=read(ring/'final.json');actual=ring/row['field'];assert row['accepted'] and row['field_sha256']==digest(actual)
                assert run([sys.executable,'-u',HERE/'annulus_angular_spectrum.py','--field',actual,'--geometry',geom,'--out',ring/'spectrum.json'],r)==0
                write(out/'final.json',dict(modes=47,actual_field=digest(actual),spectral_readback=digest(ring/'spectrum.json'),original_rows=row['original_node_mid_boundary_residual']))
                return
        if tau<0 and tt<0:break
        if passed>=a.max_steps:break
        if len(norms)<=4:ds=min(.035,ds*1.4)
        elif len(norms)>=7:ds*=.65
    raise RuntimeError('The finite augmented branch is archived; it has no verified tau=1 original M47 certificate')


def rules_if_due(r):
    from run_angular_refinement import check_rules
    check_rules(r)


if __name__=='__main__':main()

"""Design on the authenticated new Gram-return root with its own new native, 45 columns, and the exact measured whole-circle bound."""
from pathlib import Path
from rim_gram_response import CosineRim
import argparse, json, hashlib
import numpy as np
from scipy.optimize import linprog
from fresh_spectral_step import BASE, REF, split, rational
from null_defect_step import interp, hot
from spectral_trace_step import samples,collar
from rim_trace_objective import RimObjective
from annulus_lobatto import Annulus,Q,fl,assemble,physical
from affine_macro_model import install_background
from annulus_angular_spectrum import sample
from annulus_quartic_step import quartic_step
from radial977_joint_return import actual_shape
from guarded_secant_mixture import sha

def read(f):return json.loads(f.read_bytes())
def write(f,o):f.write_text(json.dumps(o,indent=2,allow_nan=False)+'\n')
def unpack(p):
    with np.load(p) as z:return z['x'],z['y'].T,z['dy'].T,np.r_[z['coefficients'],z['Hphysical']]
def spectrum(md,x,y,v,nth):
    rows=[]
    for tt,yy,vv in samples(x,y,v):
        for k in range(0,len(tt),32):
            s=slice(k,k+32);a=sample(md,tt[s],yy[s],vv[s],md.M,nth)
            rows.append(np.c_[a['root_mean_square_high'],a['high8_radial_hessian']])
    return np.vstack(rows)
def correct_full(md,x,X,E):
    F,D=assemble(md,x,X,1.);r0,ss=np.max(abs(F)),np.linalg.norm(F);best=(0.,X,r0,ss)
    for sign in (1.,-1.):
        Y,ln=quartic_step(md,x,X,-4*sign*E,1.)
        if Y is None:continue
        F,D=assemble(md,x,Y,1.);rr,nn=np.max(abs(F)),np.linalg.norm(F)
        if D>0 and rr<=r0 and nn<best[-1]:best=(4*sign*ln['step'],Y,rr,nn)
    return best
def main():
    p=argparse.ArgumentParser()
    for k in ('paid','previous','out','ratio','harmonics'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--trust',type=float,default=.055);p.add_argument('--floor',type=float,default=.2990)
    p.add_argument('--cone-margin',type=float,default=2e-8);p.add_argument('--initial',type=Path);p.add_argument('--loops',type=int,default=5);args=p.parse_args();p0=args.paid;out=args.out;out.mkdir(exist_ok=True,parents=True)
    receipt=p0/'genuine-ring.json';selected=read(receipt);root_receipt=selected
    assert selected['field']=='5cd6c5d790e2fe4075db6d1788cb093c382eb301d2666444a8744a48acbda3ed'
    assert selected['source_anchor']=='eb3fb1c1e6b6a414ae57f84525efa76c192ac7c2872b39299be21af885c5f9d9'
    assert selected['actual_original_rows']<2e-9 and selected['actual_domain']>0
    ck=read(p0/'checkpoint-columns.json')
    assert ck['phase']=='columns' and ck['target']=='62e54b7018f1c53640836f01443b5d85d541e96671fd6c0b178ef6cbdd65cb1f' and ck['parent_center_artifact']=='15612126769'
    assert ck['small_receipts']['genuine-ring.json']==sha(receipt) and ck['small_receipts']['columns/receipt.json']==sha(p0/'columns/receipt.json')
    assert ck['small_receipts']['quad/result.json']==sha(p0/'quad/result.json')
    scan=read(p0/'annulus/history.json')
    chosen=next(z for z in scan if z['accepted'] and z['field_sha256']==selected['field'])
    fp=p0/'annulus'/chosen['field'];gp=p0/'annulus'/chosen['geometry']
    assert sha(fp)==root_receipt['field']==selected['field'] and sha(gp)==selected['geometry']
    prior_id=sha(args.previous)
    assert any(z['accepted'] and z['field_sha256']==prior_id for z in scan) and prior_id!=selected['field']
    ratio=read(args.ratio);assert ratio['field']==selected['field'] and ratio['paired_receipt']==sha(p0/'true-rim.json')
    tp=p0/'columns/all-node-tangents.npz';packet=p0/'columns/macro-columns.npz';rp=p0/'columns/receipt.json'
    rec=read(rp); assert sha(fp)==rec['field'] and sha(tp)==rec['nodal_tangent_file'] and sha(packet)==rec['guard_and_column_packet']
    x,y,v,origin=unpack(fp);xp,yp,vp,prev=unpack(args.previous);assert np.array_equal(x,xp)
    n=len(x)-1;m=32;H=origin[13:];sh=read(p0/'shoulder/dirichlet-001/summary.json')
    assert sh['raw_sha256']==rec['actual_shoulder'] and sh['quintic_sha256']==rec['actual_shoulder_physical']
    cut=p0/'native/cut-quad/boundary.npz'
    assert sha(cut)==rec['true_cut']
    with np.load(cut) as z:U,P,J=z['U'],z['P'],z['J']
    with np.load(fp) as z:
        groups=[[[rational(t) for t in side] for side in pair] for pair in ((z['slope'],sh['physical_slope']),(z['second'],sh['physical_second']))]
        exact=read(args.harmonics)
        assert exact['field']==selected['field'] and exact['actual_ratio']==sha(args.ratio) and not exact['maximum_location']['interior_above_both_axes']
        assert sha(args.harmonics)=='79bebf41312024eb90cd9857d939c1e360889b801dac71cefb0933e50baadc28'
        budget=float(Q(exact['maximum_location']['exact_sup']))
        W=float(z['W']);R=float(z['R'])
        assert ratio['shoulder_physical']==sh['quintic_sha256']==sha(p0/'shoulder/dirichlet-001/physical.npz') and ratio['metric']==rec['metric']
    quad=read(p0/'quad/result.json');assert quad['reentry']['accepted'] and quad['field']==rec['field'] and quad['metric']==rec['metric']
    assert quad['cut']==sha(cut) and quad['outer']==rec['actual_outer']==sha(p0/'native/outer-quad/outer-dn.npz')
    with np.load(packet) as z:
        b=z['actual_shoulder_values']-z['value'];jj=z['actual_shoulder_jacobian']-z['Jphysical']
        newton=np.linalg.lstsq(jj[:m],-b[:m],rcond=1e-13)[0]
        scH=np.maximum.reduce((abs(newton),.35*abs(H),max(abs(H[0]),1e-8)*2e-7/np.arange(1,m+1)**2))
        wins=json.loads(z['windows'].item());scale=np.r_[[.22 if w[0]=='relative' else .015 for w in wins],scH]
        gram=CosineRim(32,256,R,W);hg,rs=gram.get_packet(z)
        rim=RimObjective(z,True,independent_budget=budget);cq=collar(wins);g=np.r_[np.zeros(13),z['support_gap_height_jacobian']]
    with np.load(tp) as z:
        assert np.array_equal(z['column_order'],np.r_[np.arange(13),2*np.arange(1,33)])
        dy=z['y_tangent']*scale;dv=z['dy_tangent']*scale
    ep=yp-y-dy@((prev-origin)/scale);ev=vp-v-dv@((prev-origin)/scale);E=np.c_[ep,ev]
    geo=read(gp);fl.RO=Q(1,100000)
    bg=fl.numerical([(Q(l),Q(h),list(map(Q,k))) for l,h,k in geo['log_bernstein']])
    def model(final,angles=264):
        md=Annulus(bg,final[13:].copy(),np.zeros(m),angles);install_background(md,final[:13]);md.U0,md.P0,md.J0=U,P,J
        return md
    zero=np.zeros(45);md0=model(origin);base=spectrum(md0,x,y,v,264);maxs=base.max(axis=0)
    use=hot(base,n);baseF,_=assemble(md0,x,np.c_[y,v],1.);initial_shape=actual_shape(model(origin,528),x,y,v)
    current_candidate=None
    def global_amplitude(z):
        dest=origin+scale*z;md=model(dest);Y=np.c_[y+dy@z,v+dv@z]
        # All 977 original node equations, 976 midpoints and full affine boundary rows.
        f0=assemble(md,x,Y,1.)[0];plus=assemble(md,x,Y+E,1.)[0];minus=assemble(md,x,Y-E,1.)[0]
        lin=(plus-minus)/2;quad=(plus+minus)/2-f0
        coeff=[2*quad@quad,3*lin@quad,lin@lin+2*f0@quad,f0@lin]
        if not np.any(coeff):return 0.
        roots=np.roots(np.trim_zeros(coeff,'f'));opts=[-4.,0.,4.]+[float(q.real) for q in roots if abs(q.imag)<1e-8 and abs(q.real)<=4]
        return min(opts,key=lambda a:np.linalg.norm(f0+a*lin+a*a*quad))
    center_for_lambda=zero.copy();lambda_center=0.;lambda_gradient=zero.copy()
    def coordinate(z,md):
        return float(np.clip(lambda_center+np.dot(lambda_gradient,z-center_for_lambda),-4.,4.))
    amplabels=('affine','low','middle','high','negative_width','positive_width')
    axis_scale=np.array([1.,abs(float(exact['true_signed_axis'][0]))/budget])
    def amplitudes(z,lam):
        # The fitted coefficient can vanish even when the actual nonlinear correction is nonzero.
        # Give this measured secant probe positive thickness away from the source. This is a
        # finite predictor family, not a bound on the unknown true nonlinear correction.
        width=min(.10,.08*float(z@z)/(10*.035**2))
        return (0.,.65*lam,1.35*lam,2.15*lam,lam-width,lam+width)
    def axis_values(ratio):
        return ratio[[0,128]]/axis_scale
    rimE=W*ep[-1,m:]
    # The highest angular slope has a disproportionate independent-rim effect in the measured R197 returns.
    # Include both the complete measured boundary correction and a high-harmonic-only correction.
    h64=np.zeros(m+1);h64[-1]=rimE[-1];h60=np.zeros(m+1);h60[-3:]=rimE[-3:]
    def gram_models(z,amp,subset='full'):
        change=z*scale;hf=hg+np.r_[0.,change[13:]]
        a,s=rs;ps=[side['p']+side['dp']@change for side in rs];ps[0]=ps[0]+amp*{'full':rimE,'64':h64,'60-64':h60}[subset]
        low=[a['low'],s['low']+s['lowJ']@change]
        _,ea,_,ea_err=gram.projected_second(hf,ps[0],low[0]);_,es,c,es_err=gram.projected_second(hf,ps[1],low[1])
        return (es-ea)/c/budget,ps[0][-1],max(ea_err,es_err)
    def evaluator(hotids):
        atS,a,b=interp(x,y,v,hotids);_,ay,av=interp(x,dy,dv,hotids);_,ex,exv=interp(x,ep,ev,hotids)
        def fun(z):
            md=model(origin+z*scale);lam=coordinate(z,md);q=a+ay@z;qv=b+av@z
            ans=[]
            for c in amplitudes(z,lam):
                w=sample(md,atS,q+c*ex,qv+c*exv,m,264)
                ans.extend((np.c_[w['root_mean_square_high'],w['high8_radial_hessian']]/maxs).ravel())
            for ai,amp in enumerate(amplitudes(z,lam)):
                for only in ('full','64','60-64') if ai else ('full',):
                    ratio,_,_=gram_models(z,amp,subset=only)
                    # Every cosine symmetry permits this half-period subset, with the material peak retained.
                    reduced=ratio[:129]
                    ans.extend(reduced);ans.extend(-reduced);axis=axis_values(ratio);ans.extend(axis);ans.extend(-axis)
            return np.asarray(ans)
        return fun
    rgroups=[(nm,val,j*scale/np.max(abs(val)),val/np.max(abs(val))) for nm,val,j in rim.groups]
    def bounds(z,s,jac,trust):
        M=[];rhs=[]
        def add(A,b,last=0.):
            A=np.atleast_2d(A);M.append(np.c_[A,np.full(len(A),last)]);rhs.append(np.atleast_1d(b))
        # Common relative minimax bound on two physical leakage measures and 4,098 seam values.
        add(jac,-s,-1.)
        for nm,val,A,bb in rgroups:
            q=bb+A@z;add(A,-q,-1.);add(-A,q,-1.)
        sq=scale*z;side=rim.shoulder;B=budget*.997
        for sign in (-1,1):
            add((sign*rim.jac/B-side['dc'])*scale,side['c']+side['dc']@sq-sign*(rim.error+rim.jac@sq)/B)
        add(-g*scale*1e5,(rec['actual_G']+g@sq-args.floor-args.cone_margin)*1e5)
        for _,_,w,A in cq:
            w=np.asarray(w,float); A=np.asarray(A,float);T=np.zeros((len(w),45));T[:,:13]=-A*scale[:13]/w[:,None]
            add(T,.795+A@(origin[:13]+sq[:13])/w)
        return linprog(np.r_[zero,1.],A_ub=np.vstack(M),b_ub=np.concatenate(rhs),
                       bounds=[(max(-trust,-args.trust-q),min(trust,args.trust-q)) for q in z]+[(0.,2.)],
                       method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
    print('BASE',rec['field'],maxs.tolist(),initial_shape,'budget',budget,'rootF',float(np.max(abs(baseF))),flush=True)
    z=zero.copy();best=1.;trust=args.trust;hist=[]
    target0=dict(base_field_sha256=REF,base_metric=BASE,fixed_peak_hex=float(sh['peak']).hex(),fixed_turn_caps_hex=[float(q).hex() for q in sh['turn_caps']],current_field=rec['field'],current_metric=rec['metric'],source_shoulder=rec['actual_shoulder'],source_tangent=rec['shoulder_jacobian'],source_tail=rec['actual_outer'],source_macro_columns=rec['guard_and_column_packet'])
    if args.initial:
        prior_tries=read(args.initial);assert prior_tries['source']==sha(rp)
        alternatives=[r for r in prior_tries['history'] if r['fraction'] in (.25,.5) and .01 < abs(r['lambda_'])<3.5]
        st=min(alternatives,key=lambda a:abs(a['lambda_']-.8)) if alternatives else None
        if st is not None:z=np.array(st['controls']);print('MODEL_CENTER',st['iteration'],st['fraction'],st['lambda_'],flush=True)
    for it in range(args.loops):
        center_for_lambda=z.copy();lambda_center=global_amplitude(z)
        lam_eps=1e-5
        for j in range(45):
            e=zero.copy();e[j]=lam_eps
            lambda_gradient[j]=(global_amplitude(z+e)-global_amplitude(z-e))/(2*lam_eps)
        print('FULL_PROJECTED_RESPONSE',it,lambda_center,float(np.max(abs(lambda_gradient))),flush=True)
        fn=evaluator(sorted(use));s=fn(z);cols=[];eps=2e-6
        for j in range(45):
            e=zero.copy();e[j]=eps;cols.append((fn(z+e)-fn(z-e))/(2*eps))
        lp=bounds(z,s,np.stack(cols,axis=1),trust)
        if not lp.success:print('LP',lp.message,flush=True);break
        update=lp.x[:-1];print('ITER',it,'pred',lp.x[-1],flush=True);accepted=False;explore=[]
        for fraction in (1.,.5,.25,.125):
            zz=z+fraction*update;dest=origin+zz*scale;step=dest-origin;zz=step/scale
            yr=y+dy@zz;vr=v+dv@zz;md=model(dest);aff=np.c_[yr,vr];af,D=assemble(md,x,aff,1.)
            lam,st,cor,ss=correct_full(md,x,aff,E);ys,vs=np.split(st,2,axis=1)
            spec1=spectrum(md,x,yr,vr,264);spec2=spectrum(md,x,ys,vs,264);use|=hot(spec1,n)|hot(spec2,n)
            ss1=spec1.max(axis=0)/maxs;ss2=spec2.max(axis=0)/maxs
            slope={nm:float(np.max(abs(bb+A@zz))) for nm,val,A,bb in rgroups};ri=rim.probe(step);G=rec['actual_G']+g@step
            all_spec=[ss1,ss2];all_rim=[];all_axes=[];endp=[]
            for ai,amp in enumerate(amplitudes(zz,lam)):
                if ai:
                    zs=aff+amp*E;meas=spectrum(md,x,*np.split(zs,2,axis=1),264);all_spec.append(meas.max(axis=0)/maxs);use|=hot(meas,n)
                for only in ('full','64','60-64') if ai else ('full',):
                    ge,pm,ee=gram_models(zz,amp,subset=only);all_rim.append(np.max(abs(ge)));axis=axis_values(ge);all_axes.append(abs(axis));endp.append([amplabels[ai],amp,only,pm,float(ee),float(np.max(abs(ge))),axis.tolist()])
            metric=max(np.max(all_spec),max(all_rim),np.max(all_axes),*slope.values());print('FULL',it,fraction,'ratios',ss1,ss2,slope,'lam',lam,'F',float(np.max(abs(af))),cor,flush=True)
            row=dict(iteration=it,fraction=fraction,affine_spectra=ss1.tolist(),corrected_spectra=ss2.tolist(),slope=slope,
                     source_independent_upper=budget,independent=ri,G=float(G),amplitude_spectra_max=np.max(all_spec,axis=0).tolist(),gram_whole_angle_sampled_ratio=max(all_rim),terminal64=endp,axis_worst_relative=np.max(all_axes,axis=0).tolist(),full_original_affine=float(np.max(abs(af))),corrected_residual=cor,lambda_=lam,quadratic_residual_l2=ss)
            hist.append(row);row['controls']=zz.tolist();row['maximum_model_ratio']=float(metric)
            if max(slope.values())<.99 and ri['linear_trace_independent']<budget:
                explore.append((metric+(1.0 if abs(lam)>3.99 else 0.),zz.copy(),fraction))
            write(out/'trials.json',dict(center=rec['field'],rows=hist))
            print('MODEL',it,fraction,round(metric,6),round(row['gram_whole_angle_sampled_ratio'],6),flush=True)
            if metric>=best-1e-5 or ri['linear_trace_independent']>=budget or G<args.floor:continue
            shape0=actual_shape(model(dest,528),x,yr,vr);shape1=actual_shape(model(dest,528),x,ys,vs)
            if min(shape0['minD'],shape1['minD'])<=0 or max(shape0['maxK'],shape1['maxK'])>3.335 or min(shape0['minS'],shape1['minS'])<.02:continue
            truehigh=spectrum(md,x,ys,vs,1024).max(axis=0);basehigh=spectrum(md0,x,y,v,1024).max(axis=0)
            if np.max(truehigh/basehigh)>=best-1e-5:continue
            fullcheck=[]
            for label,amp in zip(amplabels,amplitudes(zz,lam)):
                st1=aff+amp*E;sh1=actual_shape(model(dest,528),x,*np.split(st1,2,axis=1))
                hsp=spectrum(md,x,*np.split(st1,2,axis=1),1024).max(axis=0)/basehigh
                fullcheck.append(dict(label=label,amplitude=amp,shape=sh1,spectrum_1024=hsp.tolist()))
            if any(v['shape']['minD']<=0 or v['shape']['maxK']>=3.335 or max(v['spectrum_1024'])>=1 for v in fullcheck):continue
            row['uniform_model_checks']=fullcheck
            row.update(corrected_high1024=(truehigh/basehigh).tolist(),affine_shape=shape0,corrected_shape=shape1,normalized_control=float(np.max(abs(zz))))
            z=zz;best=metric;accepted=True
            target=dict(target0,coefficients_hex=[float(q).hex() for q in dest[:13]],target_height_hex=[float(q).hex() for q in dest[13:]])
            f=out/f'target-{it:02d}.json';write(f,target)
            write(out/f'design-{it:02d}.json',dict(actual_center=rec['field'],source_45=sha(rp),source_columns=sha(packet),source_all_nodes=sha(tp),source_deep=rec['native_root'],source_cut=rec['true_cut'],measured_physical=rec['actual_shoulder_physical'],gram_source=sha(Path(__import__('rim_gram_response').__file__)),center_ratio=sha(args.ratio),center_selection=sha(receipt),exact_peak=sha(args.harmonics),center_quad=sha(p0/'quad/result.json'),previous=sha(args.previous),actual_G=rec['actual_G'],center_shape=initial_shape,base_spectrum=maxs.tolist(),target_sha256=sha(f),chosen=row,history=hist,
                  scope='Signed linear full-circle seam, finite-angle projected nonlinear independent rim including both original material axes normalized by their own measured magnitudes, finite-amplitude width, and isolated leading one/three slope-harmonic probes, and sampled original spectra over listed amplitudes. These are design models. A new actual ring, shoulder and native reentry are needed.'))
            break
        if not accepted:
            # The defect correction is second order at the origin. Re-linearize the design model away
            # from the origin without reporting that infeasible center as a physical result or target.
            if explore:
                _,z,f=min(explore,key=lambda v:v[0]+max(.012-float(np.max(abs(v[1]))),0.))
                print('OFF_ORIGIN_LINEARIZATION',it,f,float(np.max(abs(z))),flush=True)
                trust=max(.004,trust*.7)
            else:trust*=.5
        if trust<.002:break
    write(out/'attempts.json',dict(source=sha(rp),history=hist,best=best))

if __name__=='__main__':main()

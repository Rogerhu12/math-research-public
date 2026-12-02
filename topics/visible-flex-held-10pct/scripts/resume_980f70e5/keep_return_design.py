"""Seek simultaneous descent at the actual fixed-g keep center. Replay a measured state correction in physical rows."""
from pathlib import Path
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
    for k in ('paid','previous','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--trust',type=float,default=.055);p.add_argument('--floor',type=float,default=.2990)
    args=p.parse_args();p0=args.paid;out=args.out;out.mkdir(exist_ok=True,parents=True)
    fp=p0/'annulus/field-001.npz'; gp=p0/'annulus/geometry-001.json';tp=p0/'columns/all-node-tangents.npz';packet=p0/'columns/macro-columns.npz';rp=p0/'columns/receipt.json'
    rec=read(rp); assert sha(fp)==rec['field'] and sha(tp)==rec['nodal_tangent_file'] and sha(packet)==rec['guard_and_column_packet']
    assert sha(args.previous)=='a253c500ea999435c495987a3dfaebac133f944fa29f3475a798a2bca2e9233f'
    x,y,v,origin=unpack(fp);xp,yp,vp,prev=unpack(args.previous);assert np.array_equal(x,xp)
    n=len(x)-1;m=32;H=origin[13:];sh=read(p0/'shoulder/dirichlet-001/summary.json')
    assert sh['raw_sha256']==rec['actual_shoulder'] and sh['quintic_sha256']==rec['actual_shoulder_physical']
    cut=p0/'native/cut-quad/boundary.npz'
    assert sha(cut)==rec['true_cut']
    with np.load(cut) as z:U,P,J=z['U'],z['P'],z['J']
    with np.load(fp) as z:
        groups=[[[rational(t) for t in side] for side in pair] for pair in ((z['slope'],sh['physical_slope']),(z['second'],sh['physical_second']))]
        budget=split(list(map(rational,H)),rational(z['W'].item()),rational(z['R'].item()),*groups)['independent_second']['upper']
    with np.load(packet) as z:
        b=z['actual_shoulder_values']-z['value'];jj=z['actual_shoulder_jacobian']-z['Jphysical']
        newton=np.linalg.lstsq(jj[:m],-b[:m],rcond=1e-13)[0]
        scH=np.maximum.reduce((abs(newton),.35*abs(H),max(abs(H[0]),1e-8)*2e-7/np.arange(1,m+1)**2))
        wins=json.loads(z['windows'].item());scale=np.r_[[.22 if w[0]=='relative' else .015 for w in wins],scH]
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
    radius=np.arange(0,n,6);idx=list(radius)+[n*2+i for i in radius]+[4*n]
    at,by,bv=interp(x,y,v,idx);_,ty,tv=interp(x,dy,dv,idx);_,ey,ee=interp(x,ep,ev,idx)
    def coordinate(z,md):
        yy,vv=by+ty@z,bv+tv@z
        def f(k):return physical(md,at,yy+k*ey,vv+k*ee)[0].ravel()
        f0=f(0.);plus=f(1.);minus=f(-1.);lin=(plus-minus)/2;quad=(plus+minus)/2-f0
        coeff=[2*quad@quad,3*lin@quad,lin@lin+2*f0@quad,f0@lin]
        roots=np.roots(np.trim_zeros(coeff,'f'));opts=[0.]+[float(a.real) for a in roots if abs(a.imag)<1e-8 and abs(a.real)<=4]
        return min(opts,key=lambda a:np.linalg.norm(f0+a*lin+a*a*quad))
    def evaluator(hotids):
        atS,a,b=interp(x,y,v,hotids);_,ay,av=interp(x,dy,dv,hotids);_,ex,exv=interp(x,ep,ev,hotids)
        def fun(z):
            md=model(origin+z*scale);lam=coordinate(z,md);q=a+ay@z;qv=b+av@z
            ans=[]
            for c in (0.,lam):
                w=sample(md,atS,q+c*ex,qv+c*exv,m,264)
                ans.extend((np.c_[w['root_mean_square_high'],w['high8_radial_hessian']]/maxs).ravel())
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
        add(-g*scale*1e5,(rec['actual_G']+g@sq-args.floor-2e-8)*1e5)
        for _,_,w,A in cq:
            w=np.asarray(w,float); A=np.asarray(A,float);T=np.zeros((len(w),45));T[:,:13]=-A*scale[:13]/w[:,None]
            add(T,.795+A@(origin[:13]+sq[:13])/w)
        return linprog(np.r_[zero,1.],A_ub=np.vstack(M),b_ub=np.concatenate(rhs),
                       bounds=[(max(-trust,-args.trust-q),min(trust,args.trust-q)) for q in z]+[(0.,2.)],
                       method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
    print('BASE',rec['field'],maxs.tolist(),initial_shape,'budget',budget,'rootF',float(np.max(abs(baseF))),flush=True)
    z=zero.copy();best=1.;trust=args.trust;hist=[]
    target0=dict(base_field_sha256=REF,base_metric=BASE,fixed_peak_hex=float(sh['peak']).hex(),fixed_turn_caps_hex=[float(q).hex() for q in sh['turn_caps']],current_field=rec['field'],current_metric=rec['metric'],source_shoulder=rec['actual_shoulder'],source_tangent=rec['shoulder_jacobian'],source_tail=rec['actual_outer'],source_macro_columns=rec['guard_and_column_packet'])
    for it in range(7):
        fn=evaluator(sorted(use));s=fn(z);cols=[];eps=2e-6
        for j in range(45):
            e=zero.copy();e[j]=eps;cols.append((fn(z+e)-fn(z-e))/(2*eps))
        lp=bounds(z,s,np.stack(cols,axis=1),trust)
        if not lp.success:print('LP',lp.message,flush=True);break
        update=lp.x[:-1];print('ITER',it,'pred',lp.x[-1],flush=True);accepted=False
        for fraction in (1.,.5,.25,.125):
            zz=z+fraction*update;dest=origin+zz*scale;step=dest-origin;zz=step/scale
            yr=y+dy@zz;vr=v+dv@zz;md=model(dest);aff=np.c_[yr,vr];af,D=assemble(md,x,aff,1.)
            lam,st,cor,ss=correct_full(md,x,aff,E);ys,vs=np.split(st,2,axis=1)
            spec1=spectrum(md,x,yr,vr,264);spec2=spectrum(md,x,ys,vs,264);use|=hot(spec1,n)|hot(spec2,n)
            ss1=spec1.max(axis=0)/maxs;ss2=spec2.max(axis=0)/maxs
            slope={nm:float(np.max(abs(bb+A@zz))) for nm,val,A,bb in rgroups};ri=rim.probe(step);G=rec['actual_G']+g@step
            metric=max(*ss1,*ss2,*slope.values());print('FULL',it,fraction,'ratios',ss1,ss2,slope,'lam',lam,'F',float(np.max(abs(af))),cor,flush=True)
            row=dict(iteration=it,fraction=fraction,affine_spectra=ss1.tolist(),corrected_spectra=ss2.tolist(),slope=slope,
                     source_independent_upper=budget,independent=ri,G=float(G),full_original_affine=float(np.max(abs(af))),corrected_residual=cor,lambda_=lam,quadratic_residual_l2=ss)
            hist.append(row)
            if metric>=best-1e-5 or ri['linear_trace_independent']>=budget or G<args.floor:continue
            shape0=actual_shape(model(dest,528),x,yr,vr);shape1=actual_shape(model(dest,528),x,ys,vs)
            if min(shape0['minD'],shape1['minD'])<=0 or max(shape0['maxK'],shape1['maxK'])>3.335 or min(shape0['minS'],shape1['minS'])<.02:continue
            truehigh=spectrum(md,x,ys,vs,1024).max(axis=0);basehigh=spectrum(md0,x,y,v,1024).max(axis=0)
            if np.max(truehigh/basehigh)>=best-1e-5:continue
            row.update(corrected_high1024=(truehigh/basehigh).tolist(),affine_shape=shape0,corrected_shape=shape1,normalized_control=float(np.max(abs(zz))))
            z=zz;best=metric;accepted=True
            target=dict(target0,coefficients_hex=[float(q).hex() for q in dest[:13]],target_height_hex=[float(q).hex() for q in dest[13:]])
            f=out/f'target-{it:02d}.json';write(f,target)
            write(out/f'design-{it:02d}.json',dict(actual_center=rec['field'],source_45=sha(rp),source_columns=sha(packet),source_all_nodes=sha(tp),source_deep=rec['native_root'],source_cut=rec['true_cut'],measured_physical=rec['actual_shoulder_physical'],previous=sha(args.previous),actual_G=rec['actual_G'],center_shape=initial_shape,base_spectrum=maxs.tolist(),target_sha256=sha(f),chosen=row,history=hist,
                  scope='Linear physical seam and independent budget, and directly reassembled original affine plus historical correction spectra; new nonlinear root and target shoulder remain required.'))
            break
        if not accepted:trust*=.5
        if trust<.002:break
    write(out/'attempts.json',dict(source=sha(rp),history=hist,best=best))

if __name__=='__main__':main()

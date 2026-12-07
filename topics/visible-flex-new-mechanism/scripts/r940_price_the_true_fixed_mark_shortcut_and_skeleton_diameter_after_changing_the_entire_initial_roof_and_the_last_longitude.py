"""Compare new entire roofs on the same actual 72-foot path; true starting and ending latitude both priced."""
import json,sys,time
from pathlib import Path
import numpy as np
from scipy.spatial.distance import cdist
import r940_evaluate_the_relative_signed_distance_smoothing_of_the_complete_initial_rolling_sphere_in_orthonormal_physical_tangent_charts as geom
R=3.991;r=geom.r
def dot(a,b):return np.sum(a*b,axis=-1)
def norm(x):return np.linalg.norm(x,axis=-1)
def asvec(x,z):return np.column_stack((x,np.zeros_like(x),z))
def cw_roof(q,amp,c):
    z=q[:,2]-c
    if np.max(np.abs(z-amp))>R:return None
    lo=np.full(len(z),-1.);hi=np.ones(len(z))
    for _ in range(47):
        u=(lo+hi)/2
        eq=R*u+amp*(-8*u**4+12*u**2-3)
        left=eq<z;lo=np.where(left,u,lo);hi=np.where(left,hi,u)
    u=(hi+lo)/2;sn=np.sqrt(1-u*u);radius=sn*(R-8*amp*u**3)
    gap=radius**2-q[:,0]**2
    if np.min(gap)<=0:return None
    b=np.sqrt(gap);n=np.column_stack((sn*q[:,0]/radius,sn*b/radius,u))
    return b,n,np.full(len(q),1/(R+8*abs(amp)))
def ell_roof(q,axes,c):
    ax,ay,az=axes
    gap=1-(q[:,0]/ax)**2-((q[:,2]-c)/az)**2
    if gap.min()<=0:return None
    b=ay*np.sqrt(gap);nn=np.column_stack((q[:,0]/ax**2,b/ay**2,(q[:,2]-c)/az**2));kk=np.linalg.norm(nn,axis=1)
    return b,nn/kk[:,None],1/(max(axes)**2*kk)
def metricdata(B,inp):
    part=inp['0-2_part'];l=inp['0-2_p1'];s=inp['0-2_p2'];X=inp['0-2_xyz'];roof=part=='roof'
    F=B.frame(np.where(roof,0,l));Q=F[4].copy()
    Q[roof]=asvec(l[roof],s[roof]);m=len(l)
    assert m==72 and set(part)<=set(['mark','wall','fan','roof'])
    C,T,U,k=F[:4]
    def transfer(b,n,d):
        b=b+d;out=X.copy()
        select=part=='wall';out[select]=C[select]+(s[select]/F[5][select]*b[select])[:,None]*geom.ey
        select=part=='fan'
        normal0=-U[select];bb=n[select];co=dot(normal0,bb);ang=np.arccos(np.clip(co,-1,1));theta=s[select]*ang/F[13][select]
        side=geom.normalize(bb-co[:,None]*normal0)
        normal=np.cos(theta)[:,None]*normal0+np.sin(theta)[:,None]*side
        out[select]=Q[select]+b[select,None]*geom.ey+r*normal
        out[roof]=Q[roof]+b[roof,None]*geom.ey+r*n[roof]
        dd=norm(np.diff(out,axis=0))
        if dd.max()>=2*.99:return None
        # The true threshold uses the lower bound on the new diameter. A conservative
        # smaller radius .99 is valid only after checking D>=9.90.
        return float(np.sum(1.98*np.arcsin(dd/1.98))),float(dd.max()),out
    return Q,transfer
def main(src,out):
    t=time.perf_counter();M=geom.Initial(192)
    f=next(src.glob('actual-crown-four-mark-paths-652.npz'))
    with np.load(f,allow_pickle=False) as inp:
        Q0,transfer=metricdata(M,inp);reference=inp['0-2_xyz'];part=inp['0-2_part'].copy()
    l,marks,_=M.marks();lm=np.linspace(.02,.55,267)
    terminal=[]
    for u in lm:
        p=geom.g.Body(u).eval(l,0*l)[0];x=marks-marks.mean(axis=0);y=p-p.mean(axis=0)
        U,_,V=np.linalg.svd(y.T@x);res=norm(y@U@V-x);terminal.append([float(u),float(norm(p[0]-p[2])),float(np.sqrt(np.mean(res**2)))])
    terminal=np.array(terminal);admissible=terminal[:,2]>.3*(2*(R+r)+4.e-18)
    j=np.flatnonzero(admissible)[-1];last=terminal[j]
    print('NEW_TERMINAL_WINDOW',last,terminal[[0,-1]],flush=True)
    # Physical inward edge, interior true roof samples and points on the tested route.
    lq=np.unique(np.r_[np.linspace(0,M.cycle,172,endpoint=False),l,geom.pieces.breaks(M.body,25)])
    F=M.frame(lq);q=F[4];n0=-F[2];edge_len=len(q)
    qx,qz,qw=M.roof_chart(7,2);inside=asvec(qx,qz)
    # Keep an independent geometry cloud for D. The maximal allowed vertical shift from
    # these finite point pairs is a necessary upper limit, never a complete D certificate.
    qset=np.vstack((q,inside,Q0));path_start=len(q)+len(inside)
    dd=cdist(qset[:,[0,2]],qset[:,[0,2]],metric='sqeuclidean')
    allowable=8*r
    if dd.max()>=allowable**2:raise ArithmeticError('horizontal skeleton width')
    budget=np.sqrt(allowable**2-dd)
    direct=ell_roof(Q0,(R,R,R),3.1212);base=transfer(direct[0],direct[1],0.)
    rep=dict(baseline_transfer_error=float(np.max(abs(base[2]-reference))),baseline_path=base[0])
    if rep['baseline_transfer_error']>2.e-9:raise ArithmeticError(('path transfer',rep))
    candidates=[];clouds={};seeds={};counts={}
    def one(kind,pars,roof,d):
        if roof is None:return
        b,n,k=roof
        dcap=float(.5*np.min(budget-(b[:,None]+b[None,:])))
        if d is None:d=dcap-.0005
        if abs(d)>2.5 or d+b[:edge_len].min()<.47:return
        q1=b+d;delta=q1[:,None]+q1[None,:];dlower=float(np.sqrt((dd+delta*delta).max())+2*r)
        gate=float(np.min(dot(n[:edge_len],n0)+(1+r)*k[:edge_len]))
        cr=transfer(b[path_start:],n[path_start:],d)
        counts[kind]=counts.get(kind,0)+1
        if cr is None:return
        Dupper=2*(R+r) if kind=='constant-width' else None
        # Reprice using the actual lower diameter bound to support the BLW radius.
        chord=norm(np.diff(cr[2],axis=0));true_r=max(.01,(dlower-1.e-6)/10)
        path=float(np.sum(2*true_r*np.arcsin(np.minimum(.9999999999,chord/(2*true_r)))))
        eligible=terminal[:,2]>.3*(Dupper if Dupper else dlower)
        if not eligible.any():return
        terminal_row=terminal[np.flatnonzero(eligible)[-1]]
        z=dict(family=kind,params=list(pars),shift=d,coarse_D_lower=dlower,D_upper=Dupper,
          sampled_max_shift_by_diameter=dcap,opening=float(q1[:edge_len].min()),sampled_strong_support=gate,
          last_retained_macro=terminal_row.tolist(),path_length=path,margin_vs_original_end=path-terminal[0,1],
          margin_vs_shortest_admissible_chord=path-terminal_row[1],max_segment=float(chord.max()))
        candidates.append(z)
        if gate>0 and (kind not in seeds or z['margin_vs_shortest_admissible_chord']>seeds[kind]['margin_vs_shortest_admissible_chord']):
            seeds[kind]=z;clouds[kind]=cr[2].copy()
    for amp in np.linspace(-.12,.46,30):
        for cz in np.linspace(2.78,3.58,33):
            # cz is the center of the two pole heights. The support center is c=cz-amp.
            one('constant-width',(amp,cz),cw_roof(qset,amp,cz-amp),0.)
    for ax in [3.74,3.85,3.99,4.15,4.35,4.65,5.05,5.6,6.4]:
        for az in [3.7,3.84,3.99,4.15,4.4,4.8,5.6]:
            for cz in np.linspace(2.72,3.62,10):
                for ay in [2.,2.5,3.,3.5,3.99,4.4]:
                    one('ellipsoid',(ax,ay,az,cz),ell_roof(qset,(ax,ay,az),cz),None)
    for s in [.25,.4,.55,.7,.85,1.]:
        one('pole-preserving',(s,),ell_roof(qset,(R,s*R,R),3.1212),(1-s)*R)
    for k,z in seeds.items():
        np.savez_compressed(out/f'{k}-transferred-real-72-foot-path.npz',xyz=clouds[k],q_skeleton=qset,terminal_table=terminal)
    best={k:sorted((v for v in candidates if v['family']==k),key=lambda a:a['margin_vs_shortest_admissible_chord'],reverse=True)[:5] for k in counts}
    rec=dict(old=rep,terminal=last.tolist(),counts=counts,best_with_positive_sampled_strong_support=seeds,best_by_necessary_price=best,seconds=time.perf_counter()-t,
       scope='Finite necessary geometry screen. A positive transferred path margin gives no lower bound on intrinsic distance. Only the constant-width bodies have the stated automatic initial D upper bound.')
    (out/'summary.json').write_text(json.dumps(rec,indent=2)+'\n');(out/'all-test-records.json').write_text(json.dumps(candidates)+'\n')
    print('CROWN_NEW_FAMILIES',json.dumps(rec),flush=True)
if __name__=='__main__':main(Path(sys.argv[2]),Path(sys.argv[3]))

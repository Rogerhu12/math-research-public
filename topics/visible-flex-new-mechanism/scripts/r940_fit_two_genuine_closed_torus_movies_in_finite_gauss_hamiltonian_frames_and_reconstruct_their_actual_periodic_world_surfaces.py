"""Use real Gauss sheets of a complete thick torus to drive a different fixed-metric extension."""
import json, pathlib, time
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.spatial import ConvexHull,cKDTree
from scipy.spatial.distance import pdist
import r940_lift_finite_hamiltonian_rotations_of_an_actual_torus_gauss_map_and_price_their_curl_spin_and_closed_world_periods as lift

POLS=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
MARKS=np.array([[36/96,8/32],[84/96,8/32]])


def direct_coefs(orb,C,x):
    output=[]
    for j in range(0,len(x),90):
        v=x[j:j+90]
        u=np.exp(1j*v[:,0,None]*orb.freq[:,0,0]);w=np.exp(1j*v[:,1,None]*orb.freq[0,:,1])
        output.append(np.einsum('pa,pb,abd->pd',u,w,C,optimize=True).real)
    return np.concatenate(output)


def dense(orb,C,size,shift):
    na,mb=size;new=np.zeros((na,mb,3),complex);ia=np.rint(orb.freq[:,0,0]/(2*np.pi)).astype(int)
    ib=np.rint(orb.freq[0,:,1]/(2*np.pi)).astype(int)
    wave=np.exp(1j*(orb.freq[:,:,0]*shift[0]+orb.freq[:,:,1]*shift[1]))
    out=[]
    for a,b in POLS:
        new[ia[:,None],ib[None,:]]=C*wave[...,None]*((1j*orb.freq[:,:,0])**a*(1j*orb.freq[:,:,1])**b)[...,None]
        out.append(np.fft.ifftn(new,axes=(0,1),norm='forward').real.reshape(-1,3))
    return np.stack(out,axis=1)


def tar(W0,W1):
    d0=W0[0,0]-W0[1,0];d=W1[0,0]-W1[1,0]
    return d-d0


def apply(orb,modes,masks,history,h):
    S=orb.ini
    for k,sp in history:
        c=float(sp(h))
        if abs(c)>1e-15:S=orb.kick(S,modes[k],masks[k],c)
    return S


def fourier_movie(orb,source,real,goals,mark0,contacts,tvals,allow_sheets):
    modes=lift.library(orb,goals[-1])
    if not allow_sheets:modes=[md for md in modes if md.center is None]
    masks=[v.spatial_mask(orb.x) for v in modes]
    states=[orb.ini for _ in tvals];history=[];which=[];reports=[];fd=[]
    # Shape and the actual difference of two material positions select a
    # nontrivial phase. Curl and periods are independent residuals of the
    # fixed initial metric on the whole spatial torus.
    wt=(1.,.75,.60,.55)
    def scores(st):
        rs=[orb.residual(S,g,c,wt) for S,g,c in zip(st,goals,contacts)]
        return np.array([float(r@r) for r in rs]),rs
    baseline,_=scores(states)
    for iter in range(24):
        val,r=scores(states)
        pred=[];amps=[]
        for k,md in enumerate(modes):
            ups=[];gain=0.
            for j in range(1,len(states)):
                da,dc,dsp=orb.linear(states[j],md,masks[k])
                dr=orb.row(da,dc,dsp,orb.mark(da),wt)
                a=float(np.clip(-(dr@r[j])/(dr@dr+1e-8),-.65,.65))
                gain+=max(0.,-2*a*(dr@r[j])-a*a*(dr@dr))
                ups.append(a)
                if allow_sheets and iter==0 and j==len(states)-1 and k in [0,len(modes)-1]:
                    test=[]
                    for h in [5e-5,1e-5]:
                        rr=[orb.residual(orb.kick(states[j],md,masks[k],sg*h),goals[j],contacts[j],wt)
                               for sg in [-1,1]]
                        test.append([h,float(np.max(abs((rr[1]-rr[0])/(2*h)-dr)))])
                    fd.append([k,test])
            pred.append(gain);amps.append(np.r_[0.,ups])
        found=[]
        for k in np.argsort(pred)[-6:][::-1]:
            for step in (1.,.70,.5,.25,.125,.0625,.03125):
                a=step*amps[k]
                test=[orb.kick(v,modes[k],masks[k],b) for v,b in zip(states,a)]
                vnew,_=scores(test)
                if vnew.sum()<val.sum()-1e-9:
                    found.append((vnew.sum(),int(k),a,test,vnew));break
        if not found:break
        _,k,a,states,vnew=min(found,key=lambda row:row[0])
        which.append(k);history.append((k,CubicSpline(tvals,a,bc_type='natural')))
        reports.append(dict(k=k,kind=('single-valued Gauss potential' if modes[k].center is None else 'material sheet'),
            cost_before=float(val.mean()),cost_after=float(vnew.mean()),amplitudes=a.tolist()))
    final,_=scores(states)
    # The cosine-periodic potential is normalized by zero mean. Compare a
    # direct two-mark evaluation with the precomputed real-linear functional.
    potential_error=max(float(np.max(abs((direct_coefs(orb,orb.potential(S[0]),MARKS)[0]
        -direct_coefs(orb,orb.potential(S[0]),MARKS)[1])-orb.mark(S[0]-orb.T)))) for S in states)
    if potential_error>2e-7:raise ArithmeticError('periodic potential/mark functional')
    devG=[];defect=[];micro=[]
    nx,ny=109,55;shift=np.array([.227/nx,.317/ny]);xx=(lift.grid(nx,ny)+shift)%1
    ref=lift.rational_six(source,xx);zn,dn,L,Z,ks=lift.geom(ref)
    tt=np.linspace(0,1,49);labels=[];Ds=[];focals=[];microp=[]
    spectra=[];mks=[];calibration=[];ball_checks=[];rho_work=.9482
    for i,h in enumerate(tt):
        S=apply(orb,modes,masks,history,h)
        A,n,dn,C,alpha=S
        Gram=orb.Z@A
        devG.append(float(np.max(abs(Gram@Gram.swapaxes(1,2)-np.eye(2)))))
        defect.append([float(np.sqrt(np.mean(np.sum(C**2,axis=1)/orb.rho**2))),
            float(np.linalg.norm(A.mean(0))),float(np.sqrt(np.mean(np.sum(alpha**2,axis=1))))])
        c=orb.potential(A);labels.append(c)
        F=ref+dense(orb,c,(nx,ny),shift)
        T=Z@F[:,1:3];vals=np.linalg.eigvalsh(T@T.swapaxes(1,2))
        spectra.append([float(np.max(abs(vals-1))),float(np.max(abs(np.log(vals))))])
        F0=mark0[:,0]
        mark=F0+direct_coefs(orb,c,MARKS)
        mks.append(float(np.linalg.norm(mark[0]-mark[1])))
        normals,_,_,_,k=lift.geom(F)
        pos=F[:,0];plus=pos+rho_work*normals;minus=pos-rho_work*normals
        tree=cKDTree(pos)
        ball_checks.append([float(np.min(tree.query(plus,k=1)[0])-rho_work),
            float(np.min(tree.query(minus,k=1)[0])-rho_work),
            float(np.min(cKDTree(plus).query(minus,k=1)[0])-2*rho_work)])
        focals.append(float(1/np.max(abs(k))))
        if i in (0,len(tt)-1):
            v=F[:,0];Ds.append(float(np.max(pdist(v[ConvexHull(v).vertices]))))
        # The true target deformations were used solely as a guide in this run.
        if i in (0,12,24,36,48):
            dx=np.max(np.linalg.norm(dense(orb,c,(nx,ny),shift)[:,0],axis=1))
            calibration.append([float(h),float(dx)])
    report=dict(allowed_material_sheets=allow_sheets,mode_count=len(modes),applied_kicks=len(history),
        sheet_kicks=sum(modes[k].center is not None for k in which),all_shared_time_knots=tvals.tolist(),
        initial_merit=float(baseline.mean()),final_merit=float(final.mean()),
        maximum_pointwise_frame_gram_departure=max(devG),largest_curl_period_tangent_spin=np.max(defect,axis=0).tolist(),
        final_curl_period_tangent_spin=defect[-1],periodic_world_relative_error=float(np.max(np.array(spectra)[:,0])),
        periodic_world_log_error=float(np.max(np.array(spectra)[:,1])),minimum_focal=min(focals),diameters=Ds,all49_normal_ball_surplus=np.min(ball_checks,axis=0).tolist(),tested_radius=rho_work,
        marked_half_change=float(abs(mks[0]-mks[-1])/2),terminal_image_sample_diameter_half_change=float(abs(Ds[1]-Ds[0])/2),
        maximum_initial_position_error=calibration[0][1],mark_poisson_error=potential_error,first_variation_fd=fd,
        maximum_displacements_at_five_times=calibration)
    return report,dict(steps=reports,modes=[m.record() for m in modes]),np.array(labels)


def main():
    start=time.monotonic();file=next(pathlib.Path('.').rglob('rational-cropped-moving-torus-node-jets-and-all-unresolved-rank-cells.npz'))
    J=np.load(file)['J'];source=lift.body.control(J[0]);shape=(47,27);x=lift.grid(*shape)
    W=lift.rational_six(source,x);mark0=lift.rational_six(source,MARKS)
    orb=lift.Orbit(W,shape,x)
    phases=np.array([0,4,9,14,19,24,29,34,39,43,47]);t=phases/47
    goals=[];marks=[]
    for j in phases:
        P=lift.body.control(J[j]);w=lift.rational_six(P,x);goals.append(w[:,1:3])
        marks.append(tar(mark0,lift.rational_six(P,MARKS)))
    reports=[];outputs=[];fields=[]
    for allowed in (False,True):
        r,o,f=fourier_movie(orb,source,J,np.asarray(goals),mark0,marks,t,allowed)
        reports.append(r);outputs.append(o);fields.append(f)
        print('MOVIE',json.dumps(r,separators=(',',':')),flush=True)
    result=dict(reports=reports,seconds=time.monotonic()-start,
        parent='same exact rational cropped initial torus, fixed full H=G_initial')
    np.savez_compressed('two-complete-periodic-hamiltonian-normal-movies-and-their-forty-nine-fourier-world-fields.npz',
        world_coefficients=np.array(fields),basis_frequency=orb.freq,phases=np.linspace(0,1,49),input_knots=phases)
    with open('true-closed-world-hamiltonian-gauss-map-and-material-sheet-movies.json','w') as fp:
        json.dump(dict(summary=result,reproduction=outputs),fp)
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)


if __name__=='__main__':main()

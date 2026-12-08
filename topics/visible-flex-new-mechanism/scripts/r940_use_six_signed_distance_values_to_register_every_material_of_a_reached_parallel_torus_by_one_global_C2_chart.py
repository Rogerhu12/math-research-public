"""Evaluate the six signed-distance guide, including both spatial derivatives, on each physical slice."""
from fractions import Fraction
from math import isqrt
from pathlib import Path
import json
import numpy as np
from flint import ctx
import r940_correct_all_49_true_torus_material_slices_with_both_rolling_feet_first_and_real_affine_local_world_and_registration_fields as correction

real=correction.real
family=real.family
phase=real.phase
tr=real.tr
HSTEP=1/512


class CenteredGuide(family.FixedMaterialGuide):
    def __init__(self, raw, pins):
        self.raw=raw
        self.field=type('FootCount',(),{'samples':range(6)})()

    def translated_foot(self,x,delta,p):
        try:
            return self.raw.foot(x+delta,p)
        except ArithmeticError as first:
            for pieces in (2,4,8,16):
                seed=p
                try:
                    for k in range(1,pieces+1):
                        answer=self.raw.foot(x+(k/pieces)*delta,seed)
                        seed=answer[0]
                    return answer
                except ArithmeticError:
                    continue
            raise ArithmeticError('signed-distance continuation failed on the requested displacement') from first

    def guide(self,p):
        W=self.raw(p)
        T=W[:,1:3]
        tang1=T[:,[0,0,1]]
        tang2=T[:,[0,1,1]]
        V=np.zeros_like(W)
        for i in range(3):
            for sign in (-1,1):
                delta=sign*HSTEP*np.eye(3)[i]
                q,u,n,S=self.translated_foot(W[:,0],delta,p)
                Sd=-S@np.linalg.inv(np.eye(3)-u[:,None,None]*S)
                first=np.einsum('pi,pji->pj',n,T)
                second=np.einsum('pki,pij,pkj->pk',tang1,Sd,tang2,optimize=True)
                second+=np.einsum('pi,pji->pj',n,W[:,3:])
                V[:,:,i]+=sign*np.column_stack((u,first,second))/(2*HSTEP)
        return V,W,(np.ones(len(p),bool),np.zeros(len(p),bool))


def parent_four():
    files=list(Path('.').rglob('the-full-same-material-torus-after-lexicographic-physical-and-tensor-steps.npz'))
    if len(files)!=1:raise ValueError(('missing genuine fourth proposal',len(files)))
    v=np.load(files[0])
    return v if 'world_controls' in v else None


class Model:
    def __init__(self):
        self.first=real.Restore(guide_factory=CenteredGuide)
        self.fourth=parent_four()
        self.map=correction.Material(self.first.prior['macro_material'])
        self.target=correction.Target(self.first.prior,self.first.current)

    def at(self,t,z):
        d=self.fourth
        if d is None:
            return self.first.at(t,z)
        knots=real.time_weights(t,len(d['world_controls']))
        cc=sum(w*d['material_controls'][j] for j,w in knots)
        zz=z.copy()
        for _ in range(20):
            mapped,J=self.map.apply(zz,cc);diff=family.wrap(mapped-z)
            if np.max(abs(diff))<9e-14:break
            zz-=np.linalg.solve(tr(J),diff[:,:,None])[:,:,0]
        else:raise ArithmeticError('fourth inverse did not close')
        base,tangent,rate=self.first.at(t,zz)
        raw=base[:,1:3]
        pull=tangent@tr(raw)@np.linalg.inv(raw@tr(raw))
        y=base.copy()
        for j,w in knots:
            sites=[d[f'field_{j}_{i}'] for i in range(4)]
            cols=correction.field(base,sites,d['pins'][j],d['affine_centers'][j])
            y+=w*(cols@d['world_controls'][j])
        return y,np.linalg.inv(J)@pull@y[:,1:3],rate

    def H(self,z):
        h=self.target.eval(z)
        if self.fourth is None:return h
        L=np.linalg.cholesky(h)
        y=real.fit.unpacked(real.fit.design(z,9,6)@self.fourth['target_controls'])
        return L@(np.eye(2)+y)@tr(L)



def unpack_hessian(v):
    return v[:,[0,1,1,2]].reshape(len(v),2,2,-1)


def compose_jets(J,H,K,S):
    return (J@K, np.einsum('pabi,pij->pabj',H,K,optimize=True)
        +np.einsum('pai,pbk,pikj->pabj',J,J,S,optimize=True))


def sine_jets(m,z,coef):
    phase_z=2*np.pi*z@m.wave.T+m.offset
    ss=np.sin(phase_z)
    free=-(2*np.pi)**2*np.einsum('pm,ma,mb->pabm',ss/m.wn,m.wave,m.wave,optimize=True)
    q=2*np.pi*(z@m.dir)+m.phase
    ddcard=-(2*np.pi)**2*np.einsum('p,a,b->pab',np.sin(q)/m.gap,m.dir,m.dir)
    raw=(free-ddcard[:,:,:,None]*(m.values[1]-m.values[0]))/m.B
    value,J=m.apply(z,coef)
    return value,J,np.einsum('pabm,mj->pabj',raw,coef,optimize=True)


def shear_two(z,t,pars):
    """The literal Hessian of both shears in the original complete material clock."""
    Q,f,g=pars
    U=z@Q.T
    J=np.broadcast_to(Q.T,(len(z),2,2)).copy().astype(float)
    H=np.zeros((len(z),2,2,2))
    for j,c in enumerate((f,g)):
        k=1-j;angle=2*np.pi*U[:,k];ca=np.cos(angle);sa=np.sin(angle)
        val=c[0]+c[1]*ca+c[2]*sa
        d=2*np.pi*(-c[1]*sa+c[2]*ca)
        dd=-(2*np.pi)**2*(c[1]*ca+c[2]*sa)
        Jk=J[:,:,k].copy()
        H[:,:,:,j]+=float(t)*(H[:,:,:,k]*d[:,None,None]+np.einsum('pi,pj,p->pij',Jk,Jk,dd))
        J[:,:,j]+=float(t)*d[:,None]*Jk
        U[:,j]+=float(t)*val
    out=np.linalg.inv(Q).T
    y=(U@out)%1.;jac=J@out;h=H@out
    old,oldjac=family.transport(z,t,*pars)
    if max(abs(family.wrap(y-old)).max(),abs(jac-oldjac).max())>1e-12:
        raise ArithmeticError('the exact second shear failed the independent first-jet oracle')
    return y,jac,h


def inverse_jets(jac,h):
    inv=np.linalg.inv(jac)
    return inv,-np.einsum('pib,pjc,pbck,pka->pija',inv,inv,h,inv,optimize=True)


def registered_six(model,t,z,W,T):
    from numpy.linalg import inv, solve
    f=model.first;v=z.copy()
    maps=[]
    maps.append((f.mat,sum(w*f.current['material_controls'][j] for j,w in real.time_weights(t,9))))
    four=model.fourth
    if four is not None:
        maps.append((model.map,sum(w*four['material_controls'][j] for j,w in real.time_weights(t,len(four['world_controls'])))))
    for m,c in reversed(maps):
        y=v.copy()
        for _ in range(18):
            w,J=m.apply(y,c);d=family.wrap(w-v)
            if np.max(abs(d))<1e-13:break
            y-=solve(tr(J),d[:,:,None])[:,:,0]
        else:raise ArithmeticError('material two-jet inverse')
        v=y
    c=family.ph.linear(f.m.co,t)
    org=family.ph.linear(f.m.origins,t)
    # The inherited material movie composes the original two shears at t,
    # their inverse at a*t, and a physically selected global phase translation.
    # Reconstruct the very same raw parameters used by Restore.at.
    at=float(t)*float(f.prior['shear_amplitude'])
    offset=float(t)*f.prior['translation']
    source=phase.undo(v-offset,at,f.pars)
    motion,jt,ht=shear_two(source,float(t),f.pars)
    earlier,ja,ha=shear_two(source,at,f.pars)
    pp,_,_=family.chart.invert(c,motion+org)
    B=real.fit.spline_all(pp,family.chart.NX,family.chart.NY)
    y=(pp+B[0]@c-org)%1
    J=np.stack([B[i]@c for i in (1,2)],axis=1)+np.eye(2)
    H=unpack_hessian(np.stack([B[i]@c for i in (3,4,5)],axis=1))
    motion_error=float(abs(family.wrap(y-motion)).max())
    it,ih=inverse_jets(jt,ht)
    J,H=compose_jets(J,H,it,ih)
    J,H=compose_jets(J,H,ja,ha)
    y=(earlier+offset)%1
    for m,coef in maps:
        y,K,S=sine_jets(m,y,coef);J,H=compose_jets(J,H,K,S)
    E=inv(J);hil=-np.einsum('pib,pjc,pbck,pka->pija',E,E,H,E,optimize=True)
    Hworld=unpack_hessian(W[:,3:])
    hnew=np.einsum('pia,pjb,pabd->pijd',E,E,Hworld,optimize=True)+np.einsum('pija,pad->pijd',hil,W[:,1:3],optimize=True)
    check=max(motion_error,float(abs(family.wrap(y-z)).max()),float((abs(E@W[:,1:3]-T)/(1+abs(T))).max()))
    if check>1e-7:raise ArithmeticError(('forward and inverse true material jets',check))
    return np.concatenate((W[:,:1],T,hnew[:,[0,0,1],[0,1,1]]),axis=1),check


def metric_correction(parent,z,co,normalized_cross=False):
    """Apply the real covariant-frame correction through two full material derivatives."""
    d=co.reshape(-1,3)
    corr=np.stack([B@d for B in real.fit.spline_all(z,*co.shape[:2])],axis=1)
    h0,h1,h2=parent[:,:,0,0],parent[:,:,0,1],parent[:,:,1,1]
    a=real.power(h0,.5);b=real.mul(h1,real.power(a,-1))
    c=real.power(h2-real.mul(b,b),.5);one=real.const(a,1.)
    mid=corr[:,:,1]/np.sqrt(2) if normalized_cross else corr[:,:,1]
    aa,ab,bb=real.congruence(a,b,c,one+corr[:,:,0],mid,one+corr[:,:,2])
    return np.stack((aa,ab,ab,bb),axis=-1).reshape(len(z),6,2,2)


def intrinsic_curvature(h):
    h0,h1,h2=h[:,:,0,0],h[:,:,0,1],h[:,:,1,1]
    inv=np.linalg.inv(h[:,0]);det=np.linalg.det(h[:,0])
    g11=np.column_stack((h0[:,1]/2,h1[:,1]-h0[:,2]/2))
    g12=np.column_stack((h0[:,2],h2[:,1]))/2
    g22=np.column_stack((h1[:,2]-h2[:,1]/2,h2[:,2]/2))
    bil=lambda a,b:np.einsum('pi,pij,pj->p',a,inv,b,optimize=True)
    return (h1[:,4]-(h0[:,5]+h2[:,3])/2+bil(g12,g12)-bil(g11,g22))/det,np.sqrt(det)


def complete_target_jet(model,z):
    f=model.first
    a,b,c=real.metricjet(z,f.prior,f.current['target_controls'])
    h=np.stack((a,b,b,c),axis=-1).reshape(len(z),6,2,2)
    if model.fourth is not None:
        h=metric_correction(h,z,model.fourth['target_controls'].reshape(9,6,3))
    compare=model.H(z)
    err=np.max(abs(h[:,0]-compare)/(1+abs(compare)))
    if err>1e-9:raise ArithmeticError(('whole comparison metric reconstruction',err))
    return h


def global_controls(data):
    exact=lambda x: Fraction(*float(x).as_integer_ratio())
    rup=lambda row: (Fraction(isqrt((s.numerator*2**96)//s.denominator)+1,2**48)
                     if (s:=sum(exact(x)**2 for x in row)) else Fraction(0))
    out={}
    three=data.first.current
    for key,obj in [('third',three),('fourth',data.fourth)]:
        if obj is None:continue
        co=obj['target_controls'].reshape(-1,3)
        positive=min(1+min(exact(g0),exact(g2))-abs(exact(g1)) for g0,g1,g2 in co)
        registration=max(sum(rup(row) for row in knot) for knot in obj['material_controls'])
        out[key+'_correction_spd_lower']=str(positive)
        out[key+'_coordinate_derivative_displacement_upper']=str(registration)
        if not positive>0 or not registration<1:raise ValueError(('loss of whole spatial map',key,out))
    d=data.fourth
    if d is not None:
        from r940_bound_every_continuous_ambient_world_map_after_the_signed_parallel_on_the_three_step_released_torus import stage
        a=stage(d,'field_',d['world_controls'][:,:-6],2)
        costs=[]
        for j,w in enumerate(d['world_controls'][:,-6:]):
            c=list(map(exact,w))
            row=max(abs(c[0])+abs(c[3])+abs(c[4]),abs(c[1])+abs(c[3])+abs(c[5]),abs(c[2])+abs(c[4])+abs(c[5]))
            costs.append(a[j][0]+row)
        out['fourth_all_space_derivative_upper']=str(max(costs))
        out['fourth_proved_global_diffeomorphism']=max(costs)<1
    return out


def main():
    ctx.prec=128;m=Model()
    certified_controls=global_controls(m)
    print('GLOBAL CONTROLS '+json.dumps(certified_controls),flush=True)
    z=np.vstack((m.first.prior['macro_material'],family.chart.grid(45,25,(.413,.379))))
    target_jet=complete_target_jet(m,z);H=target_jet[:,0];Ktarget,area_target=intrinsic_curvature(target_jet)
    L=np.linalg.inv(np.linalg.cholesky(H));outW=[];outT=[];regW=[];jet_checks=[];cur=[];prices=[];speeds=[]
    # Check the six true spatial target jets at one displaced marked phase in
    # the raw coordinate system. All geometric prices use the actual six jets.
    j0=Fraction(7,16);r=m.first.m.phase(j0);test=family.chart.grid(5,3,(.391,.616))
    G=CenteredGuide(r,None);w,_=G.evaluate(test);err=[];h=1e-5
    for a in (0,1):
        step=h*np.eye(2)[a]
        vp=G.evaluate(test+step)[0];vm=G.evaluate(test-step)[0]
        f=(vp[:,0]-vm[:,0])/(2*h)
        sec=(vp[:,1:3]-vm[:,1:3])/(2*h)
        err.extend([float(np.linalg.norm(f-w[:,1+a],axis=1).max()/(1+np.linalg.norm(w[:,1+a],axis=1).max())),
                    float(np.linalg.norm(sec-w[:,[3+a,4+a]],axis=2).max()/(1+np.linalg.norm(sec,axis=2).max()))])
    if max(err)>.015:raise ArithmeticError(('centered signed-distance derivative check',err))
    audit=np.vstack((m.first.prior['macro_material'],family.chart.grid(3,2,(.372,.431))))
    aw,at,_=m.at(j0,audit)
    aq,first_err=registered_six(m,j0,audit,aw,at)
    material_fd=[]
    for a in range(2):
        steps=[]
        for h0 in (1.0e-5,3.e-6):
            dz=h0*np.eye(2)[a]
            minus=m.at(j0,(audit-dz)%1)[1];plus=m.at(j0,(audit+dz)%1)[1]
            ref_jets=aq[:,[3+a,4+a]]
            steps.append(float(np.linalg.norm((plus-minus)/(2*h0)-ref_jets)/(1+np.linalg.norm(ref_jets))))
        material_fd.append(steps)
    if max(min(row) for row in material_fd)>.004:
        raise ArithmeticError(('full material Hessian from the two flows',material_fd,first_err))
    resume=list(Path('verified-prefix').rglob('genuine-global-centered-distance-torus-with-complete-material-tangent-fields.npz'))
    if len(resume)>1:raise ValueError('ambiguous registered prefix')
    if resume:
        with np.load(resume[0]) as keep:
            if str(keep['registration_schema'])!='whole-centered-h512-two-shears-v1' or not np.array_equal(keep['material'],z) or not np.array_equal(keep['common_target_two_jets'],target_jet):
                raise ValueError('registered prefix is for different materials or target')
            cuts=len(keep['phase'])
            if not np.array_equal(keep['phase'],np.arange(cuts)/48) or int(keep['stage'])!=3+int(m.fourth is not None):raise ValueError('unexpected prefix phase or world')
            outW.extend(keep['world_six']);outT.extend(keep['registered_tangent']);regW.extend(keep['registered_six'])
            cur.extend(keep['curvatures']);prices.extend(keep['phase_geometry']);speeds.extend(keep['phase_speeds']);jet_checks.extend(keep['phase_jet_errors'])
            print('Retained material phases',cuts,flush=True)
    for j in range(len(outW),49):
        w,tan,rate=m.at(Fraction(j,48),z)
        reg,chk=registered_six(m,Fraction(j,48),z,w,tan);regW.append(reg);jet_checks.append(chk)
        price=real.joint.sample_geometry(w);prices.append(price)
        outW.append(w);outT.append(tan);speeds.append(rate)
        cur.append(real.joint.data.geometry(w)[4])
        if j%6==0 or j==48:
            np.savez_compressed('atomic-centered-materials.tmp.npz',
                                phase=np.arange(j+1)/48,material=z,world_six=outW,registered_tangent=outT,
                                registered_six=regW,curvatures=cur,common_target=H,common_target_two_jets=target_jet,
                                registration_schema='whole-centered-h512-two-shears-v1',stage=3+int(m.fourth is not None),
                                phase_geometry=prices,phase_speeds=speeds,phase_jet_errors=jet_checks)
            Path('atomic-centered-materials.tmp.npz').replace('genuine-global-centered-distance-torus-with-complete-material-tangent-fields.npz')
            print('GLOBAL MATERIALS',j,rate,price,flush=True)
    tang=np.array(outT);G=phase.measure(tang)
    lv=np.log(np.linalg.eigvalsh(L[None]@G@tr(L)[None]))
    pair=0.;ij=None
    for j,g in enumerate(G):
        l=np.linalg.inv(np.linalg.cholesky(g))
        q=abs(np.log(np.linalg.eigvalsh(l[None]@G@tr(l)[None])))
        v=q.max()
        if v>pair:
            pair=float(v);ij=[j,*map(int,np.unravel_index(q.argmax(),q.shape))]
    pr=np.array(prices)
    summary=dict(accepted_world_stage=3+int(m.fourth is not None),global_parameter_h='1/512',world_material_count=len(z),
        log_peak=float(abs(lv).max()),rms=float(np.mean(lv**2)**.5),half_pair_log_lower=pair/2,active_pair=ij,
        min_focal=float(pr[:,0].min()),min_rolling=float(pr[:,1].min()),initial_sample_diameter=float(pr[0,2]),
        chord_pair=pr[[0,-1],3].tolist(),material_lower=float(abs(pr[-1,3]-pr[0,3])/2),min_level_speed=min(speeds),
        target_curvature_range=[float(Ktarget.min()),float(Ktarget.max())],target_area_mesh=float(area_target[2:].mean()),
        physical_derivative_check=err,complete_material_hessian_check=material_fd,material_forward_inverse_jet_error=max(jet_checks),strict_spatial_controls=certified_controls)
    Path('actual-complete-torus-in-a-globally-certified-finite-difference-material-chart.json').write_text(json.dumps(summary,indent=2))
    print('RESULT '+json.dumps(summary,separators=(',',':')),flush=True)


if __name__=='__main__':
    main()

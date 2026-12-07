"""Test the physical first variation on the complete stadium sphere at phase zero.

The waist may change in the plane and out of the plane. Its nine independent
directions keep all four marked positions. The separately prescribed natural
motion of the stadium and its material phase have coefficient one.
"""
import json
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.interpolate import BPoly
from scipy.optimize import lsq_linear
from scipy.sparse.linalg import splu
from scipy.signal import resample
import harmonic as h
from harmonic import surf,cap,dot
import belt
import beltadj as adj

D=.18
L=belt.PERIOD
W=.30
def norm(a):return np.linalg.norm(a,axis=-1)
def record(x):return float(np.max(np.abs(x)))

def clock(y):
    if y<=W:return y,1.,0.
    x=y-W;q=W**2;p=2*W
    for length,first,last in ((.04,1.,-1.),(.60,-1.,-1.),(.04,-1.,1.)):
        z=np.clip(x/length,0.,1.)
        I=first*z+(last-first)*(z**3-z**4/2)
        M=first*z*z/2+(last-first)*(z**4/4-z**5/10)
        value=q+p*length*z+2*length**2*M
        deriv=p+2*length*I
        if x<=length:
            j=np.sqrt(value);u=deriv/(2*j);cc=first+(last-first)*(3*z*z-2*z**3)
            return j,u,(cc-u*u)/j
        q,p=value,deriv;x-=length
    if x<=.24:return max(0.,W-x),-1.,0.
    z=np.clip((x-.24)/.12,0.,1.)
    return .06*(1-z)**3*(1+z),-(1-z)**2*(1+2*z),6*z*(1-z)/.12

def vel_initial(n,ds,initial,s,theta):
    # Apply the same arclength registration to the centered five-point stencil.
    # Only waist evaluation is repeated here, never a prior closed cap solve.
    def natural(eps):
        samples=[belt.prepare(k*eps,n)[2] for k in (-2,-1,1,2)]
        return (samples[0]-8*samples[1]+8*samples[2]-samples[3])/(12*eps)
    mid=natural(.0001);fine=natural(.00005)
    ndiff=record(fine-mid)
    # Differentiate s(theta)=integral rho dtheta at fixed arclength.
    # The centrally symmetric primitive fixes the otherwise free translation.
    rho=np.tan(initial[:,0])/D
    order=belt.ORDER;coef=22*belt.COEFF[1:]*((-1.)**belt.J-1)
    def sint(frequency):return np.sin(theta[:,None]*frequency)/frequency
    def cost(frequency):return 2*np.sin(theta[:,None]*frequency/2)**2/frequency
    dt=-np.sum(sint(order)*coef,axis=1)/rho
    E=initial[:,5:8];N=initial[:,11:14]
    co=np.cos(theta);si=np.sin(theta)
    dr=22*(si**64-co**64)-22*64*si*co**63*dt
    half_x=1+22*np.prod(np.arange(2,65,2)/np.arange(3,66,2));half_z=1+22/65
    natural0=np.zeros_like(initial)
    natural0[:,0]=natural0[:,1]=D*dr/(1+D*D*rho*rho)
    natural0[:,5:8]=dt[:,None]*N;natural0[:,11:14]=-dt[:,None]*E
    natural0[:,2]=(sint(order-1)+sint(order+1))@coef/2
    natural0[:,4]=half_z-half_x+(cost(1-order)+cost(1+order))@coef/2
    natural0[:,2:5]+=(rho*dt)[:,None]*E
    phase_error=record(natural0-fine)
    if max(ndiff,phase_error)>2.e-5:raise ArithmeticError(('waist phase derivative',ndiff,phase_error))
    natural_vel=natural0+.32/.95*ds(initial)
    out=[natural_vel];names=['natural-plus-registered-phase']
    controls=[];scales=[];a=2*np.pi*s/L;mask=np.sin(2*a)**4
    for kind,freq,angular in [('planar',0,'cos'),('planar',2,'cos'),('planar',2,'sin'),
          ('planar',4,'cos'),('planar',4,'sin'),('vertical',1,'cos'),('vertical',1,'sin'),
          ('vertical',3,'cos'),('vertical',3,'sin')]:
        f=mask*(np.cos(freq*a) if angular=='cos' else np.sin(freq*a))
        zero=np.zeros_like(f);xx=f if kind=='planar' else zero;ww=f if kind=='vertical' else zero
        d,dk,dm=adj.initial_variation(initial,xx,ww,ds)
        scale=max(record(dk*np.tan(initial[:,0])/D),record(dm)/D,record(d))
        out.append(d/scale);controls.append(np.array([xx,ww])/scale);scales.append(scale)
        names.append(f'{kind}-{freq}-{angular}')
    z=np.stack(out,axis=-1);mark=record(z[::n//4,2:5,1:])
    if mark>2.e-9:raise ArithmeticError(('fixed linear material marks',mark))
    return z,names,np.asarray(controls),dict(natural_fd=ndiff,analytic_natural_vs_fd=phase_error,marked_error=mark,scales=scales)

def linear_rhs(v,state,Z,ds):
    d=lambda b:ds(b.reshape(len(b),-1)).reshape(b.shape)
    p,q=np.tan(state[:,:2]).T;den=p+q;P=np.cosh(D*v);alpha=D*np.tanh(D*v)
    dp=(1+p*p)[:,None]*Z[:,0];dq=(1+q*q)[:,None]*Z[:,1]
    da,db=ds(state[:,:2]).T;ga,gb=d(Z[:,:2]).transpose(1,0,2)
    m=D*(p-q)/den;nn=-2*D*p*q/den
    dm=(2*D/den**2)[:,None]*(q[:,None]*dp-p[:,None]*dq)
    dn=(-2*D/den**2)[:,None]*((q*q)[:,None]*dp+(p*p)[:,None]*dq)
    E,V,N=state[:,5:8,None],state[:,8:11,None],state[:,11:14,None]
    out=np.empty_like(Z)
    out[:,0]=(alpha-da/P)[:,None]*dq-q[:,None]*ga/P
    out[:,1]=(alpha+db/P)[:,None]*dp+p[:,None]*gb/P
    out[:,2:5]=Z[:,8:11]
    out[:,5:8]=dm[:,None,:]*N+m[:,None,None]*Z[:,11:14]
    out[:,8:11]=dn[:,None,:]*N+nn[:,None,None]*Z[:,11:14]
    out[:,11:14]=-dm[:,None,:]*E-m[:,None,None]*Z[:,5:8]-dn[:,None,:]*V-nn[:,None,None]*Z[:,8:11]
    return out

def traces(v,state,Z,ds,js):
    z0=Z[:,2:5];z1=Z[:,8:11]
    d=lambda a:ds(a.reshape(len(a),-1)).reshape(a.shape)
    z2=linear_rhs(v,state,Z,ds)[:,8:11]
    return np.stack([z0[js],z1[js],d(z0)[js],z2[js],d(z1)[js],d(d(z0))[js]],axis=1)

def real_belt(ys,n,maxstep,check):
    belt.D=D;belt.WIDTH=W
    s,theta,initial,ds=belt.prepare(0.,n)
    Z,names,controls,meta=vel_initial(n,ds,initial,s,theta)
    initial_Z=Z.copy();y=np.array(initial,copy=True);js=np.arange(384)*(n//384)
    clockvals=np.array([clock(a) for a in ys]);targets=np.unique(np.r_[0.,.30,np.round(clockvals[:,0],14)])
    points=[];pointbase=[];v=0.;at_hard=None;hardstate=None
    for t in targets:
        count=max(0,int(np.ceil((t-v)/maxstep)))
        hstep=(t-v)/max(1,count)
        for j in range(count):
            h2=hstep/2
            a=belt.rhs(v,y,ds);A=linear_rhs(v,y,Z,ds)
            y2=y+h2*a;z2=Z+h2*A
            b=belt.rhs(v+h2,y2,ds);B=linear_rhs(v+h2,y2,z2,ds)
            y3=y+h2*b;z3=Z+h2*B
            c=belt.rhs(v+h2,y3,ds);C=linear_rhs(v+h2,y3,z3,ds)
            y4=y+hstep*c;z4=Z+hstep*C
            e=belt.rhs(v+hstep,y4,ds);E=linear_rhs(v+hstep,y4,z4,ds)
            y+=hstep*(a+2*b+2*c+e)/6
            Z+=hstep*(A+2*B+2*C+E)/6
            v+=hstep
        v=t
        tr=traces(v,y,Z,ds,js);points.append(tr)
        pointbase.append(y[js,2:5].copy())
        if abs(t-W)<1.e-13:
            hardstate=y.copy();at_hard=tr.copy()
    taking=np.searchsorted(targets,np.round(clockvals[:,0],14))
    u=clockvals[:,1,None,None,None];w=clockvals[:,2,None,None,None]
    raw=np.stack(points)[taking];native=raw.copy()
    native[:,:,1]*=u
    native[:,:,3]=raw[:,:,3]*u*u+raw[:,:,1]*w
    native[:,:,4]*=u
    basepos=np.stack(pointbase)[taking];basepos[:,:,1]+=(ys-clockvals[:,0])[:,None]
    meta.update(n=n,maxstep=maxstep)
    if check:
        maker=adj.FourMarks(initial,s,0.,ds);idx=7;eps=1.e-5
        mm=[]
        for sign in (-1,1):
            started,detail=maker.make(initial_Z[:,:,idx],sign*eps)
            result,_,_=adj.march(started,360,ds)
            mm.append(result);meta['nonlinear_four_mark_'+str(sign)]=detail['four_material_mark_error']
        val=(mm[1]-mm[0])/(2*eps)
        # The three-trace check uses literal physical position and radial derivative.
        meta['FD_component_max_position_velocity']=record(val[js,2:5]-at_hard[:,0,:,idx])
        meta['FD_component_max_radial_velocity']=record(val[js,8:11]-at_hard[:,1,:,idx])
        if max(meta['FD_component_max_position_velocity'],meta['FD_component_max_radial_velocity'])>.002:
            raise ArithmeticError(('independent fixed-mark tangent validation',meta))
    return names,native,at_hard,initial,initial_Z,controls,basepos,meta

def actual_reference(ref):
    # Rectangular, transition and Cartesian polar charts in their original order.
    jref=[ref.raw.reshape(-1,6,3)]
    for name in ('rectangular','actual-transitions','pole'):
        jref.append(np.load('cap/cut-cap-0-'+name+'.npz')['jets'].reshape(-1,6,3))
    J=np.concatenate(jref);N=ref.table[:,9:12]
    Q1=J[:,1]/norm(J[:,1])[:,None];Q2=np.cross(N,Q1)
    Q2/=norm(Q2)[:,None]
    Q=np.stack((Q1,Q2),axis=1)
    A=np.linalg.inv(J[:,1:3]@Q.transpose(0,2,1))
    second=J[:,[3,4,4,5]].reshape(-1,2,2,3)
    coeff=np.einsum('naij,nj->nai',second,N,optimize=True)
    b=A@coeff@A.transpose(0,2,1)
    hess=b[:,[0,0,1],[0,1,1],None]*N[:,None]
    original=np.concatenate((J[:,:1],Q,hess),axis=1)
    j=native_count=len(jref[0]);y=np.repeat(ref.y,len(ref.s))
    mask=np.zeros((len(J),6));mask[:,0]=1
    z=np.clip((y-.30)/.66,0,1);mask[:j,0]=z**3*(10-15*z+6*z*z)
    grad=30*z*z*(1-z)**2/.66
    mask[:j,1:3]=A[:j,:,0]*grad[:,None]
    H=-np.einsum('niab,ncb,nc->nia',second[:j],Q[:j],mask[:j,1:3],optimize=True)
    H[:,0,0]+=60*z*(1-z)*(1-2*z)/.66**2
    H=A[:j]@H@A[:j].transpose(0,2,1)
    mask[:j,3:]=H[:,[0,0,1],[0,1,1]]
    legacy=ref.table[:,3:9].reshape(-1,2,3)
    old=legacy@legacy.transpose(0,2,1);error=np.max(abs(old-np.eye(2)),axis=(1,2))
    iw=int(np.argmax(error));condition=np.linalg.cond(J[:,1:3])
    report=dict(points=len(J),raw_orthogonality=record(Q@Q.transpose(0,2,1)-np.eye(2)),
        legacy_frame_error=float(error[iw]),legacy_row=iw,legacy_material_block=int(ref.labels[iw]),
        legacy_xyz=J[iw,0].tolist(),legacy_native_tangents=J[iw,1:3].tolist(),
        worst_native_tangent_condition=float(max(condition)),legacy_native_tangent_condition=float(condition[iw]),
        frame_recovery=record((A@J[:,1:3])-Q))
    k=int(ref.labels[iw]);local=iw-int(np.sum(ref.labels<k))
    if k==0:
        iy,is0=divmod(local,len(ref.s))
        report['legacy_material_coordinate']=[float(ref.y[iy]),float(ref.s[is0])]
    else:
        arch=np.load('cap/cut-cap-0-'+('rectangular','actual-transitions','pole')[k-1]+'.npz')
        sh=arch['jets'].shape[:-2];loc=np.unravel_index(local,sh)
        report['legacy_chart_multiindex']=[int(i) for i in loc]
        if k==1:report['legacy_material_coordinate']=[float(arch['alpha'][loc[0]]),float(arch['s'][loc[1]])]
        if k==2:
            report['legacy_material_coordinate']=[float(arch[f].ravel()[local]) for f in ['alpha','s'] if f in arch and arch[f].size==int(np.prod(sh))]
    return original,J,A,mask,report

def waist_extension(reference,initial,initial_Z):
    # Every cap chart sees the same C2 ambient angular function, cut off near its axis.
    n=len(initial);s=np.arange(n)*L/n
    x=initial[:,2];z=initial[:,4]
    raw=np.unwrap(np.arctan2(z,x));sign=np.sign(raw[-1]-raw[0])
    radius2=x*x+z*z;alpha=sign*raw
    E=initial[:,5:8];N=initial[:,11:14];k=D/np.tan(initial[:,0])
    aa=sign*(x*E[:,2]-z*E[:,0])/radius2
    second=sign*(x*N[:,2]-z*N[:,0])*k/radius2-2*aa*(x*E[:,0]+z*E[:,2])/radius2
    if min(aa)<=0:raise ValueError('waist is not star shaped')
    om=2j*np.pi*np.fft.fftfreq(n,L/n);om[n//2]=0.
    def d(a):return np.fft.ifft(np.fft.fft(a,axis=0)*om[:,None,None],axis=0).real
    F=initial_Z[:,2:5];df=d(F);dd=d(df)
    b1=df/aa[:,None,None];b2=(dd-b1*second[:,None,None])/aa[:,None,None]**2
    jets=np.stack((F,b1,b2),axis=1);edge=np.r_[alpha,alpha[0]+2*np.pi]
    pp=BPoly.from_derivatives(edge,np.concatenate((jets,jets[:1])))
    X=reference[:,0];Q=reference[:,1:3];x=X[:,0];z=X[:,2];rho=x*x+z*z
    t=alpha[0]+(sign*np.arctan2(z,x)-alpha[0])%(2*np.pi)
    angle_grad=sign*(x[:,None]*Q[:,:,2]-z[:,None]*Q[:,:,0])/np.maximum(rho,.01)[:,None]
    r1=2*(x[:,None]*Q[:,:,0]+z[:,None]*Q[:,:,2])
    sw=np.clip((rho-.06)/.55,0,1);mask=sw**3*(10-15*sw+6*sw**2)
    maskprime=30*sw**2*(1-sw)**2/.55
    val=pp(t);der=pp(t,1)
    G=angle_grad[:,:,None,None]*der[:,None,:,:]*mask[:,None,None,None]
    G+=r1[:,:,None,None]*val[:,None,:,:]*maskprime[:,None,None,None]
    return val*mask[:,None,None],G,(pp,sign,alpha[0])

def full_lift_for_shape(original,J,A,ret,amp,angular_lift):
    # Hessians use the Levi-Civita connection of the actual, undeformed chart.
    pp,sign,origin=angular_lift
    x,y,z=original.transpose(2,0,1)
    radius=h.mul(x,x)+h.mul(z,z)
    angle=sign*h.atan(z,x)
    angle[:,0]=origin+(angle[:,0]-origin)%(2*np.pi)
    cut=h.smoother(radius,.06,.61)
    samples=[np.einsum('ncm,m->nc',pp(angle[:,0],nu=k),amp) for k in range(3)]
    field=np.stack([h.mul(cut,h.compose(angle,*[v[:,i] for v in samples])) for i in range(3)],axis=2)
    n=len(ret);vel=np.einsum('nkcm,m->nkc',ret,amp,optimize=True)
    grads=A[:n]@vel[:,1:3]
    oldH=J[:n,[3,4,4,5]].reshape(n,2,2,3)
    conn=np.einsum('nijc,nac->nija',oldH,original[:n,1:3],optimize=True)
    covH=vel[:,[3,4,4,5]].reshape(n,2,2,3)-np.einsum('nija,nac->nijc',conn,grads,optimize=True)
    H=np.einsum('nia,njb,nabc->nijc',A[:n],A[:n],covH,optimize=True)
    field[:n]=np.concatenate((vel[:,:1],grads,H[:,[0,0,1],[0,1,1]]),axis=1)
    return field

def strain(Q,G):
    S=np.einsum('nac,nbcm->nabm',Q,G,optimize=True);S=S+S.swapaxes(1,2)
    return np.stack((S[:,0,0],np.sqrt(2)*S[:,0,1],S[:,1,1]),axis=1)

def basis_operator(basis,Q):
    # Coefficients are stacked x components, then y, then z.
    lists=[[],[],[]]
    for k in range(3):
        U=basis.op[1].multiply(Q[:,0,k,None]);V=basis.op[2].multiply(Q[:,1,k,None])
        cross=basis.op[1].multiply(Q[:,1,k,None])+basis.op[2].multiply(Q[:,0,k,None])
        lists[0].append(2*U);lists[1].append(np.sqrt(2)*cross);lists[2].append(2*V)
    return sparse.vstack([sparse.hstack(m,format='csr') for m in lists],format='csr')

def blockweights(labels):
    w=np.zeros(len(labels))
    for k,ww in enumerate((.40,.32,.22,.06)):
        ok=labels==k
        if any(ok):w[ok]=ww/sum(ok)
    return w

def scalar_stats(res,labels):
    a=res[:,0];b=res[:,1]/np.sqrt(2);c=res[:,2]
    spectral=np.abs((a+c)/2)+np.hypot((a-c)/2,b)
    return dict(largest=float(max(spectral)),RMS=float(np.sqrt(np.dot(blockweights(labels),spectral**2))),
           by_block={str(i):float(max(spectral[labels==i])) for i in range(4) if any(labels==i)},
           worst=int(np.argmax(spectral)),entries=np.max(abs(res),axis=0).tolist())

def main():
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--phase',type=float,default=0);args=p.parse_args()
    out=Path('out');out.mkdir(exist_ok=True)
    ref=surf.Reference(0.);orig,J,A,mask,info=actual_reference(ref)
    raw,xi=h.stereographic(orig);bound=h.Boundary(ref.raw[0],ref.raw[0])
    names,Zco,Rco,_,_,_,_,meta0=real_belt(ref.y,768,.0012,True)
    names,Z,R,init,initZ,ctl,bpos,meta=real_belt(ref.y,1536,.00065,False)
    zcons=record(R-Rco);rr=record(Z-Zco);del Zco
    n=len(orig);nret=ref.raw.shape[0]*ref.raw.shape[1];m=len(names)
    area_weights,area_meta=h.weights(xi,bound)
    info.update(area_quadrature=area_meta,coarse=meta0,fine=meta,hard_rim_difference=zcons,return_six_difference=rr,
                preserved_initial_return_position=record(bpos-ref.raw[:,:,0]))
    value,G,angular_lift=waist_extension(orig,init,initZ)
    native=Z.reshape(-1,6,3,m);value[:nret]=native[:,0]
    G[:nret]=np.einsum('nij,njcm->nicm',A[:nret],native[:,1:3],optimize=True)
    Q=orig[:,1:3];base=strain(Q,G)
    # All three entries of an ambient rigid rotation are an independent null control.
    axis=np.array([.23,-.41,.73]);rigid=np.cross(axis,Q)
    info['rigid_motion_strain']=record(strain(Q,rigid[:,:,:,None]))
    info['initial_zero_strain']=record(strain(Q,np.zeros_like(rigid[:,:,:,None])))
    info['basis_names']=names
    info['natural_before_fitting']=scalar_stats(base[:,:,0],ref.labels)
    np.savez_compressed(out/'complete-hard-tangent-traces.npz',s=ref.s,y=ref.y,hard_rim=R,
        waist_s=np.arange(len(init))*L/len(init),initial_four_mark_controls=ctl,initial_state=init,
        initial_state_variations=initZ,material_kinds=np.asarray(names),all_lift_velocity=value,
        natural_return_native_six=Z[:,:,:,:,0],labels=ref.labels)
    print('ZERO_PHASE_TRUE_WAIST_AND_REGULAR_REFERENCE',json.dumps(info),flush=True)
    (out/'actual-zero-strain-solve.json').write_text(json.dumps(info,indent=2))
    ring_view=np.arange(nret).reshape(*ref.raw.shape[:2])
    capview=np.flatnonzero(ref.labels==1).reshape(len(ref.alpha),-1)
    for hstep,sy,sx in ((.18,5,6),(.115,4,4),(.085,3,3)):
        work=np.unique(np.r_[ring_view[::sy,::sx].ravel(),capview[::3,::sx].ravel(),
                   np.flatnonzero(ref.labels==2)[::2],np.flatnonzero(ref.labels==3)[::3],ring_view[0]])
        w=blockweights(ref.labels[work]);wr=np.tile(np.sqrt(w),3)
        bs=h.Basis(xi[work],mask[work],hstep,bound)
        mat=basis_operator(bs,Q[work]);Dmat=mat.multiply(wr[:,None]).tocsr()
        B=base[work].transpose(1,0,2).reshape(3*len(work),m)*wr[:,None]
        cn=np.sqrt(np.asarray(Dmat.power(2).sum(axis=0)).ravel());cn=np.maximum(cn,1.e-12)
        unit=Dmat@sparse.diags(1/cn);normal=(unit.T@unit).tocsc()
        ridge=1.e-10;fac=splu(normal+sparse.eye(normal.shape[0],format='csc')*ridge)
        coef=-fac.solve(unit.T@B)/cn[:,None]
        rem=B+Dmat@coef
        U=np.linalg.svd(rem[:,1:],compute_uv=False)
        free=lsq_linear(rem[:,1:],-rem[:,0],bounds=(-50,50),tol=1.e-12).x
        # A free lift of arbitrarily large tangent size can mask loss of conditioning.
        un=np.linalg.lstsq(rem[:,1:],-rem[:,0],rcond=1.e-10)[0]
        dualvector=rem@np.r_[1.,un]
        dualvector/=max(np.linalg.norm(dualvector),1.e-30)
        adj_control=np.asarray(unit.T@dualvector)
        dual=dict(rhs=float(dualvector@B[:,0]),spatial_scaled_dual_l1=float(abs(adj_control).sum()),
                  nine_hard_loads=(dualvector@B[:,1:]).tolist(),
                  scope='These are finite weighted rows. Any positive rhs minus the stated residual l1 times bounded coefficient radii gives only a numerical finite-space lower estimate.')
        arrs={};rows={}
        for tag,wa in [('natural',np.zeros(m-1)),('mixed',free),('unbounded',un)]:
            amp=np.r_[1.,wa];coeff=(coef@amp).reshape(3,-1).T
            allres=np.empty((n,3));vel=np.empty((n,3))
            shape=(tag=='mixed')
            if shape:
                full=full_lift_for_shape(orig,J,A,native,amp,angular_lift)
                lever=record(full[:,1:3]-np.einsum('nicm,m->nic',G,amp))
                if lever>3.e-6:raise ArithmeticError(('independent combined gradients',lever))
            for ids in np.array_split(np.arange(n),32):
                b=h.Basis(xi[ids],mask[ids],hstep,bound);fg=b.apply(coeff)
                outg=np.einsum('nicm,m->nic',G[ids],amp)+fg[:,1:3]
                allres[ids]=strain(Q[ids],outg[:,:,:,None])[:,:,0]
                vel[ids]=np.einsum('ncm,m->nc',value[ids],amp)+fg[:,0]
                if shape:full[ids]+=fg
            st=scalar_stats(allres,ref.labels);iw=st['worst']
            st.update(waist_coefficients=wa.tolist(),world_velocity=float(max(norm(vel))),
                      cap_worst_coordinate=orig[iw,0].tolist(),max_free_coefficient=record(coeff),
                      work_RMS=float(np.linalg.norm(rem@amp)),four_waist_velocity_error=record(np.einsum('ncm,m->nc',initZ[::len(init)//4,2:5],amp)-initZ[::len(init)//4,2:5,0]))
            if shape:
                N=ref.table[:,9:12];b=dot(orig[:,[3,4,4,5]],N[:,None]).reshape(n,2,2)
                dG=allres[:,[0,1,1,2]].reshape(n,2,2).copy()
                dG[:,0,1]/=np.sqrt(2);dG[:,1,0]/=np.sqrt(2)
                dB=dot(full[:,[3,4,4,5]],N[:,None]).reshape(n,2,2)
                dS=dB-(dG@b+b@dG)/2
                dN=-np.einsum('na,nac->nc',dot(full[:,1:3],N[:,None]),Q)
                dsup=dot(full[:,0],N)+dot(orig[:,0],dN)
                gvar=(b[:,0,0]*dS[:,1,1]+b[:,1,1]*dS[:,0,0]-2*b[:,0,1]*dS[:,0,1])
                hg=dot(orig[:,0],N)*np.linalg.det(dS)*area_weights
                st.update(fixed_metric_first_curvature_error=record(gvar),
                          sampled_support_weighted_shape_determinant_by_block=[float(hg[ref.labels==k].sum()) for k in range(4)],
                          recomputed_gradients=lever,full_shape_operator_derivative_spectral=record(np.linalg.eigvalsh(dS)),
                          support_derivative=[float(min(dsup)),float(max(dsup))],normal_derivative=record(dN))
                arrs['mixed_full_covariant_six']=full;arrs['mixed_shape_derivative']=dS;arrs['mixed_support_derivative']=dsup
            rows[tag]=st
            arrs[tag+'_coefficients']=coeff;arrs[tag+'_world_velocity']=vel
            arrs[tag+'_whole_three_strains']=allres;arrs[tag+'_waist_coefficients']=wa
        data=dict(work_points=len(work),complete_points=n,scalar_sources=bs.dim,Cartesian_unknowns=bs.dim*3,
             weighted_complement_singular_values=U.tolist(),normal_diagonal_ridge=ridge,finite_residual_load=dual,cases=rows)
        info[str(hstep)]=data
        np.savez_compressed(out/('three-real-velocity-components-'+str(hstep)+'.npz'),
            **arrs,rim_columns=R,labels=ref.labels,work_indices=work,centers=bs.cen,initial_world=orig[:,0],
            reference_tangent_frame=orig[:,1:3],period=L,spacing=hstep)
        (out/'actual-zero-strain-solve.json').write_text(json.dumps(info,indent=2))
        print('FULL_CUT_CAP_NATURAL_AND_CONTROLLED_ZERO_STRAIN',hstep,json.dumps(data),flush=True)
if __name__=='__main__':main()

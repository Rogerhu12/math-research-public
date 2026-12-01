"""A finite simultaneous design step for a complete reference endpoint and several physical tangent fields."""
import numpy as np
from scipy.optimize import linprog
from r938_four_direction_two_time_and_alternating_material_stresses import convex_defect
from r938_global_bernstein_fields_on_both_physical_endpoints_and_the_same_material_times import clock

def collect(mesh,records,current,times,spatial_columns,maximum):
    # records contain the actual current parent-plus-design positions and the same-label new reference.
    data=[];reference=next(iter(records.values()))['wide']
    W=np.linalg.inv(np.linalg.cholesky(reference[:,1:3]@reference[:,1:3].transpose(0,2,1)))
    all_B=mesh.bernstein
    for t in times:
        r=records[t];Y=r['Y'];T=Y[:,1:3];B=W@T;A=W@reference[:,1:3]
        g=B@B.transpose(0,2,1);ev=np.linalg.eigvalsh(g)
        hot=np.unique(np.r_[np.argsort(ev[:,0])[:maximum],np.argsort(-ev[:,1])[:maximum],
                     np.argsort(-abs(r['k']).max(axis=1))[:max(3,maximum//2)],r['active_source']])
        b=W[hot]@all_B[hot,1:3]
        data.append(dict(t=t,A=A[hot],B=B[hot],grad=b[:,:,spatial_columns],ids=hot,matweight=clock(t,len(current)-1)))
    return data

def spectral_step(data,geometry,current,space,reference_radius,trust,lower_error,upper_error,freeze_wide=False,stresses=()):
    if not (0<=lower_error<1 and upper_error>=0):raise ValueError('invalid prescribed Gram window')
    ntime=len(current);M=len(space);nv=ntime*M*3
    # Independent additive slacks for each physical time and each of the four physical criteria.
    ns=4*len(data);ip=nv+ns;nv_total=ip+4
    c=np.zeros(nv_total);measure=np.array([1.2,1.2,.85,.90])
    c[nv:ip]=np.tile(.37*measure/len(data),len(data));c[ip:]=measure
    constraints=[];right=[];seen=set()
    def cut(row,u):
        key=row.tobytes()+np.float64(u).tobytes()
        if key not in seen:
            seen.add(key);constraints.append(row);right.append(float(u))
    for time in range(len(data)):
        for j in range(4):
            row=np.zeros(nv_total);row[nv+4*time+j]=1.;row[ip+j]=-1.;cut(row,0.)
    def separate(x,first):
        Z=x[:nv].reshape(ntime,M,3);largest=0.
        def row_for(grad,f,ix,kind,slack=True):
            row=np.zeros(nv_total);row[:nv]=grad.ravel()
            if slack:row[nv+4*ix+kind]=-1.
            # Supports of convex defects at x. The affine right side is g.x-f.
            cut(row,np.sum(grad*Z)-f)
        for ix,r in enumerate(data):
            w=r['matweight'];A0=r['A'];B0=r['B'];D=r['grad']
            dA=D@Z[0];dB=D@np.einsum('t,tmd->md',w,Z)
            A=A0+dA;B=B0+dB
            LA=A0@A0.transpose(0,2,1)+dA@A0.transpose(0,2,1)+A0@dA.transpose(0,2,1)
            LB=B0@B0.transpose(0,2,1)+dB@B0.transpose(0,2,1)+B0@dB.transpose(0,2,1)
            costs=(B@B.transpose(0,2,1)-(1+upper_error)*LA,(1-lower_error)*(A@A.transpose(0,2,1))-LB,
                   .50*np.eye(2)[None]-LA)
            for k,C in enumerate(costs):
                vals,V=np.linalg.eigh(C)
                for site in range(len(C)):
                    f=float(vals[site,-1]);ex=f-(x[nv+4*ix+k] if k<2 else 0.)
                    largest=max(largest,ex)
                    if not first and ex<=2.e-7:continue
                    e=V[site,:,-1]
                    dd=e@D[site]
                    if k==0:
                        g=2*w[:,None,None]*dd[None,:,None]*(e@B[site])
                        g[0]-=2*(1+upper_error)*dd[:,None]*(e@A0[site])
                    elif k==1:
                        g=-2*w[:,None,None]*dd[None,:,None]*(e@B0[site])
                        g[0]+=2*(1-lower_error)*dd[:,None]*(e@A[site])
                    else:
                        g=np.zeros_like(Z);g[0]=-2*dd[:,None]*(e@A0[site])
                    row_for(g,f,ix,k,slack=k<2)
            # Geometry supplies full current signed linearized slopes. Their true values
            # are measured again after the finite step. Curvature and ball tangents do
            # not assert a continuum geometric or finite-step reach certificate.
            for k,f,g in geometry[ix]:
                if k not in (2,3):raise ValueError('unexpected physical observation')
                linear=float(f+np.sum(g*Z));ex=linear-x[nv+4*ix+k];largest=max(largest,ex)
                if first or ex>2.e-7:row_for(g,linear,ix,k)
        for ix,packet in stresses:
            f,g=convex_defect(packet,Z,.5*(lower_error+upper_error))
            # The positive and negative times vary simultaneously in the same coordinate vector.
            # This slack is shared with a real active upper-metric defect.
            ex=f-x[nv+4*ix];largest=max(largest,ex)
            if first or ex>2.e-7:row_for(g,f,ix,0)
        old=current[0,space]
        value=old+Z[0];length=np.linalg.norm(value,axis=1)
        largest=max(largest,float(length.max()-reference_radius))
        for j in np.flatnonzero((length>0)&((length>reference_radius-1.e-12) if first else (length>reference_radius+1.e-9))):
            a=value[j]/length[j];row=np.zeros(nv_total);row[:nv].reshape(ntime,M,3)[0,j]=a
            cut(row,reference_radius-old[j]@a)
        return largest
    x=np.zeros(nv_total);separate(x,True);gaps=[]
    bounds=[(-trust/np.sqrt(3.),trust/np.sqrt(3.))]*nv+[(0.,None)]*(nv_total-nv)
    if freeze_wide:bounds[:M*3]=[(0.,0.)]*(M*3)
    else:
        # The concentrated curvature modes act on the compact end and on intermediate times.
        # The wide immersion is controlled on its entire material prism by its 64 broad fields.
        for j in np.flatnonzero(space>=64):bounds[3*j:3*j+3]=[(0.,0.)]*3
    for turn in range(14):
        result=linprog(c,A_ub=np.asarray(constraints),b_ub=np.asarray(right),bounds=bounds,method='highs')
        if not result.success:raise ArithmeticError(result.message)
        x=result.x;gap=separate(x,False);gaps.append(float(gap))
        if gap<=2.e-7:break
    delta=np.zeros_like(current);delta[:,space,:]=x[:nv].reshape(ntime,M,3)
    return delta,dict(fixed_upper_error=upper_error,fixed_lower_error=lower_error,
        minimum_reference_stretch_squared_in_old_frame=.5,times=[r['t'] for r in data],
        active_gram_sites=[list(map(int,r['ids'])) for r in data],support_plane_count=len(constraints),
        largest_model_remainders=gaps,measured_step_requires_full_recheck=True,slack=x[ip:].tolist())
